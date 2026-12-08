"""Whyforia ep. 001 montage: shots from scenes_ep001.SHOTS placed on the voice timeline.

Usage (same CLI as the render workflow):
  python3 ep001.py <timeline.json> none <out.mp4> [--from A --to B]
  python3 ep001.py <timeline.json> none x.mp4 --still t1 png1 [t2 png2 ...]
  python3 ep001.py <timeline.json> --list          (prints the shot list + runs check())
Cutting: one shot per line; a line longer than MAX (with its gap) is cut on word starts into pieces, the
second piece is the line's alternate framing (alt=1), a third gets a re-framed alt (alt=2).
"""
import json
import math
import sys

import engine
from scenes_ep001 import SHOTS

MAX = 4.9      # the owner's rule: no shot over 5 s
MIN = 1.0      # no flash shots


def plan(tl):
    lines = tl["lines"]
    total = tl["total"]
    out = []
    for i, l in enumerate(lines):
        a = 0.0 if i == 0 else l["start"]
        b = lines[i + 1]["start"] if i + 1 < len(lines) else total
        if i + 1 == len(lines):     # last line: hold 1.8 s after the words, then the end card
            out_end = min(total, l["end"] + 1.8)
            pieces = cut(l, a, out_end)
            out += [(x0, x1, l["id"], k) for k, (x0, x1) in enumerate(pieces)]
            out.append((out_end, total, "end", 0))
            break
        out += [(x0, x1, l["id"], k) for k, (x0, x1) in enumerate(cut(l, a, b))]
    return out


def cut(l, a, b):
    dur = b - a
    if dur <= MAX:
        return [(a, b)]
    n = math.ceil(dur / (MAX - 0.3))
    starts = [w[1] for w in l.get("words", []) if a + MIN < w[1] < b - MIN]
    cuts, prev = [], a
    for k in range(1, n):
        target = a + dur * k / n
        cand = [s for s in starts if s - prev >= MIN and s - prev <= MAX and abs(s - target) < 1.2]
        c = min(cand, key=lambda s: abs(s - target)) if cand else target
        cuts.append(c)
        prev = c
    edges = [a] + cuts + [b]
    return list(zip(edges[:-1], edges[1:]))


def wrap(fn, alt):
    from kit27 import vignette
    if alt == 0:
        def plain(ctx, t, d):
            fn(ctx, t, d, alt=False)
            ctx.identity_matrix()
            ctx.scale(engine.SCALE, engine.SCALE)
            vignette(ctx)
        return plain

    # every second framing is a real re-frame: a tighter shot on a different part of the picture
    off = {1: (-220, 60), 2: (240, -40)}.get(alt, (0, 0))

    def reframed(ctx, t, d):
        ctx.save()
        ctx.translate(engine.W / 2, engine.H / 2)
        z = 1.28 + 0.05 * t / max(d, 0.1)
        ctx.scale(z, z)
        ctx.translate(-engine.W / 2 + off[0], -engine.H / 2 + off[1])
        fn(ctx, t, d, alt=True)
        ctx.restore()
        ctx.identity_matrix()
        ctx.scale(engine.SCALE, engine.SCALE)
        vignette(ctx)
    return reframed


def check(p, tl):
    errs = []
    ids = [l["id"] for l in tl["lines"]]
    for lid in ids:
        if lid not in SHOTS:
            errs.append(f"no shot for line {lid}")
    for x0, x1, lid, k in p:
        if x1 - x0 > 5.0 + 1e-6:
            errs.append(f"{lid}/{k}: {x1 - x0:.2f} s > 5 s")
        if x1 - x0 < MIN - 1e-6:
            errs.append(f"{lid}/{k}: {x1 - x0:.2f} s flash")
    for (a0, a1, *_), (b0, *_x) in zip(p, p[1:]):
        if abs(a1 - b0) > 1e-6:
            errs.append(f"gap/overlap at {a1:.2f}")
    fns = [SHOTS[i] for i in ids if i in SHOTS]
    if len(set(fns)) != len(fns):
        errs.append("a shot function is reused for two lines")
    if errs:
        raise SystemExit("check failed:\n" + "\n".join(errs))
    return True


def timeline(tl):
    p = plan(tl)
    check(p, tl)
    return [(x0, x1, (lambda f: (lambda ctx, t, d: f(ctx, t, d)))(wrap(SHOTS[lid], k)), {}) for x0, x1, lid, k in p], p


if __name__ == "__main__":
    tl = json.load(open(sys.argv[1]))
    TL, p = timeline(tl)
    if "--list" in sys.argv:
        for x0, x1, lid, k in p:
            print(f"{x0:7.2f} {x1:7.2f} {x1 - x0:5.2f}  {lid}{'/' + str(k) if k else ''}")
        print(f"{len(p)} shots, total {tl['total']:.1f} s, longest {max(b - a for a, b, *_ in p):.2f} s")
        sys.exit(0)
    out = sys.argv[3]
    if "--still" in sys.argv:
        args = sys.argv[sys.argv.index("--still") + 1:]
        for t, png in zip(args[::2], args[1::2]):
            engine.still(TL, float(t), png)
        sys.exit(0)
    a = float(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 0.0
    b = float(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else tl["total"]
    b = min(b, tl["total"])
    engine.render(TL, tl["total"], out, frames=range(int(round(a * engine.FPS)), int(round(b * engine.FPS))))
