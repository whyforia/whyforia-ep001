"""M4: M3's world (dusk city, drones, the Agent-4 eye), but ONE big scared face, and circuit
traces on the monolith so it reads as AI, not a UFO (owner, 9 Dec 2026 20:07)."""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text
from kit27 import AI, ALARM, hexc, glow, line, circle, Person, agent, sky, city, ground, vignette, drone
sys.path.insert(0, os.path.dirname(__file__))
from make_ep001_M import canvas, text_block

OUT = os.path.join(os.path.dirname(__file__), "ep001")
T = 2.3
MX, MY, MS = 1560, 430, 2.4


def circuits(c, x0, x1, y0, y1, seed=9):
    r = random.Random(seed)
    for k in range(11):
        x = r.uniform(x0 + 20, x1 - 20); y = r.uniform(y0, y1)
        pts = [(x, y)]
        for _ in range(3):
            if r.random() < 0.5:
                x = min(x1 - 10, max(x0 + 10, x + r.choice((-1, 1)) * r.uniform(40, 120)))
            else:
                y += r.uniform(50, 130)
            pts.append((x, y))
        line(c, pts, 5, AI, 0.55)
        circle(c, *pts[-1], 8); c.set_source_rgba(*AI, 0.8); c.fill()
    for k in range(9):
        text(c, r.choice(("01", "10", "011", "1101")), r.uniform(x0 + 30, x1 - 60), r.uniform(y0 + 40, y1),
             (*AI,), align="left", face="Noto Sans Mono", size=30, bold=False)


s, c = canvas()
sky(c, T, 0.95, stars=0.8)
g = cairo.LinearGradient(0, 300, 0, 900)
g.add_color_stop_rgba(0, *ALARM, 0.0); g.add_color_stop_rgba(1, *ALARM, 0.38)
c.rectangle(0, 300, 1920, 600); c.set_source(g); c.fill()
glow(c, MX, 330, 820, ALARM, 0.3); glow(c, MX, 300, 520, AI, 0.5)
agent(c, T, 4, MX, MY, size=MS, look=(-1, 0.5), alert=0.9)
circuits(c, MX - 290, MX + 290, 250, 560)
for k, (dx, dy, sc, f) in enumerate(((820, 170, 0.8, 1), (1180, 90, 0.6, 1), (1850, 200, 0.8, -1),
                                     (1050, 330, 0.55, -1), (640, 330, 0.55, 1))):
    drone(c, T + k, dx, dy, s=sc, facing=f)
city(c, T, 0.95, y=900, seed=5, lit=0.35)
ground(c, 0.95, y=900)
Person("everyday", seed=401, scale=2.6).draw(c, T, 1120, 1880, facing=1, action="idle", look=(1, -0.6), fear=1.0, mouth="scream")
vignette(c, 0.4)
text_block(c)
p = os.path.join(OUT, "ep001_thumb_M4.png"); s.write_to_png(p)

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 20 + 161)
q = cairo.Context(prev); q.set_source_rgb(0.95, 0.95, 0.95); q.paint()
for i, (lab, pth) in enumerate((("M3 (acum)", os.path.join(OUT, "ep001_thumb_M3.png")), ("M4", p))):
    im = cairo.ImageSurface.create_from_png(pth)
    q.save(); q.translate(10 + i * 650, 10); q.scale(0.5, 0.5); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
    q.save(); q.translate(10 + i * 650, 380); q.scale(250 / 1280, 250 / 1280); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
    q.set_source_rgb(1, 0.85, 0.2); q.select_font_face("Sans", 0, 1); q.set_font_size(26); q.move_to(290 + i * 650, 420); q.show_text(lab)
prev.write_to_png(os.path.join(OUT, "ep001_thumbs_M4_preview.png"))
