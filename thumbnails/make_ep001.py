"""Ep. 001 thumbnails, drawn in code with the episode's own characters (kit27).
Writes thumbnails/ep001/ep001_thumb_{A,B,C}.png (1280x720) + a side-by-side preview."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
import engine
from engine import text
from kit27 import (INK, WHITE, AI, ALARM, GOLD, hexc, glow, circle, fillstroke, line, Person, agent, sky,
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


# ---- round 2 (owner, 8 Dec 09:58): more options, same story, different hooks
from kit27 import room, newspaper, solar_field, dome_building, drone, server_rack, agent_swarm

# D: the 2026 page tears off and the AI eye is behind it
s, c = canvas()
bg(c, hexc("0E1730"), hexc("04070E"))
glow(c, 1180, 500, 700, AI, 0.6)
agent(c, T, 4, 1180, 560, size=1.7, look=(-1, 0.2), alert=0.3)
calendar_page(c, T, 560, 520, "Dec", 2026, tear=0.35, scale=1.15, col=ALARM)
Person("everyday", seed=31, scale=0.7).draw(c, T, 300, 1050, facing=1, action="cower", look=(1, -1), fear=1.0)
stroke_text(c, "IT'S ALMOST 2027", 960, 190, 170, WHITE, align="center")
vignette(c, 0.45)
pd = save(s, "ep001_thumb_D.png")

# E: the vote - ten hands, 6 to 4, a red "KEEP GOING"
s, c = canvas()
bg(c, hexc("1D1530"), hexc("080611"))
glow(c, 960, 340, 600, ALARM, 0.35)
agent(c, T, 4, 960, 300, size=1.0, look=(0, 1), alert=0.6)
for k in range(10):
    kind = ["politician", "ceo", "researcher", "author", "politician"][k % 5]
    up = k < 6
    Person(kind, seed=60 + k, scale=0.5).draw(c, T, 160 + k * 178, 1060, facing=1 if k < 5 else -1,
                                              action="vote" if up else "head_hands", look=(0, -1) if up else (0, 1), fear=0.0 if up else 0.9)
stroke_text(c, "6 TO 4", 960, 680, 260, ALARM, align="center")
stroke_text(c, "IT'S ALMOST 2027", 960, 160, 120, WHITE, align="center")
vignette(c, 0.4)
pe = save(s, "ep001_thumb_E.png")

# F: the quiet world of 2035 - solar fields, domes, no people; one last human looks at it
s, c = canvas()
sky(c, T, 0.25)
solar_field(c, T, 0.25, y0=620, rows=6)
dome_building(c, T, 1450, 640, s=1.4)
for k in range(4):
    drone(c, T + k, 260 + k * 420, 330 + 40 * (k % 2), s=0.8, facing=1)
Person("everyday", seed=401, scale=0.85).draw(c, T, 330, 1060, facing=1, action="idle", look=(1, -0.5), fear=0.6)
stroke_text(c, "2035. NO PEOPLE.", 1100, 1010, 150, WHITE, align="center")
stroke_text(c, "IT'S ALMOST 2027", 1100, 170, 110, GOLD, align="center")
pf = save(s, "ep001_thumb_F.png")

# G: a wall of copies - 300,000 eyes, one small researcher in front
s, c = canvas()
bg(c, hexc("07101F"), hexc("020409"))
agent_swarm(c, T, 4, 9, 4, 260, 170, 175, 0.42, seed=4)
glow(c, 960, 520, 700, AI, 0.3)
Person("researcher", seed=3, scale=0.62).draw(c, T, 960, 860, facing=1, action="head_hands", look=(0, -1), fear=1.0)
stroke_text(c, "IT'S ALMOST 2027", 960, 1030, 150, WHITE, align="center")
vignette(c, 0.5)
pg = save(s, "ep001_thumb_G.png")

prev2 = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 2 * 360 + 30)
p2 = cairo.Context(prev2)
p2.set_source_rgb(0.95, 0.95, 0.95); p2.paint()
for i, p in enumerate((pd, pe, pf, pg)):
    im = cairo.ImageSurface.create_from_png(p)
    p2.save(); p2.translate(10 + (i % 2) * 650, 10 + (i // 2) * 370); p2.scale(0.5, 0.5)
    p2.set_source_surface(im, 0, 0); p2.paint(); p2.restore()
    p2.set_source_rgb(1, 0.85, 0.2); p2.select_font_face("Sans", 0, 1); p2.set_font_size(30)
    p2.move_to(20 + (i % 2) * 650, 45 + (i // 2) * 370); p2.show_text("DEFG"[i])
prev2.write_to_png(os.path.join(OUT, "ep001_thumbs_preview_2.png"))

# side-by-side preview at phone size
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 420 + 40, 236 + 20)
pc_ = cairo.Context(prev)
pc_.set_source_rgb(0.95, 0.95, 0.95); pc_.paint()
for i, p in enumerate((pa, pb, pc)):
    im = cairo.ImageSurface.create_from_png(p)
    pc_.save(); pc_.translate(10 + i * 430, 10); pc_.scale(420 / 1280, 420 / 1280)
    pc_.set_source_surface(im, 0, 0); pc_.paint(); pc_.restore()
prev.write_to_png(os.path.join(OUT, "ep001_thumbs_preview.png"))
