"""M: K's text ("IT BEGINS." + 2027 tag) with the episode's characters (owner, 9 Dec 2026 19:58).
M1 = close scared face + the Agent-4 monolith; M2 = a small crowd of the episode's people looking up at it."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.argv = [sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("ab2", os.path.join(os.path.dirname(__file__), "make_ep001_ab2.py"))
# reuse helpers without re-running ab2's drawing: copy the few we need
import cairo
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
from engine import text
from kit27 import INK, WHITE, AI, ALARM, hexc, glow, fillstroke, Person, agent, datacenter_bg, vignette

OUT = os.path.join(os.path.dirname(__file__), "ep001")
W, H, T = 1920, 1080, 2.3


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s); c.scale(1280 / W, 1280 / W); return s, c


def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()


def big(c, s_, x, y, size, col=WHITE, align="left"):
    for k in range(12):
        a = k * math.pi / 6
        text(c, s_, x + 10 * math.cos(a), y + 10 * math.sin(a), INK, align=align, face="Bebas Neue", size=size, bold=False)
    text(c, s_, x, y, col, align=align, face="Bebas Neue", size=size, bold=False)


def red_box(c, s_, x, y, size, pad=30):
    c.select_font_face("Bebas Neue"); c.set_font_size(size)
    w = c.text_extents(s_).x_advance
    c.new_path(); c.rectangle(x - pad, y - size * 0.86, w + 2 * pad, size); c.set_source_rgb(*ALARM); c.fill()
    text(c, s_, x, y, WHITE, align="left", face="Bebas Neue", size=size, bold=False)


def o_mouth(c, x, y, r=27):
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, 1.25); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
    fillstroke(c, hexc("3A1420"), 8)


def text_block(c):
    big(c, "IT", 90, 430, 290)
    big(c, "BEGINS.", 90, 710, 290)
    red_box(c, "2027", 125, 900, 150)


def main():
    paths = []
    # M1: the monolith looms; our everyman, close, mouth open
    s, c = canvas()
    bg(c, hexc("0B1122"), hexc("03050B"))
    datacenter_bg(c, T, 0.9, rows=3, horizon=760)
    glow(c, 1500, 420, 700, ALARM, 0.35); glow(c, 1500, 380, 420, AI, 0.45)
    agent(c, T, 4, 1560, 470, size=2.1, look=(-1, 0.3), alert=0.8)
    Person("everyday", seed=401, scale=2.5).draw(c, T, 1060, 1900, facing=1, action="idle", look=(1, -0.4), fear=1.0)
    o_mouth(c, 1062, 668)
    vignette(c, 0.4)
    text_block(c)
    s.write_to_png(os.path.join(OUT, "ep001_thumb_M1.png")); paths.append(("M1", os.path.join(OUT, "ep001_thumb_M1.png")))

    # M2: the people of the episode (researcher, CEO, politician, everyman) look up at the monolith
    s, c = canvas()
    bg(c, hexc("0B1122"), hexc("03050B"))
    datacenter_bg(c, T, 0.9, rows=3, horizon=760)
    glow(c, 1320, 380, 760, ALARM, 0.3); glow(c, 1320, 360, 460, AI, 0.5)
    agent(c, T, 4, 1320, 420, size=2.0, look=(0, 1), alert=0.8)
    for kind, seed, x, act in (("researcher", 3, 860, "head_hands"), ("ceo", 12, 1080, "idle"),
                               ("politician", 61, 1560, "cower"), ("everyday", 401, 1780, "head_hands")):
        Person(kind, seed=seed, scale=0.95).draw(c, T, x, 1110, facing=1 if x < 1320 else -1, action=act, look=(0.4 if x < 1320 else -0.4, -1), fear=1.0)
    vignette(c, 0.4)
    text_block(c)
    s.write_to_png(os.path.join(OUT, "ep001_thumb_M2.png")); paths.append(("M2", os.path.join(OUT, "ep001_thumb_M2.png")))

    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 20 + 161)
    p = cairo.Context(prev); p.set_source_rgb(0.95, 0.95, 0.95); p.paint()
    for i, (lab, pth) in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(pth)
        p.save(); p.translate(10 + i * 650, 10); p.scale(0.5, 0.5); p.set_source_surface(im, 0, 0); p.paint(); p.restore()
        p.save(); p.translate(10 + i * 650, 380); p.scale(250 / 1280, 250 / 1280); p.set_source_surface(im, 0, 0); p.paint(); p.restore()
        p.set_source_rgb(1, 0.85, 0.2); p.select_font_face("Sans", 0, 1); p.set_font_size(28); p.move_to(560 + i * 650, 45); p.show_text(lab)
    prev.write_to_png(os.path.join(OUT, "ep001_thumbs_M_preview.png"))


if __name__ == "__main__":
    main()
