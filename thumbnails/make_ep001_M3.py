"""M3: like M2 (IT BEGINS. + 2027, the episode's people looking up) but outdoors:
dusk street, the city skyline, the Agent-4 monolith towering over the city (owner, 9 Dec 2026 20:01)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from kit27 import INK, AI, ALARM, hexc, glow, Person, agent, sky, city, ground, vignette, drone
sys.path.insert(0, os.path.dirname(__file__))
from make_ep001_M import canvas, text_block

OUT = os.path.join(os.path.dirname(__file__), "ep001")
T = 2.3

s, c = canvas()
sky(c, T, 0.95, stars=0.8)
g = cairo.LinearGradient(0, 300, 0, 900)
g.add_color_stop_rgba(0, *ALARM, 0.0); g.add_color_stop_rgba(1, *ALARM, 0.35)
c.rectangle(0, 300, 1920, 600); c.set_source(g); c.fill()
glow(c, 1320, 380, 820, ALARM, 0.3)
glow(c, 1320, 330, 520, AI, 0.5)
agent(c, T, 4, 1320, 470, size=2.6, look=(0, 1), alert=0.9)
for k, (dx, dy, sc, f) in enumerate(((760, 150, 0.9, 1), (1010, 300, 0.7, 1), (1640, 170, 0.9, -1),
                                     (1820, 360, 0.75, -1), (560, 360, 0.6, 1), (1180, 110, 0.55, -1))):
    drone(c, T + k, dx, dy, s=sc, facing=f)
city(c, T, 0.95, y=900, seed=5, lit=0.35)
ground(c, 0.95, y=900)
for kind, seed, x, act, m in (("researcher", 3, 860, "arms_up", "scream"), ("ceo", 12, 1060, "point", "o"),
                              ("politician", 61, 1580, "shrug", "grimace"), ("everyday", 401, 1750, "arms_up", "frown")):
    Person(kind, seed=seed, scale=1.0).draw(c, T, x, 1060, facing=1 if x < 1320 else -1, action=act,
                                            look=(0.4 if x < 1320 else -0.4, -1), fear=1.0, mouth=m)
vignette(c, 0.4)
text_block(c)
p = os.path.join(OUT, "ep001_thumb_M3.png"); s.write_to_png(p)

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 640 + 20 + 250 + 10, 380)
q = cairo.Context(prev); q.set_source_rgb(0.95, 0.95, 0.95); q.paint()
im = cairo.ImageSurface.create_from_png(p)
q.save(); q.translate(10, 10); q.scale(0.5, 0.5); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
q.save(); q.translate(660, 10); q.scale(250 / 1280, 250 / 1280); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
prev.write_to_png(os.path.join(OUT, "ep001_thumbs_M3_preview.png"))
