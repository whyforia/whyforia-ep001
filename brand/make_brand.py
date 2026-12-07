"""Whyforia channel identity, drawn in code (PIL): avatar 800x800, banner 2560x1440 (text inside the
1546x423 safe area), watermark 150x150. Mark: a rounded question mark whose dot is an open eye."""
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "..", "fonts")
NAVY, NAVY2, MINT, GOLD, CORAL, WHITE, INK = "#1A1F2E", "#26324E", "#3DFFB0", "#FFC94A", "#FF6B6B", "#F4F6FA", "#141826"
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)


def font(size, face="Fredoka.ttf", wght=700):
    f = ImageFont.truetype(os.path.join(F, face), size)
    try:
        f.set_variation_by_axes([100, wght])   # Fredoka [wdth, wght]
    except Exception:
        pass
    return f


def mark(d, cx, cy, s, col=MINT, eye=WHITE, pupil=INK, outline=INK, lw=None):
    """Question mark (thick rounded hook + stem) with an open eye as the dot."""
    lw = int(lw or s * 0.16)
    o = max(3, int(s * 0.035))
    r = s * 0.27
    ax, ay = cx, cy - s * 0.2
    pts = [(ax + r * math.cos(math.radians(a)), ay + r * math.sin(math.radians(a))) for a in range(170, 425, 5)]
    pts.append((cx, cy + s * 0.14))
    dense = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 2))
        dense += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    dense.append(pts[-1])
    for w, c in ((lw + 2 * o, outline), (lw, col)):
        for (x, y) in dense:   # stamp discs along the path: perfectly smooth, round ends
            d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=c)
    ey0 = cy + s * 0.42
    rx, ry = s * 0.19, s * 0.12
    d.ellipse([cx - rx - o, ey0 - ry - o, cx + rx + o, ey0 + ry + o], fill=outline)
    d.ellipse([cx - rx, ey0 - ry, cx + rx, ey0 + ry], fill=eye)
    pr = s * 0.075
    d.ellipse([cx - pr + s * 0.025, ey0 - pr, cx + pr + s * 0.025, ey0 + pr], fill=pupil)
    d.ellipse([cx + s * 0.05, ey0 - s * 0.05, cx + s * 0.085, ey0 - s * 0.015], fill=WHITE)


def glow_layer(size, cx, cy, r, col, a=110):
    g = Image.new("RGBA", size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (a,))
    return g.filter(ImageFilter.GaussianBlur(r * 0.45))


def hex2rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


# ---------------------------------------------------------------- avatar 800x800
A = Image.new("RGBA", (800, 800), NAVY)
A.alpha_composite(glow_layer(A.size, 400, 420, 300, hex2rgb(MINT), 70))
d = ImageDraw.Draw(A)
for k in range(28):   # faint stars
    x, y = (k * 197) % 800, (k * 331) % 800
    d.ellipse([x, y, x + 5, y + 5], fill=(244, 246, 250, 70))
mark(d, 400, 360, 520)
A.convert("RGB").save(os.path.join(OUT, "avatar_800.png"))

# ---------------------------------------------------------------- watermark 150x150 (transparent)
Wm = Image.new("RGBA", (600, 600), (0, 0, 0, 0))
dw = ImageDraw.Draw(Wm)
dw.ellipse([20, 20, 580, 580], fill=hex2rgb(NAVY) + (235,))
mark(dw, 300, 270, 400)
Wm.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, "watermark_150.png"))

# ---------------------------------------------------------------- banner 2560x1440
B = Image.new("RGBA", (2560, 1440), NAVY)
db = ImageDraw.Draw(B)
# soft diagonal bands
for k in range(-4, 14):
    x = k * 260
    db.polygon([(x, 0), (x + 120, 0), (x - 600, 1440), (x - 720, 1440)], fill=hex2rgb(NAVY2) + (255,))
B.alpha_composite(glow_layer(B.size, 1280, 720, 520, hex2rgb(MINT), 55))
db = ImageDraw.Draw(B)
# doodles outside the safe area (decorative only): planets, gears, question marks, little eyes
import random
rnd = random.Random(3)
placed = []
for k in range(200):
    if len(placed) >= 22:
        break
    x, y = rnd.uniform(60, 2500), rnd.uniform(60, 1380)
    if 380 < x < 2180 and 380 < y < 1060:
        continue
    if any(math.hypot(x - px, y - py) < 260 for px, py in placed):
        continue
    placed.append((x, y))
    kind = k % 4
    c = [MINT, GOLD, CORAL, WHITE][k % 4]
    s = rnd.uniform(40, 90)
    if kind == 0:
        db.ellipse([x - s, y - s, x + s, y + s], outline=c, width=8)
        db.arc([x - s * 1.6, y - s * 0.45, x + s * 1.6, y + s * 0.45], 200, 340, fill=c, width=6)
    elif kind == 1:
        mark(db, x, y, s * 1.6, col=c, lw=int(s * 0.25))
    elif kind == 2:   # four-point sparkle
        db.polygon([(x, y - s), (x + s * 0.22, y - s * 0.22), (x + s, y), (x + s * 0.22, y + s * 0.22),
                    (x, y + s), (x - s * 0.22, y + s * 0.22), (x - s, y), (x - s * 0.22, y - s * 0.22)], fill=c)
    else:
        db.ellipse([x - s, y - s * 0.6, x + s, y + s * 0.6], fill=WHITE, outline=INK, width=6)
        db.ellipse([x - s * 0.35, y - s * 0.35, x + s * 0.35, y + s * 0.35], fill=INK)
# safe area content: mark + wordmark + tagline (centered, within 1546x423)
title = font(230, "BebasNeue-Regular.ttf")
tag = font(62, "SpaceMono-Bold.ttf")
tw = max(db.textlength("WHYFORIA", font=title), db.textlength("every why, explained", font=tag))
group = 260 + 40 + tw
x0 = 1280 - group / 2
mark(db, x0 + 130, 690, 300)
db.text((x0 + 300, 690), "WHYFORIA", font=title, fill=WHITE, anchor="lm")
db.text((x0 + 306, 835), "every why, explained", font=tag, fill=MINT, anchor="lm")
B.convert("RGB").save(os.path.join(OUT, "banner_2560x1440.png"))
# safe-area check overlay (for review only)
C = B.copy()
dc = ImageDraw.Draw(C)
dc.rectangle([507, 508, 2053, 931], outline="#FF3D57", width=4)
C.convert("RGB").resize((1280, 720)).save(os.path.join(OUT, "banner_safe_check.png"))
print("ok")
