"""Round 2 of A/B candidates for ep. 001, after looking at the AI 2027 videos that won
(AI In Context 11.5M, BBC 11.7M, Species 5.2M, DOAC clip 6.9M, TheAIGRID, AI Copium, Better Stack):
dark frame, one strong face or one glowing world, 2-4 huge words, one red accent box.
Writes ep001_thumb_{J,K,L}.png + ep001_thumbs_ab2_preview.png / _phone.png."""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text
from kit27 import (INK, WHITE, AI, ALARM, GOLD, US, CN, hexc, glow, fillstroke, rrect, Person, agent,
                   vignette, ellipse)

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


def big(c, s_, x, y, size, col=WHITE, align="left", shadow=True):
    if shadow:
        for k in range(12):
            a = k * math.pi / 6
            text(c, s_, x + 10 * math.cos(a), y + 10 * math.sin(a), INK, align=align, face="Bebas Neue", size=size, bold=False)
    text(c, s_, x, y, col, align=align, face="Bebas Neue", size=size, bold=False)


def red_box(c, s_, x, y, size, pad=40):
    c.select_font_face("Bebas Neue"); c.set_font_size(size)
    w = c.text_extents(s_).x_advance
    c.new_path(); c.rectangle(x - pad, y - size * 0.86, w + 2 * pad, size * 1.0)
    c.set_source_rgb(*ALARM); c.fill()
    text(c, s_, x, y, WHITE, align="left", face="Bebas Neue", size=size, bold=False)


def blob(c, cx, cy, rx, ry, seed, n=14):
    r = random.Random(seed)
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        k = 0.65 + 0.45 * r.random()
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    c.new_path(); c.move_to(*pts[0])
    for i in range(n):
        p0, p1 = pts[i], pts[(i + 1) % n]
        c.curve_to(p0[0] + (p1[0] - p0[0]) * 0.3, p0[1] + (p1[1] - p0[1]) * 0.3 - 0,
                   p1[0] - (p1[0] - p0[0]) * 0.3, p1[1] - (p1[1] - p0[1]) * 0.3, *p1)
    c.close_path()


def earth(c, x, y, r, land_col, light_col, seed=7):
    glow(c, x, y, r * 1.35, light_col, 0.35)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgb(0, *hexc("16213D")); g.add_color_stop_rgb(1, *hexc("05070F"))
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    rr = random.Random(seed)
    lands = [(-0.45, -0.25, 0.32, 0.22), (-0.3, 0.25, 0.16, 0.3), (0.15, -0.3, 0.28, 0.18),
             (0.3, 0.05, 0.22, 0.28), (0.55, -0.1, 0.2, 0.16), (0.05, 0.4, 0.12, 0.1)]
    for i, (dx, dy, rx, ry) in enumerate(lands):
        blob(c, x + dx * r, y + dy * r, rx * r, ry * r, seed + i)
        c.set_source_rgba(*land_col, 0.55); c.fill()
        for _ in range(170):
            a = rr.random() * 2 * math.pi; d = rr.random() ** 0.6
            px, py = x + dx * r + math.cos(a) * rx * r * d * 0.85, y + dy * r + math.sin(a) * ry * r * d * 0.85
            c.new_path(); c.arc(px, py, 1.5 + 3 * rr.random(), 0, 2 * math.pi)
            c.set_source_rgba(*light_col, 0.5 + 0.5 * rr.random()); c.fill()
    c.restore()
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_line_width(5); c.set_source_rgba(*light_col, 0.6); c.stroke()


def save(s, name):
    p = os.path.join(OUT, name); s.write_to_png(p); print("wrote", p); return p


# J: the "face + 2027 in a red box" format (TheAIGRID / Nate B Jones), with our scared everyman
s, c = canvas()
bg(c, hexc("0B1122"), hexc("03050B"))
earth(c, 1500, 1250, 620, ALARM, ALARM)
glow(c, 520, 520, 600, AI, 0.18)
Person("everyday", seed=401, scale=2.7).draw(c, T, 520, 1950, facing=1, action="idle", look=(1, -0.1), fear=1.0)
c.new_path(); c.save(); c.translate(522, 640); c.scale(1, 1.25); c.arc(0, 0, 27, 0, 2 * math.pi); c.restore()
fillstroke(c, hexc("3A1420"), 8)
big(c, "IT'S ALMOST", 1390, 330, 215, align="center")
red_box(c, "2027", 1150, 680, 330)
vignette(c, 0.35)
pj = save(s, "ep001_thumb_J.png")

# K: the world turns red (Species "It begins." / Better Stack glowing map), two words
s, c = canvas()
bg(c, hexc("060912"), hexc("020306"))
earth(c, 1250, 560, 470, ALARM, ALARM, seed=3)
big(c, "IT", 110, 470, 300)
big(c, "BEGINS.", 110, 760, 300)
red_box(c, "2027", 150, 960, 150, pad=30)
vignette(c, 0.4)
pk = save(s, "ep001_thumb_K.png")

# L: the board game (AI In Context): a map table, small US-blue and China-red pawns, one giant AI piece
s, c = canvas()
bg(c, hexc("0D1426"), hexc("03050B"))
glow(c, 960, 520, 700, AI, 0.22)
c.new_path(); c.save(); c.translate(960, 830); c.scale(1, 0.32); c.arc(0, 0, 900, 0, 2 * math.pi); c.restore()
c.set_source_rgb(*hexc("1C3B6E")); c.fill_preserve(); c.set_line_width(10); c.set_source_rgb(*INK); c.stroke()
for i, (dx, dy, rx, ry) in enumerate([(-520, -40, 230, 70), (-320, 120, 120, 60), (40, -60, 260, 80), (380, 40, 230, 80), (640, -50, 140, 50)]):
    blob(c, 960 + dx, 830 + dy, rx, ry, 20 + i)
    c.set_source_rgb(*hexc("3F7D5C")); c.fill()


def pawn(x, y, s_, col):
    c.new_path(); c.move_to(x - 34 * s_, y); c.line_to(x - 16 * s_, y - 70 * s_); c.line_to(x + 16 * s_, y - 70 * s_); c.line_to(x + 34 * s_, y); c.close_path()
    fillstroke(c, col, 6)
    c.new_path(); c.arc(x, y - 88 * s_, 24 * s_, 0, 2 * math.pi); fillstroke(c, col, 6)


for k in range(7):
    pawn(330 + k * 70, 900 + (k % 2) * 30, 0.9, US)
for k in range(7):
    pawn(1170 + k * 70, 900 + (k % 2) * 30, 0.9, CN)
glow(c, 960, 520, 360, AI, 0.5)
agent(c, T, 4, 960, 560, size=1.45, look=(0, 0.4), alert=0.4)
big(c, "WHO WINS 2027?", 960, 190, 190, align="center")
vignette(c, 0.4)
pl = save(s, "ep001_thumb_L.png")

items = [("F5 (acum)", os.path.join(OUT, "ep001_thumb_F5.png")), ("J", pj), ("K", pk), ("L", pl)]
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 2 * 360 + 30)
p = cairo.Context(prev); p.set_source_rgb(0.95, 0.95, 0.95); p.paint()
for i, (lab, pth) in enumerate(items):
    im = cairo.ImageSurface.create_from_png(pth)
    p.save(); p.translate(10 + (i % 2) * 650, 10 + (i // 2) * 370); p.scale(0.5, 0.5); p.set_source_surface(im, 0, 0); p.paint(); p.restore()
    p.set_source_rgb(1, 0.85, 0.2); p.select_font_face("Sans", 0, 1); p.set_font_size(28)
    p.move_to(20 + (i % 2) * 650, 45 + (i // 2) * 370); p.show_text(lab)
prev.write_to_png(os.path.join(OUT, "ep001_thumbs_ab2_preview.png"))

phone = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * 250 + 50, 141 + 20)
q = cairo.Context(phone); q.set_source_rgb(0.06, 0.06, 0.06); q.paint()
for i, (lab, pth) in enumerate(items):
    im = cairo.ImageSurface.create_from_png(pth)
    q.save(); q.translate(10 + i * 260, 10); q.scale(250 / 1280, 250 / 1280); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
phone.write_to_png(os.path.join(OUT, "ep001_thumbs_ab2_phone.png"))
