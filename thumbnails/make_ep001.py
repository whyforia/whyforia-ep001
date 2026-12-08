"""Ep. 001 thumbnails, drawn in code with the episode's own characters (kit27).
Writes thumbnails/ep001/ep001_thumb_{A,B,C}.png (1280x720) + a side-by-side preview."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
import engine
from engine import text
from kit27 import (INK, WHITE, AI, ALARM, GOLD, hexc, glow, circle, fillstroke, line, Person, agent,
                   calendar_page, datacenter_bg, void, city, vignette, rrect)

OUT = os.path.join(os.path.dirname(__file__), "ep001")
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
T = 2.3  # a moment where everyone has their eyes open


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s)
    c.scale(1280 / W, 1280 / W)
    return s, c


def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(1, *bot)
    c.rectangle(0, 0, W, H)
    c.set_source(g)
    c.fill()


def stroke_text(c, s, x, y, size, col, align="left", ink=14):
    """Big thumbnail text with a thick ink outline (reads at phone size)."""
    for dx, dy in [(a * ink * math.cos(k), a * ink * math.sin(k)) for k in [i * math.pi / 8 for i in range(16)] for a in (1,)]:
        text(c, s, x + dx, y + dy, INK, align=align, face="Bebas Neue", size=size, bold=False)
    text(c, s, x, y, col, align=align, face="Bebas Neue", size=size, bold=False)


def save(s, name):
    p = os.path.join(OUT, name)
    s.write_to_png(p)
    print("wrote", p)
    return p


# A: the monolith (Agent-4) looms over a small researcher; the 2027 page is already torn
s, c = canvas()
bg(c, hexc("101A33"), hexc("05080F"))
datacenter_bg(c, T, 1.0, rows=4, horizon=620)
glow(c, 1330, 470, 620, AI, 0.55)
agent(c, T, 4, 1330, 560, size=1.9, look=(-1, 0.3), alert=0.2)
Person("researcher", seed=3, scale=0.8).draw(c, T, 560, 860, facing=1, action="head_hands", look=(1, -1), fear=1.0)
calendar_page(c, T, 330, 300, "Jan", 2027, tear=0.18, scale=0.62, col=ALARM)
stroke_text(c, "IT'S ALMOST 2027", 960, 1030, 160, WHITE, align="center")
vignette(c, 0.5)
pa = save(s, "ep001_thumb_A.png")

# B: the report card - the authors' own score - and the eye behind it
s, c = canvas()
bg(c, hexc("1B2440"), hexc("0A0F1E"))
city(c, T, 0.9, y=1080, lit=0.3)
glow(c, 1500, 380, 500, AI, 0.5)
agent(c, T, 4, 1500, 470, size=1.5, look=(-1, 0))
rrect(c, 330, 170, 640, 760, 30)
fillstroke(c, WHITE, 12)
text(c, "REPORT CARD", 650, 300, INK, align="center", face="Bebas Neue", size=90, bold=False)
text(c, "65%", 650, 650, ALARM, align="center", face="Bebas Neue", size=340, bold=False)
text(c, "OF THE PACE", 650, 820, INK, align="center", face="Bebas Neue", size=90, bold=False)
Person("author", seed=21, scale=0.75).draw(c, T, 1080, 1060, facing=-1, action="point", look=(-1, -1), fear=0.4)
stroke_text(c, "THEY GRADED IT", 1480, 1010, 130, GOLD, align="center")
vignette(c, 0.45)
pb = save(s, "ep001_thumb_B.png")

# C: one person, two endings: the green road and the red one
s, c = canvas()
bg(c, hexc("162038"), hexc("070B16"))
for side, col, x in ((-1, AI, 380), (1, ALARM, 1540)):
    glow(c, x, 360, 520, col, 0.55)
c.new_path()
c.move_to(760, 1080); c.line_to(940, 640); c.line_to(980, 640); c.line_to(1160, 1080)
c.close_path(); fillstroke(c, hexc("2A3550"), 8)
for col, pts in ((AI, [(960, 640), (700, 470), (420, 380)]), (ALARM, [(960, 640), (1220, 470), (1500, 380)])):
    line(c, pts, 90, col, 0.9)
    line(c, pts, 10, INK)
agent(c, T, 5, 380, 330, size=0.9)
agent(c, T, "C", 1540, 330, size=0.9, alert=1.0)
Person("everyday", seed=401, scale=0.8).draw(c, T, 960, 1050, facing=1, action="think", look=(1, -1), fear=0.8)
stroke_text(c, "ONLY 2 ENDINGS", 960, 200, 170, WHITE, align="center")
vignette(c, 0.45)
pc = save(s, "ep001_thumb_C.png")

# side-by-side preview at phone size
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 420 + 40, 236 + 20)
pc_ = cairo.Context(prev)
pc_.set_source_rgb(0.95, 0.95, 0.95); pc_.paint()
for i, p in enumerate((pa, pb, pc)):
    im = cairo.ImageSurface.create_from_png(p)
    pc_.save(); pc_.translate(10 + i * 430, 10); pc_.scale(420 / 1280, 420 / 1280)
    pc_.set_source_surface(im, 0, 0); pc_.paint(); pc_.restore()
prev.write_to_png(os.path.join(OUT, "ep001_thumbs_preview.png"))
