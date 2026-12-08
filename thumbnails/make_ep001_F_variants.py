"""Variants of thumbnail F ("2035. NO PEOPLE.") with better text contrast.
Same scene and same texts; only the text treatment / light changes.
Writes thumbnails/ep001/ep001_thumb_F{1..4}.png + ep001_thumbs_preview_F.png."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text
from kit27 import (INK, WHITE, ALARM, GOLD, hexc, rrect, fillstroke, Person, sky, vignette,
                   solar_field, dome_building, drone)

OUT = os.path.join(os.path.dirname(__file__), "ep001")
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
T = 2.3


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s)
    c.scale(1280 / W, 1280 / W)
    return s, c


def stroke_text(c, s, x, y, size, col, align="center", ink=14, ink_col=INK):
    for k in range(16):
        a = k * math.pi / 8
        text(c, s, x + ink * math.cos(a), y + ink * math.sin(a), ink_col, align=align, face="Bebas Neue", size=size, bold=False)
    text(c, s, x, y, col, align=align, face="Bebas Neue", size=size, bold=False)


def scene(c, temp=0.25, person_x=330):
    sky(c, T, temp)
    solar_field(c, T, temp, y0=620, rows=6)
    dome_building(c, T, 1450, 640, s=1.4)
    for k in range(4):
        drone(c, T + k, 260 + k * 420, 330 + 40 * (k % 2), s=0.8, facing=1)
    Person("everyday", seed=401, scale=0.85).draw(c, T, person_x, 1060, facing=1, action="idle", look=(1, -0.5), fear=0.6)


def band(c, y, h, col, a=1.0):
    c.rectangle(0, y, W, h)
    c.set_source_rgba(*col, a)
    c.fill()


def save(s, name):
    p = os.path.join(OUT, name)
    s.write_to_png(p)
    print("wrote", p)
    return p


paths = []

# F1: same daylight scene, a solid ink band under the big line, a softer band on top
s, c = canvas()
scene(c)
band(c, 0, 230, INK, 0.82)
band(c, 835, 245, INK, 0.92)
stroke_text(c, "IT'S ALMOST 2027", 1100, 165, 110, GOLD)
stroke_text(c, "2035. NO PEOPLE.", 1100, 1020, 160, WHITE)
paths.append(save(s, "ep001_thumb_F1.png"))

# F2: dusk light (darker scene) + strong vignette, big white line with a thick outline
s, c = canvas()
scene(c, temp=0.85)
vignette(c, 0.75)
g = cairo.LinearGradient(0, 700, 0, H)
g.add_color_stop_rgba(0, 0.03, 0.04, 0.08, 0)
g.add_color_stop_rgba(1, 0.03, 0.04, 0.08, 0.9)
c.rectangle(0, 700, W, H - 700); c.set_source(g); c.fill()
stroke_text(c, "IT'S ALMOST 2027", 1100, 170, 110, GOLD, ink=16)
stroke_text(c, "2035. NO PEOPLE.", 1100, 1015, 165, WHITE, ink=18)
paths.append(save(s, "ep001_thumb_F2.png"))

# F3: alarm-red label behind the big line, ink pill behind the top line
s, c = canvas()
scene(c)
c.save(); c.translate(1100, 950); c.rotate(-0.03)
rrect(c, -560, -105, 1120, 190, 26); fillstroke(c, ALARM, 12)
c.restore()
stroke_text(c, "2035. NO PEOPLE.", 1100, 1005, 150, WHITE, ink=10)
rrect(c, 760, 60, 680, 150, 75); fillstroke(c, INK, 8)
text(c, "IT'S ALMOST 2027", 1100, 165, GOLD, align="center", face="Bebas Neue", size=105, bold=False)
paths.append(save(s, "ep001_thumb_F3.png"))

# F4: yellow label with ink text on the big line (black-on-yellow), top line white on ink
s, c = canvas()
scene(c)
c.save(); c.translate(1100, 950); c.rotate(0.025)
rrect(c, -560, -105, 1120, 190, 26); fillstroke(c, GOLD, 12)
c.restore()
text(c, "2035. NO PEOPLE.", 1100, 1005, INK, align="center", face="Bebas Neue", size=150, bold=False)
rrect(c, 760, 60, 680, 150, 75); fillstroke(c, INK, 8)
text(c, "IT'S ALMOST 2027", 1100, 165, WHITE, align="center", face="Bebas Neue", size=105, bold=False)
paths.append(save(s, "ep001_thumb_F4.png"))

# F5: like F1, but the bottom line sits in a smaller ink box, clear of the puppet's legs
s, c = canvas()
scene(c)
band(c, 0, 230, INK, 0.82)
rrect(c, 560, 865, 1080, 195, 28)
c.set_source_rgba(*INK, 0.92); c.fill()
stroke_text(c, "2035. NO PEOPLE.", 1100, 1015, 150, WHITE)
stroke_text(c, "IT'S ALMOST 2027", 1100, 165, 110, GOLD)
paths.append(save(s, "ep001_thumb_F5.png"))

# preview: 2x2 at half size + one row at phone size
paths = paths[-1:] + paths[:1]  # F5 next to F1
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 20)
p = cairo.Context(prev)
p.set_source_rgb(0.95, 0.95, 0.95); p.paint()
for i, pth in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(pth)
    p.save(); p.translate(10 + (i % 2) * 650, 10 + (i // 2) * 370); p.scale(0.5, 0.5)
    p.set_source_surface(im, 0, 0); p.paint(); p.restore()
    p.set_source_rgb(1, 0.85, 0.2); p.select_font_face("Sans", 0, 1); p.set_font_size(30)
    p.move_to(20 + (i % 2) * 650, 45 + (i // 2) * 370); p.show_text(("F5", "F1")[i])
prev.write_to_png(os.path.join(OUT, "ep001_thumbs_preview_F.png"))

phone = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 250 + 30, 141 + 20)
q = cairo.Context(phone)
q.set_source_rgb(0.06, 0.06, 0.06); q.paint()
for i, pth in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(pth)
    q.save(); q.translate(10 + i * 260, 10); q.scale(250 / 1280, 250 / 1280)
    q.set_source_surface(im, 0, 0); q.paint(); q.restore()
phone.write_to_png(os.path.join(OUT, "ep001_thumbs_phone_F.png"))
