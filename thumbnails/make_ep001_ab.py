"""A/B test candidates for ep. 001 (9 Dec 2026, after 1.6k impressions at 3% CTR).
F5 stays the control; H and I are bolder: one big face, one big number.
Writes thumbnails/ep001/ep001_thumb_{H,I}.png + ep001_thumbs_ab_preview.png / _phone.png."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text
from kit27 import (INK, WHITE, AI, ALARM, GOLD, hexc, glow, fillstroke, rrect, Person, agent,
                   calendar_page, datacenter_bg, vignette)

OUT = os.path.join(os.path.dirname(__file__), "ep001")
W, H = 1920, 1080
T = 2.3


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s)
    c.scale(1280 / W, 1280 / W)
    return s, c


def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()


def stroke_text(c, s, x, y, size, col, align="center", ink=16, ink_col=INK):
    for k in range(16):
        a = k * math.pi / 8
        text(c, s, x + ink * math.cos(a), y + ink * math.sin(a), ink_col, align=align, face="Bebas Neue", size=size, bold=False)
    text(c, s, x, y, col, align=align, face="Bebas Neue", size=size, bold=False)


def save(s, name):
    p = os.path.join(OUT, name); s.write_to_png(p); print("wrote", p); return p


# H: one scared face, close, staring at the AI eye; the 2026 page is tearing off
s, c = canvas()
bg(c, hexc("0E1730"), hexc("04070E"))
datacenter_bg(c, T, 0.8, rows=3, horizon=700)
glow(c, 1440, 420, 760, ALARM, 0.45)
glow(c, 1440, 420, 420, AI, 0.5)
agent(c, T, 4, 1440, 430, size=2.3, look=(-1, 0.25), alert=0.8)
Person("everyday", seed=401, scale=2.6).draw(c, T, 470, 1900, facing=1, action="idle", look=(1, -0.3), fear=1.0)
c.new_path(); c.save(); c.translate(472, 668); c.scale(1, 1.25); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore()
fillstroke(c, hexc("3A1420"), 8)
calendar_page(c, T, 900, 210, "Dec", 2026, tear=0.4, scale=0.55, col=ALARM)
vignette(c, 0.5)
stroke_text(c, "NEXT YEAR?", 1440, 1030, 230, GOLD, ink=20)
ph = save(s, "ep001_thumb_H.png")

# I: the report card on a bright page: their own score, so far
s, c = canvas()
bg(c, hexc("FFE36E"), hexc("FFC93C"))
glow(c, 1520, 330, 520, AI, 0.35)
agent(c, T, 4, 1520, 360, size=1.35, look=(-1, 0.3), alert=0.3)
c.save(); c.translate(720, 520); c.rotate(-0.04)
rrect(c, -360, -420, 720, 840, 34); fillstroke(c, WHITE, 14)
text(c, "AI 2027 · SO FAR", 0, -290, INK, align="center", face="Bebas Neue", size=92, bold=False)
text(c, "75%", 0, 140, ALARM, align="center", face="Bebas Neue", size=400, bold=False)
text(c, "ON PACE", 0, 330, INK, align="center", face="Bebas Neue", size=120, bold=False)
c.restore()
Person("researcher", seed=3, scale=0.85).draw(c, T, 1300, 930, facing=-1, action="head_hands", look=(-1, -0.5), fear=1.0)
stroke_text(c, "THEY GRADED IT", 1560, 1035, 130, WHITE, ink=14)
pi = save(s, "ep001_thumb_I.png")

pf = os.path.join(OUT, "ep001_thumb_F5.png")
items = [("F5 (acum)", pf), ("H", ph), ("I", pi)]
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 640 + 40, 360 + 20)
p = cairo.Context(prev); p.set_source_rgb(0.95, 0.95, 0.95); p.paint()
for i, (lab, pth) in enumerate(items):
    im = cairo.ImageSurface.create_from_png(pth)
    p.save(); p.translate(10 + i * 650, 10); p.scale(0.5, 0.5); p.set_source_surface(im, 0, 0); p.paint(); p.restore()
    p.set_source_rgb(1, 0.2, 0.3); p.select_font_face("Sans", 0, 1); p.set_font_size(28)
    p.move_to(20 + i * 650, 45); p.show_text(lab)
prev.write_to_png(os.path.join(OUT, "ep001_thumbs_ab_preview.png"))

phone = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 250 + 40, 141 + 20)
q = cairo.Context(phone); q.set_source_rgb(0.06, 0.06, 0.06); q.paint()
for i, (lab, pth) in enumerate(items):
    im = cairo.ImageSurface.create_from_png(pth)
    q.save(); q.translate(10 + i * 260, 10); q.scale(250 / 1280, 250 / 1280); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
phone.write_to_png(os.path.join(OUT, "ep001_thumbs_ab_phone.png"))
