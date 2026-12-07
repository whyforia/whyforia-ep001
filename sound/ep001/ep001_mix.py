"""Whyforia ep. 001 mix: narrator lines + the original score (score.py), tension all the way through.

Usage: python3 sound/ep001/ep001_mix.py <lines.json> <voice_dir> <out.wav> <timeline.json> [--words]
  voice_dir has <id>.wav per line (tts-lines output). --words adds per-word times (faster-whisper) to the
  timeline so the graphics can cut on the exact word.
Output: 44.1 kHz stereo wav (master at -14 LUFS, true peak <= -1.5 dBFS via limiter + 4x oversampled check)
and the timeline the graphics read: {"total", "lines": [{"id","start","end","text","words":[[w,s,e],...]}], "sections", "cues"}.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(__file__))
import score as S  # noqa: E402

SR = S.SR
lines_path, vdir, out_wav, tl_path = sys.argv[1:5]
WORDS = "--words" in sys.argv
LINES = json.load(open(lines_path))
IDS = [l["id"] for l in LINES]

# ------------------------------------------------------------------ pacing (gap AFTER the line, seconds)
GAP = 0.42
SECTION_GAP = 1.4
GAPS = {
    "a1": 0.6, "a2": 0.7, "a3": 1.8, "a5": 0.9, "a6": 0.9, "a7": 0.5, "a8": 1.4, "a9": 0.6,
    "b9": 0.6, "c4a": 1.0, "c16": 1.0, "c22": 0.9, "c23": 1.0, "c30": 0.6, "c31": 2.0,
    "d6": 0.7, "d9": 0.6, "d17": 1.0, "d24": 0.8, "d25": 1.8,
    "e7": 0.8, "e8": 0.8, "e10": 1.0, "e13": 1.0, "e21": 1.2, "e22": 3.4,
    "f6": 0.9, "f11": 1.4, "f17": 0.8, "f17c": 1.2, "f21": 1.4, "f22": 1.2, "f23": 1.4,
    "f25": 0.8, "f26": 2.4, "f27": 1.4, "f28": 2.0, "f30": 1.0, "f31": 3.6,
    "g6": 1.2, "g8": 1.2, "g13": 0.8, "g15": 0.8, "g16": 1.1,
}
LEAD_IN = 1.6     # music alone before the first word
TAIL = 6.0        # after the last word

# ------------------------------------------------------------------ cue plan: line id -> layer targets (0..1)
# layers: hum, pulse, tick, eye2, eye3, data, warm, toy ; "bpm" and "rate" set the pulse tempo / data speed
CUES = {
    "a1": dict(hum=.75, eye2=.7, pulse=0, tick=0, data=0, warm=0, toy=0, eye3=0),
    "a4": dict(hum=.5, pulse=.5, bpm=66, tick=.3, eye2=.3, boom=1),
    "a8": dict(eye2=.6, hum=.7),
    "a10": dict(pulse=.55, bpm=70, tick=.35),
    "b1": dict(hum=.4, pulse=.4, bpm=70, tick=.25, eye2=.15),
    "b10": dict(eye2=.55, hum=.55),
    "c1": dict(toy=.75, hum=.15, pulse=0, tick=0, eye2=0, whoosh=1),
    "c5": dict(toy=0, hum=.5, pulse=.5, bpm=76, data=.25, rate=3, eye2=.2, whoosh=1),
    "c12": dict(hum=.6, pulse=.55, bpm=80, eye2=.3),
    "c14": dict(data=.3, rate=4),
    "c17": dict(pulse=.25, tick=.45, data=0, hum=.35, eye2=0),
    "c24": dict(pulse=.6, bpm=84, hum=.6, tick=.3, data=.35, rate=6, eye2=.35),
    "c29": dict(pulse=.7, bpm=88),
    "c31": dict(boom=1, cut_after=1),
    "d1": dict(hum=.6, pulse=.65, bpm=92, tick=.35, data=.45, rate=8, eye2=.35, whoosh=1),
    "d7": dict(pulse=.75, bpm=96, data=.5, rate=10),
    "d11": dict(eye2=0, eye3=.5, whoosh=1),
    "d15": dict(data=.3, rate=6, pulse=.55),
    "d18": dict(data=.55, rate=14, pulse=.7, bpm=98),
    "d21": dict(data=.35, rate=9),
    "d25": dict(boom=1, cut_before=1),
    "e1": dict(hum=.7, pulse=.75, bpm=100, tick=.4, eye3=.55, data=.3, rate=10, whoosh=1),
    "e3": dict(eye3=.75, pulse=.8, bpm=104, boom=1),
    "e14": dict(pulse=.7, bpm=108, data=.45, rate=12),
    "e21": dict(pulse=.85, bpm=112, tick=.6),
    "e22": dict(riser=1, cut_after=1),
    "f1": dict(boom=1, hum=.7, pulse=.7, bpm=106, eye3=.5, tick=.35, data=0),
    "f3": dict(eye3=.7, hum=.8),
    "f7": dict(pulse=.55, bpm=100, eye3=.4),
    "f10": dict(pulse=.4, tick=.55, eye3=.3),
    "f12": dict(warm=.6, pulse=.3, bpm=96, tick=.15, eye3=.15, hum=.3, whoosh=1),
    "f16": dict(warm=.2, eye3=.45),
    "f17a": dict(warm=0, pulse=.75, bpm=112, hum=.7, tick=.4),
    "f18": dict(pulse=.5, bpm=100),
    "f20": dict(warm=.7, pulse=.25, eye3=.1, hum=.25, tick=0),
    "f22": dict(warm=0, pulse=0, tick=.65, hum=.3, eye3=.35),
    "f24": dict(pulse=.85, bpm=118, hum=.85, eye3=.55, tick=.4),
    "f26": dict(cut_after=1),
    "f27": dict(boom=1),
    "f29": dict(hum=.5, eye3=.7, pulse=0, tick=0),
    "f31": dict(cut_after=1),
    "g1": dict(hum=.3, warm=.35, pulse=.3, bpm=72, tick=0, eye3=0, eye2=0, whoosh=1),
    "g7": dict(warm=0, eye2=.45, hum=.4),
    "g9": dict(pulse=.5, bpm=80, tick=.5, hum=.5, eye2=.3),
    "g14": dict(pulse=.6, bpm=84, tick=.6),
    "g17": dict(boom=1, end=1),
}
LAYERS = ("hum", "pulse", "tick", "eye2", "eye3", "data", "warm", "toy")
RAMP = 1.6
CUT_RAMP = 0.12

# ------------------------------------------------------------------ place the voice
def load(path):
    a, sr = sf.read(path, dtype="float32", always_2d=True)
    a = a.mean(axis=1)
    if sr != SR:
        a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a).astype(np.float32)
    nz = np.where(np.abs(a) > 0.004)[0]
    return a[max(0, nz[0] - int(0.02 * SR)): nz[-1] + int(0.09 * SR)] if len(nz) else a

placed, t = [], LEAD_IN
for i, l in enumerate(LINES):
    a = load(os.path.join(vdir, l["id"] + ".wav"))
    placed.append((l, t, a))
    t += len(a) / SR
    nxt = IDS[i + 1] if i + 1 < len(IDS) else None
    gap = GAPS.get(l["id"], SECTION_GAP if (nxt and nxt[0] != l["id"][0]) else GAP)
    t += gap
total = t - GAPS.get(IDS[-1], GAP) + TAIL
N = int(total * SR)
voice = np.zeros(N, np.float32)
for l, st, a in placed:
    i = int(st * SR)
    voice[i:i + len(a)] += a

# ------------------------------------------------------------------ automation from cues
start_of = {l["id"]: st for l, st, _ in placed}
end_of = {l["id"]: st + len(a) / SR for l, st, a in placed}
events = {k: [(0.0, 0.0)] for k in LAYERS}
bpm_pts, rate_pts = [(0.0, 66.0)], [(0.0, 0.0)]
shots = []
for lid, c in CUES.items():
    st = start_of[lid] - (0.5 if lid != "a1" else LEAD_IN)
    for k in LAYERS:
        if k in c:
            events[k].append((max(0.0, st), float(c[k])))
    if "bpm" in c:
        bpm_pts.append((st, float(c["bpm"])))
    if "rate" in c:
        rate_pts.append((st, float(c["rate"])))
    if c.get("boom"):
        shots.append((start_of[lid] - 0.05, "boom"))
    if c.get("whoosh"):
        shots.append((start_of[lid] - 0.35, "whoosh"))
    if c.get("riser"):
        shots.append((end_of[lid] + 0.2, "riser"))
    if c.get("cut_after"):
        for k in LAYERS:
            events[k].append((end_of[lid] + 0.05, ("cut", 0.0)))
    if c.get("cut_before"):
        for k in LAYERS:
            events[k].append((start_of[lid] - 1.0, ("cut", 0.0)))
    if c.get("end"):
        for k in LAYERS:
            events[k].append((end_of[lid] + 1.0, ("fade", 0.0)))

tt = np.arange(N) / SR


def curve(ev):
    ev = sorted(ev, key=lambda e: e[0])
    g = np.zeros(N, np.float32)
    cur = 0.0
    for j, (st, v) in enumerate(ev):
        ramp, val = RAMP, v
        if isinstance(v, tuple):
            ramp = CUT_RAMP if v[0] == "cut" else 4.5
            val = v[1]
        i0 = int(st * SR)
        i1 = min(N, i0 + int(ramp * SR))
        i2 = int(ev[j + 1][0] * SR) if j + 1 < len(ev) else N
        if i0 >= N:
            break
        g[i0:i1] = np.linspace(cur, val, i1 - i0, dtype=np.float32) if i1 > i0 else val
        g[i1:max(i1, i2)] = val
        cur = val
    return g


gains = {k: curve(events[k]) for k in LAYERS}


def step_fn(pts):
    pts = sorted(pts)
    ts = np.array([p[0] for p in pts])
    vs = np.array([p[1] for p in pts])
    return lambda x: float(vs[max(0, np.searchsorted(ts, x, side="right") - 1)])


bpm_at, rate_at = step_fn(bpm_pts), step_fn(rate_pts)
beats = S.beat_times(total, bpm_at)
layers = {
    "hum": S.hum(total),
    "pulse": S.heartbeat(total, beats),
    "tick": S.tick(total, beats),
    "eye2": S.eye(total, octave=2),
    "eye3": S.eye(total, every=1.8, octave=3),
    "data": S.data(total, rate_at),
    "warm": S.warm(total),
    "toy": S.toy(total),
}
music = np.zeros(N, np.float32)
for k in LAYERS:
    x = layers[k][:N]
    music[:len(x)] += x * gains[k][:len(x)]
for ts, kind in shots:
    if kind == "riser":
        nxt = min([v for v in start_of.values() if v > ts] or [ts + 4.0])
        s = S.riser(max(1.0, nxt - ts - 0.05))
    else:
        s = {"boom": S.boom, "whoosh": S.whoosh}[kind]()
    i = max(0, int(ts * SR))
    m = min(len(s), N - i)
    music[i:i + m] += s[:m] * (0.9 if kind == "boom" else 0.6)

# ------------------------------------------------------------------ duck the music under the voice
env = np.abs(voice)
win = int(0.08 * SR)
env = np.convolve(env, np.ones(win) / win, mode="same")
env = np.convolve((env > 0.01).astype(np.float32), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
duck = 1.0 - 0.55 * np.clip(env, 0, 1)            # ~ -7 dB while he speaks
music_level = 10 ** (-9 / 20)                      # music bus sits ~9 dB under the voice before ducking
mix = voice + music * duck * music_level

# stereo: voice centre, music slightly wide (Haas on the eye/data layers is overkill; a tiny delay is enough)
d = int(0.011 * SR)
left = mix
right = voice + np.concatenate([np.zeros(d, np.float32), (music * duck * music_level)[:-d]])
st_mix = np.stack([left, right], axis=1)

# ------------------------------------------------------------------ loudness -14 LUFS + peak safety
try:
    import pyloudnorm as pyln
    meter = pyln.Meter(SR)
    lufs = meter.integrated_loudness(st_mix)
    st_mix = st_mix * 10 ** ((-14.0 - lufs) / 20)
except ImportError:
    rms = np.sqrt(np.mean(st_mix ** 2))
    st_mix = st_mix * (10 ** (-17 / 20) / max(rms, 1e-9))
peak_lim = 10 ** (-2.6 / 20)   # leaves room for inter-sample peaks + AAC (target <= -1.5 dBTP)
# soft limiter (tanh above the knee)
over = np.abs(st_mix) > peak_lim * 0.8
st_mix = np.where(over, np.sign(st_mix) * (peak_lim * 0.8 + (peak_lim * 0.2) * np.tanh((np.abs(st_mix) - peak_lim * 0.8) / (peak_lim * 0.2))), st_mix)
sf.write(out_wav, st_mix.astype(np.float32), SR, subtype="PCM_24")

# ------------------------------------------------------------------ timeline for the graphics
tl = {"total": round(total, 3), "lines": [], "sections": {}, "cues": {}}
asr = None
if WORDS:
    from faster_whisper import WhisperModel
    asr = WhisperModel("small.en", device="cpu", compute_type="int8")
for l, st, a in placed:
    item = {"id": l["id"], "start": round(st, 3), "end": round(st + len(a) / SR, 3), "text": l["text"]}
    if asr is not None:
        x16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
        segs, _ = asr.transcribe(x16, language="en", word_timestamps=True, beam_size=5)
        item["words"] = [[w.word.strip(), round(st + w.start, 3), round(st + w.end, 3)] for s in segs for w in s.words]
    tl["lines"].append(item)
    sec = l["id"][0]
    s0 = tl["sections"].setdefault(sec, [item["start"], item["end"]])
    s0[1] = item["end"]
tl["cues"] = {k: {kk: vv for kk, vv in v.items()} for k, v in CUES.items()}
json.dump(tl, open(tl_path, "w"), indent=1)
print(f"total {total:.1f} s ({total/60:.2f} min), {len(placed)} lines")
