"""Whyforia ep. 001 — every shot, keyed by the narrator line it sits on.

A shot is fn(ctx, t, d, alt) drawn in 1920x1080. alt=True is the second framing when a line is long and is
cut on a word (different camera + secondary action; never a copy of the first framing).
Rules enforced here and in ep001.check(): shots <= 5 s, characters always moving, anyone/anything that
travels faces where it goes (walk()/walk_robot()/drone facing from direction), nothing repeats.
No sources on screen (they live in the description).
"""
import math
import random

from engine import W, H, rgba, text, rrect, clamp, ease_in_out, ease_out
from kit27 import (INK, WHITE, AI, AI_DIM, ALARM, GOLD, CN, US, TAU, hexc, mix, pal, line, circle, ellipse,
                   fillstroke, outline, glow, noise1, pop, cam, sky, clouds, ground, room, datacenter_bg, void,
                   city, Person, walk, agent, agent_swarm, building, server_rack, calendar_page, big_label,
                   mono_label, laptop, code_screen, newspaper, chart_up, drone, robot_worker, walk_robot,
                   solar_field, cooling_tower, dome_building, flash_title)

SHOTS = {}


def shot(lid):
    def deco(fn):
        SHOTS[lid] = fn
        return fn
    return deco


# the cast of this episode
CEO = Person("ceo", seed=1, skin=hexc("EAC6A0"))
RES = Person("researcher", seed=2, skin=hexc("B07A55"))
WB = Person("whistle", seed=3, skin=hexc("F1C9A5"))
POL = Person("politician", seed=4, skin=hexc("D9A77F"))
GEN = Person("general", seed=5, skin=hexc("8A5A3C"))
EVE = Person("everyday", seed=6, skin=hexc("D9A77F"))
COD = Person("coder", seed=7, skin=hexc("F1C9A5"))
SPY = Person("spy", seed=8, skin=hexc("D9A77F"))
DC = Person("deepcent", seed=9, skin=hexc("EAC6A0"))
AUTH = [Person("author", seed=20 + k, skin=Person.SKINS[k]) for k in range(5)]
for _k, _c in enumerate(("4A5568", "6B4E9B", "2F7D6B", "A0522D", "3D5A80")):
    AUTH[_k].L["body"] = hexc(_c)
AUTH[1].L["hair_style"], AUTH[3].L["hair_style"] = "bob", "bun"
AUTH[2].L["glasses"] = True
PROT = [Person("protester", seed=30 + k, skin=Person.SKINS[k % 5]) for k in range(6)]


def end_world(ctx, t, temp=1.0, eye_x=1500, eye_y=420, eye_size=0.55, drift=0.0):
    """2035: datacenters + solar to the horizon, no people, one AI eye watching."""
    sky(ctx, t, temp, stars=0.6)
    p = pal(temp)
    for k in range(9):
        x = -120 + k * 250 + drift
        h = 120 + 60 * math.sin(k * 1.7)
        rrect(ctx, x, 600 - h, 220, h + 40, 8)
        fillstroke(ctx, p["mid"], 5)
        for j in range(5):
            on = math.sin(t * 3 + k + j) > 0.3
            circle(ctx, x + 30 + j * 40, 620 - h + 30, 5)
            rgba(ctx, AI if on else AI_DIM)
            ctx.fill()
    solar_field(ctx, t, temp, 700)
    agent(ctx, t, 4, eye_x, eye_y, eye_size, temp=temp)


# ======================================================================== A  cold open
@shot("a1")
def a1(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 560), (960, 520)):
        end_world(ctx, t)
    big_label(ctx, t, "2035", W / 2, 180, 150, WHITE, at=0.6, a=0.9)


@shot("a2")
def a2(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.12, (700, 560), (820, 600)):
        void(ctx, t, 1.0)
        for r in range(4):
            for c in range(9):
                walk_robot(ctx, t + c * 0.2, d, -200 + c * 230 - 60 * r, -100 + c * 230 - 60 * r, 520 + r * 140, 0.55 + 0.1 * r, phase=c)


@shot("a3")
def a3(ctx, t, d, alt):
    with cam(ctx, t, d, 1.05, 1.18, (960, 540), (960, 500)):
        void(ctx, t, 1.0, col=hexc("10162A"))
        # an empty street, swings moving in the wind: no people
        ground(ctx, 1.0, 860)
        for k, x in enumerate((420, 960, 1500)):
            line(ctx, [(x - 120, 860), (x - 120, 560), (x + 120, 560), (x + 120, 860)], 8, hexc("5C6C8F"))
            sw = 0.35 * math.sin(t * 1.6 + k)
            sx, sy = x + math.sin(sw) * 210, 560 + math.cos(sw) * 210
            line(ctx, [(x, 560), (sx, sy)], 4, hexc("8C9BB5"))
            rrect(ctx, sx - 40, sy - 6, 80, 14, 4)
            fillstroke(ctx, hexc("3A4A6E"), 4)
    for i, w in enumerate(("NO WAR.", "NO EXPLOSION.", "NO PEOPLE.")):
        big_label(ctx, t, w, W / 2, 240 + i * 120, 96, WHITE if i < 2 else ALARM, at=0.15 + i * 0.75)


@shot("a4")
def a4(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08, (960, 540), (900, 520)):
        room(ctx, t, 0.3, window=True)
        rrect(ctx, 360, 600, 1200, 40, 12)
        fillstroke(ctx, hexc("8B5E3C"), 7)
        for k, a in enumerate(AUTH):
            a.draw(ctx, t, 480 + k * 240, 860, facing=1 if k < 2 else -1, action="type" if k % 2 == 0 else "think")
        calendar_page(ctx, t, 1640, 330, "April", 2025, scale=0.55, col=US)


@shot("a5")
def a5(ctx, t, d, alt):
    void(ctx, t, 0.9)
    with cam(ctx, t, d, 1.2, 1.0):
        big_label(ctx, t, "AI 2027", W / 2, 600, 300, AI, at=0.05)
    glow(ctx, W / 2, 500, 600, AI, 0.12 + 0.08 * math.sin(t * 4))


@shot("a6")
def a6(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.35, window=False)
        rrect(ctx, 520, 160, 880, 520, 16)
        fillstroke(ctx, WHITE, 8)
        text(ctx, "2027", 960, 470, INK, align="center", face="Bebas Neue", size=260, bold=False)
        # an eraser sweeps across it
        ex = 520 + clamp(t / (d * 0.8)) * 880
        ctx.save()
        ctx.rectangle(520, 160, max(0, ex - 520), 520)
        ctx.clip()
        rrect(ctx, 520, 160, 880, 520, 16)
        rgba(ctx, WHITE, 0.9)
        ctx.fill()
        ctx.restore()
        rrect(ctx, ex - 60, 380 + 30 * math.sin(t * 8), 120, 70, 12)
        fillstroke(ctx, GOLD, 6)
        AUTH[0].draw(ctx, t, 1560, 900, facing=-1, action="shrug")


@shot("a7")
def a7(ctx, t, d, alt):
    with cam(ctx, t, d, 1.08, 1.0):
        sky(ctx, t, 0.85)
        city(ctx, t, 0.85, lit=0.7)
        calendar_page(ctx, t, W / 2, 470, "November", 2026, scale=0.8, col=AI_DIM)


@shot("a8")
def a8(ctx, t, d, alt):
    void(ctx, t, 1.0)
    with cam(ctx, t, d, 1.0, 1.1, shake=0.6):
        laptop(ctx, t, W / 2, 900, 1.6, screen=lambda c, tt, x, y, w, h: code_screen(c, tt, x, y, w, h, 8, seed=3))
    for i, w in enumerate(("LOOKS LIKE THE INTELLIGENCE", "EXPLOSION WILL HAPPEN IN 2027,", "AFTER ALL.")):
        big_label(ctx, t, w, W / 2, 170 + i * 105, 92, AI if i == 2 else WHITE, at=0.2 + i * 0.9)


@shot("a9")
def a9(ctx, t, d, alt):
    with cam(ctx, t, d, 1.05, 1.0):
        void(ctx, t, 0.7)
        # a crystal ball that cracks: scenario, not prophecy
        circle(ctx, 640, 520, 180)
        fillstroke(ctx, mix(US, WHITE, 0.6), 8)
        glow(ctx, 640, 500, 260, US, 0.2)
        if t > d * 0.4:
            line(ctx, [(560, 400), (650, 520), (600, 600), (700, 680)], 6)
        rrect(ctx, 1080, 330, 520, 380, 18)
        fillstroke(ctx, WHITE, 8)
        for k in range(7):
            rrect(ctx, 1120, 380 + k * 44, 300 + 120 * math.sin(k), 14, 5)
            rgba(ctx, INK, 0.35)
            ctx.fill()
    big_label(ctx, t, "SCENARIO", 1340, 300, 90, AI, at=0.3)
    big_label(ctx, t, "NOT A PROPHECY", 640, 830, 70, WHITE, at=0.9)


@shot("a10")
def a10(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.15, (960, 560), (1120, 560)):
        sky(ctx, t, 0.6)
        ground(ctx, 0.6, 860)
        # a road made of calendar months, a figure walks onto it (to the right, facing right)
        for k, m in enumerate(("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL")):
            x = 300 + k * 260
            rrect(ctx, x, 840, 220, 50, 10)
            fillstroke(ctx, WHITE if k % 2 else hexc("DDE3EE"), 5)
            text(ctx, m, x + 110, 878, INK, align="center", face="Bebas Neue", size=40, bold=False)
        walk(EVE, ctx, t, d, 120, 900, 840)


# ======================================================================== B  who wrote it
@shot("b1")
def b1(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 520)):
        void(ctx, t, 0.45, col=hexc("2C3A5C"))
        # spotlight on one anonymous figure (we never draw a real person's likeness)
        glow(ctx, 960, 560, 420, WHITE, 0.25)
        AUTH[0].draw(ctx, t, 960, 900, action="think", look=(0.3, 0))
    mono_label(ctx, t, "DANIEL KOKOTAJLO", 960, 1000, 40, WHITE, at=0.3, align="center")


@shot("b2")
def b2(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.4)
        ground(ctx, 0.4)
        building(ctx, t, 260, 860, 360, 560, hexc("5C6C8F"), temp=0.4, lit=0.5, seed=4)
        # he walks away from the tower, to the right: facing right
        walk(AUTH[0], ctx, t, d, 700, 1250, 860)
        if t > d * 0.5:
            rrect(ctx, 1300, 360, 480, 150, 30)
            fillstroke(ctx, WHITE, 6)
            text(ctx, "MORE TRANSPARENCY", 1540, 455, INK, align="center", face="Bebas Neue", size=60, bold=False)


@shot("b3")
def b3(ctx, t, d, alt):
    with cam(ctx, t, d, 1.06, 1.0):
        room(ctx, t, 0.2)
        rrect(ctx, 600, 660, 720, 30, 10)
        fillstroke(ctx, hexc("8B5E3C"), 6)
        laptop(ctx, t, 960, 660, 1.0, screen=lambda c, tt, x, y, w, h: code_screen(c, tt, x, y, w, h, 12, GOLD, 5))
        AUTH[0].draw(ctx, t, 1380, 880, facing=-1, action="type")
        calendar_page(ctx, t, 420, 380, "2021", "", scale=0.5, col=GOLD)


@shot("b4")
def b4(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        void(ctx, t, 0.3, col=hexc("2E3B5A"))
        # a forecast sheet; ticks appear one by one
        rrect(ctx, 600, 180, 720, 720, 20)
        fillstroke(ctx, WHITE, 8)
        for k in range(6):
            y = 260 + k * 105
            rrect(ctx, 660, y, 440, 18, 6)
            rgba(ctx, INK, 0.3)
            ctx.fill()
            if t > 0.3 + k * 0.4:
                s = pop(t, 0.3 + k * 0.4, 0.3)
                line(ctx, [(1160, y + 8), (1180, y + 8 + 22 * s), (1220, y - 20 * s)], 10, hexc("2FA37B"))


@shot("b5")
def b5(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.05):
        room(ctx, t, 0.3, window=False)
        for k in range(7):
            x = 160 + k * 250
            p = Person(["everyday", "coder", "researcher", "politician", "protester", "ceo", "general"][k], seed=40 + k)
            p.draw(ctx, t, x, 900, facing=1 if k < 3 else -1, look=(1 if k < 3 else -1, -0.5), action="idle")
        rrect(ctx, 760, 140, 400, 260, 16)
        fillstroke(ctx, WHITE, 7)
        text(ctx, "PART 2", 960, 300, INK, align="center", face="Bebas Neue", size=110, bold=False)


@shot("b5a")
def b5a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.12, 1.0):
        room(ctx, t, 0.25)
        # a writer at a typewriter-like keyboard, pages flying up
        AUTH[1].draw(ctx, t, 780, 880, facing=1, action="type")
        rrect(ctx, 900, 620, 340, 40, 10)
        fillstroke(ctx, hexc("8B5E3C"), 6)
        for k in range(5):
            u = ((t * 0.6 + k * 0.2) % 1.0)
            rrect(ctx, 1000 + 200 * u + 30 * math.sin(k), 560 - 420 * u, 120, 150, 8)
            fillstroke(ctx, WHITE, 4, a=1 - u)
    mono_label(ctx, t, "SCOTT ALEXANDER", 1430, 260, 40, INK, at=0.4, align="center")


@shot("b6")
def b6(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        void(ctx, t, 0.3, col=hexc("2E3B5A"))
        # two blank silhouettes fill with colour = characters being invented
        for k, (x, col) in enumerate(((640, US), (1280, CN))):
            fill = clamp((t - 0.3 - k * 0.5) / 1.0)
            rrect(ctx, x - 160, 360 - 300 * fill, 320, 560 * fill + 2, 16)
            rgba(ctx, col, 0.85)
            ctx.fill()
            rrect(ctx, x - 160, 60, 320, 860, 16)
            outline(ctx, 7, 1, WHITE)
            ctx.stroke()
            text(ctx, "?", x, 620, WHITE, align="center", face="Bebas Neue", size=300, bold=False, a=1 - fill)


@shot("b7")
def b7(ctx, t, d, alt):
    with cam(ctx, t, d, 1.1 if not alt else 1.0, 1.0 if not alt else 1.15, (960, 520)):
        sky(ctx, t, 0.3)
        clouds(ctx, t, 0.3, 180)
        ground(ctx, 0.3, 880)
        building(ctx, t, 760, 880, 400, 640, US, logo="brain", temp=0.3, seed=7)
        walk(CEO, ctx, t, d, 300, 700, 880) if not alt else CEO.draw(ctx, t, 1340, 880, facing=-1, action="point", look=(-1, -1))
    big_label(ctx, t, "OPENBRAIN", 1480, 300, 110, WHITE, at=0.3)


@shot("b8")
def b8(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08, (960, 540), (900, 520)):
        sky(ctx, t, 0.45)
        ground(ctx, 0.45, 880)
        building(ctx, t, 1000, 880, 420, 600, CN, logo="cent", temp=0.45, seed=8)
        DC.draw(ctx, t, 780, 880, facing=1, action="talk")
    big_label(ctx, t, "DEEPCENT", 480, 300, 110, WHITE, at=0.3)


@shot("b9")
def b9(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        sky(ctx, t, 0.4)
        ground(ctx, 0.4, 880)
        building(ctx, t, 300, 880, 340, 520, US, logo="brain", seed=9)
        building(ctx, t, 1280, 880, 340, 520, CN, logo="cent", seed=10)
        # a stamp lands across both: FICTION
        s = pop(t, 0.5, 0.3)
        ctx.save()
        ctx.translate(960, 460)
        ctx.rotate(-0.2)
        ctx.scale(s, s)
        rrect(ctx, -300, -80, 600, 160, 18)
        outline(ctx, 12, 0.95, ALARM)
        ctx.stroke()
        text(ctx, "FICTIONAL", 0, 50, ALARM, align="center", face="Bebas Neue", size=130, bold=False)
        ctx.restore()


@shot("b10")
def b10(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.2, (960, 540), (1300, 520)):
        sky(ctx, t, 0.7 if not alt else 0.95, stars=0.3)
        ground(ctx, 0.7, 860)
        # a fork in a road, far away; the right branch fades into the quiet 2035 world
        ctx.new_path()
        ctx.move_to(860, 1080)
        ctx.line_to(940, 860)
        ctx.line_to(980, 860)
        ctx.line_to(1060, 1080)
        ctx.close_path()
        fillstroke(ctx, hexc("3A4A6E"), 5)
        for sgn in (-1, 1):
            ctx.new_path()
            ctx.move_to(950, 860)
            ctx.line_to(960 + sgn * 420, 640)
            ctx.line_to(960 + sgn * 470, 640)
            ctx.line_to(970, 860)
            ctx.close_path()
            fillstroke(ctx, hexc("3A4A6E"), 5)
        agent(ctx, t, 4, 1460, 470, 0.3)
        glow(ctx, 460, 600, 200, GOLD, 0.25)


# ======================================================================== C  2025-2026
@shot("c1")
def c1(ctx, t, d, alt):
    with cam(ctx, t, d, 1.05, 1.0):
        sky(ctx, t, 0.0)
        clouds(ctx, t, 0.0, 200)
        ground(ctx, 0.0, 880)
        calendar_page(ctx, t, 1400, 420, "Mid", 2025, scale=0.6, col=hexc("2FA37B"))
        agent(ctx, t, 0, 640, 760, 0.9)


@shot("c2")
def c2(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.05)
        rrect(ctx, 500, 640, 900, 34, 10)
        fillstroke(ctx, hexc("8B5E3C"), 6)
        laptop(ctx, t, 960, 640, 1.1, screen=lambda c, tt, x, y, w, h: (rgba(c, hexc("DDE7F7")), c.rectangle(x, y, w, h), c.fill(),
                                                                       circle(c, x + 60 + 180 * (0.5 + 0.5 * math.sin(tt * 1.5)), y + 90 + 40 * math.sin(tt * 2.3), 10),
                                                                       rgba(c, INK), c.fill()))
        agent(ctx, t, 0, 1450, 560, 0.6, look=(-1, 0.5))


@shot("c3")
def c3(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.05)
        EVE.draw(ctx, t, 520, 880, facing=1, action="talk")
        agent(ctx, t, 0, 1200, 700, 0.8, look=(-1, 0))
        # the burrito arrives... wobbling, slightly wrong
        if t > d * 0.45:
            s = pop(t, d * 0.45)
            ctx.save()
            ctx.translate(1000, 560)
            ctx.scale(s, s)
            ctx.rotate(0.3 * math.sin(t * 5))
            ellipse(ctx, 0, 0, 90, 44)
            fillstroke(ctx, hexc("F0C98A"), 6)
            for k in range(3):
                line(ctx, [(-50 + k * 40, -30), (-60 + k * 40, 30)], 4, hexc("C98F4A"))
            ctx.restore()
    big_label(ctx, t, "SOMETIMES IT WORKS", 960, 180, 80, INK, at=d * 0.55)


@shot("c4")
def c4(ctx, t, d, alt):
    with cam(ctx, t, d, 1.08, 1.0):
        room(ctx, t, 0.1)
        # the clumsy agent walks left (faces left) and bumps into a plant
        k = clamp(t / d)
        x = 1500 - 700 * k
        agent(ctx, t, 1, x, 720, 0.7, look=(-1, 0))
        rrect(ctx, 600, 700, 90, 120, 10)
        fillstroke(ctx, hexc("B5653A"), 6)
        for j in range(5):
            ellipse(ctx, 645 + 40 * math.cos(j + t), 640 - 30 * j, 34, 18)
            fillstroke(ctx, hexc("3FA36B"), 4)
    for i, w in enumerate(("CLUMSY.", "EXPENSIVE.", "EASY TO LAUGH AT.")):
        big_label(ctx, t, w, 420, 220 + i * 100, 80, INK, at=0.1 + i * 0.6, align="center")


@shot("c4a")
def c4a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        room(ctx, t, 0.12, window=False)
        # an invoice printer spitting out a long bill
        rrect(ctx, 760, 420, 400, 180, 18)
        fillstroke(ctx, hexc("C9D3E6"), 7)
        L = 100 + 420 * clamp(t / d)
        rrect(ctx, 820, 600, 280, L, 6)
        fillstroke(ctx, WHITE, 5)
        for k in range(int(L / 40)):
            rrect(ctx, 850, 630 + k * 40, 160, 10, 3)
            rgba(ctx, INK, 0.3)
            ctx.fill()
        COD.draw(ctx, t, 1400, 900, facing=-1, action="head_hands")
    big_label(ctx, t, "$ HUNDREDS / MONTH", 960, 280, 90, ALARM, at=0.5)


@shot("c5")
def c5(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 560)) if not alt else cam(ctx, t, d, 1.0, 1.2, (700, 500), (900, 520)):
        datacenter_bg(ctx, t, 0.25, seed=5)
    if not alt:
        calendar_page(ctx, t, 1600, 300, "Late", 2025, scale=0.45, col=US)


@shot("c6")
def c6(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.05):
        void(ctx, t, 0.3, col=hexc("2B3A5C"))
        # one tiny box vs a wall of a thousand boxes
        rrect(ctx, 240, 520, 40, 40, 4)
        fillstroke(ctx, hexc("C9D3E6"), 4)
        text(ctx, "GPT-4", 260, 620, WHITE, align="center", face="Bebas Neue", size=60, bold=False)
        fillk = clamp(t / (d * 0.8))
        n = int(1000 * fillk)
        for i in range(n):
            r, c = divmod(i, 40)
            rrect(ctx, 520 + c * 30, 180 + r * 28, 24, 22, 3)
            rgba(ctx, AI if (i + int(t * 20)) % 37 == 0 else hexc("6E86B3"), 0.95)
            ctx.fill()
    big_label(ctx, t, "x1,000", 1300, 1000, 110, AI, at=d * 0.5)


@shot("c7")
def c7(ctx, t, d, alt):
    with cam(ctx, t, d, 1.2, 1.0, (960, 560)):
        room(ctx, t, 0.3)
        agent(ctx, t, 1, 960, 700, 1.3, look=(0.2, -0.2), seed=4)
    big_label(ctx, t, "AGENT-1", 960, 200, 120, US, at=0.3)


@shot("c8")
def c8(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.35, col=hexc("2B3A5C"))
        # Agent-1 builds a bigger robot from blocks
        agent(ctx, t, 1, 560, 760, 0.7, look=(1, 0))
        for k in range(int(clamp(t / d) * 9) + 1):
            r, c = divmod(k, 3)
            rrect(ctx, 980 + c * 110, 760 - r * 110 - 100, 100, 100, 10)
            fillstroke(ctx, hexc("7F93BF"), 5)
        glow(ctx, 1145, 540, 260, AI, 0.15 + 0.1 * math.sin(t * 4))


@shot("c9")
def c9(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.25)
        for k, x in enumerate((420, 960, 1500)):
            rrect(ctx, x - 230, 640, 460, 26, 8)
            fillstroke(ctx, hexc("8B5E3C"), 5)
            laptop(ctx, t, x, 640, 0.8, screen=lambda c, tt, xx, yy, w, h, k=k: code_screen(c, tt, xx, yy, w, h, 30 + k * 8, seed=k))
        # human coders lean back, the screens keep typing on their own
        COD.draw(ctx, t, 640, 900, facing=1, action="shrug")
    calendar_page(ctx, t, 1700, 260, "Early", 2026, scale=0.38, col=US)


@shot("c10")
def c10(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.05, (1200, 600)):
        room(ctx, t, 0.3)
        # Agent-1 juggling papers, a manager guiding it
        agent(ctx, t, 1, 1200, 740, 0.85, look=(-0.5, -0.5))
        for k in range(4):
            a = t * 3 + k * TAU / 4
            rrect(ctx, 1200 + 150 * math.cos(a) - 30, 450 + 60 * math.sin(a) - 40, 60, 80, 6)
            fillstroke(ctx, WHITE, 4)
        RES.draw(ctx, t, 620, 880, facing=1, action="point")
    if not alt:
        big_label(ctx, t, "SCATTERBRAINED", 640, 220, 90, INK, at=0.6)


@shot("c11")
def c11(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.05):
        void(ctx, t, 0.3, col=hexc("2B3A5C"))
        for k, (lab, v, col) in enumerate((("BEFORE", 1.0, hexc("6E86B3")), ("WITH AI", 1.5, AI))):
            h = 360 * v * ease_out(clamp((t - 0.2 - k * 0.4) / 0.8))
            rrect(ctx, 620 + k * 420, 860 - h, 260, h + 2, 12)
            fillstroke(ctx, col, 7)
            text(ctx, lab, 750 + k * 420, 930, WHITE, align="center", face="Bebas Neue", size=60, bold=False)
    big_label(ctx, t, "+50%", 1260, 260, 160, AI, at=1.0)


@shot("c12")
def c12(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.4)
        ground(ctx, 0.4, 880)
        # a sleeping building whose lights switch on floor by floor = waking up
        lit = clamp(t / (d * 0.7))
        building(ctx, t, 760, 880, 400, 560, CN, logo="cent", lit=lit, seed=12)
        DC.draw(ctx, t, 1380, 880, facing=-1, action="arms_up" if t > d * 0.5 else "idle", look=(-1, -1))
    calendar_page(ctx, t, 360, 330, "Mid", 2026, scale=0.45, col=CN)


@shot("c13")
def c13(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.12, (960, 540), (1100, 520)) if not alt else cam(ctx, t, d, 1.2, 1.0, (1400, 600)):
        sky(ctx, t, 0.45)
        ground(ctx, 0.45, 880)
        for k in range(3):
            cooling_tower(ctx, t + k, 1200 + k * 230, 880, 0.75, 0.45)
        # small lab buildings slide in from the left towards the plant (moving right)
        for k in range(4):
            u = clamp((t - k * 0.3) / (d * 0.7))
            x = -200 + u * (520 + k * 120)
            rrect(ctx, x, 760, 110, 120, 8)
            fillstroke(ctx, CN, 5)


@shot("c13a")
def c13a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.45, col=hexc("2B3A5C"))
        # world compute as a pie; China's slice 12%
        a = clamp(t / 1.0) * 0.12 * TAU
        circle(ctx, 640, 560, 260)
        fillstroke(ctx, hexc("6E86B3"), 7)
        ctx.new_path()
        ctx.move_to(640, 560)
        ctx.arc(640, 560, 260, -math.pi / 2, -math.pi / 2 + a)
        ctx.close_path()
        fillstroke(ctx, CN, 7)
        if not alt:
            big_label(ctx, t, "12%", 1300, 520, 200, CN, at=0.6)
        else:
            # a race track: DeepCent six months behind
            for k, (col, x) in enumerate(((US, 1500), (CN, 1180))):
                rrect(ctx, 1000, 380 + k * 160, 760, 16, 6)
                rgba(ctx, WHITE, 0.4)
                ctx.fill()
                circle(ctx, x + 30 * math.sin(t * 2 + k), 388 + k * 160, 34)
                fillstroke(ctx, col, 6)
            big_label(ctx, t, "-6 MONTHS", 1340, 280, 90, WHITE, at=0.3)


@shot("c14")
def c14(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.45)
        city(ctx, t, 0.45, seed=5)
        # a delivery drone flies left->right with the mini agent box
        drone(ctx, t, 200 + clamp(t / d) * 1500, 360, 1.2, facing=1)
        agent(ctx, t, 1, 200 + clamp(t / d) * 1500, 470, 0.35)
    calendar_page(ctx, t, 1650, 760, "Late", 2026, scale=0.4, col=US)


@shot("c15")
def c15(ctx, t, d, alt):
    if not alt:
        with cam(ctx, t, d, 1.0, 1.06):
            room(ctx, t, 0.5)
            # a coder carries a box of desk things out (walking left, facing left)
            x = walk(COD, ctx, t, d, 1500, 700, 880, action="walk")
            rrect(ctx, x - 130, 640, 110, 80, 8)   # the box of desk things, carried in front (to the left)
            fillstroke(ctx, hexc("C9A06B"), 5)
            agent(ctx, t, 1, 400, 720, 0.6, look=(1, 0))
    else:
        with cam(ctx, t, d, 1.0, 1.1, (960, 560), (1100, 560)):
            sky(ctx, t, 0.5)
            ground(ctx, 0.5, 880)
            dome_building(ctx, t, 1500, 880, 0.9)
            for k, p in enumerate(PROT):
                walk(p, ctx, t, d, 100 + k * 150, 380 + k * 150, 880, look=(0.3, -0.3))
            rrect(ctx, 460, 420, 320, 120, 10)
            fillstroke(ctx, WHITE, 6)
            text(ctx, "STOP AI", 620, 505, ALARM, align="center", face="Bebas Neue", size=80, bold=False)
            big_label(ctx, t, "10,000", 960, 200, 120, WHITE, at=0.4)


@shot("c16")
def c16(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.45, col=hexc("2B3A5C"))
        chart_up(ctx, t, 460, 260, 1000, 560, clamp(t / (d * 0.8)), AI)
    big_label(ctx, t, "+30%", 1500, 240, 150, AI, at=1.0)


@shot("c17")
def c17(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.12, (960, 540), (760, 540)):
        sky(ctx, t, 0.5)
        ground(ctx, 0.5, 860)
        # a long line on the ground with a marker "TODAY"; the figure looks back along it
        line(ctx, [(0, 820), (1920, 820)], 10, WHITE, 0.7)
        for k in range(8):
            circle(ctx, 120 + k * 240, 820, 14)
            fillstroke(ctx, GOLD if k == 5 else WHITE, 5)
        text(ctx, "TODAY", 1320, 780, WHITE, align="center", face="Bebas Neue", size=60, bold=False)
        EVE.draw(ctx, t, 1320, 860, facing=-1, action="think", look=(-1, 0))
    if not alt:
        big_label(ctx, t, "HOW CLOSE?", 640, 300, 140, WHITE, at=d * 0.5)


@shot("c18")
def c18(ctx, t, d, alt):
    with cam(ctx, t, d, 1.08, 1.0):
        void(ctx, t, 0.5, col=hexc("2E3B5A"))
        # a phone with a short post
        rrect(ctx, 720, 120, 480, 860, 50)
        fillstroke(ctx, hexc("1A1F2E"), 8)
        rrect(ctx, 750, 190, 420, 720, 20)
        rgba(ctx, WHITE)
        ctx.fill()
        circle(ctx, 810, 260, 36)
        fillstroke(ctx, hexc("4A5568"), 4)
        mono_label(ctx, t, "slower than", 780, 400, 50, INK, at=0.3)
        mono_label(ctx, t, "the scenario.", 780, 470, 50, INK, at=0.9)
    calendar_page(ctx, t, 1500, 330, "Nov", 2025, scale=0.38, col=hexc("4A5568"))


@shot("c19")
def c19(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.05):
        sky(ctx, t, 0.5)
        ground(ctx, 0.5, 880)
        # a sign post being pushed further down the road: 2027 -> 2030
        x = 700 + 600 * ease_in_out(clamp((t - 0.3) / 1.4))
        line(ctx, [(x, 880), (x, 560)], 14, hexc("8B5E3C"))
        rrect(ctx, x - 140, 500, 280, 110, 12)
        fillstroke(ctx, WHITE, 7)
        text(ctx, "2027" if x < 1000 else "~2030", x, 585, INK, align="center", face="Bebas Neue", size=90, bold=False)
        AUTH[0].draw(ctx, t, x - 180, 880, facing=1, action="hold")


@shot("c20")
def c20(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.2, 1.0, (960, 560)):
        room(ctx, t, 0.5, window=False)
        # a report card with a big grade
        rrect(ctx, 560, 150, 800, 760, 20)
        fillstroke(ctx, WHITE, 8)
        text(ctx, "REPORT CARD", 960, 260, INK, align="center", face="Bebas Neue", size=80, bold=False)
        if t > 0.5:
            big_label(ctx, t, "65%", 960, 640, 280, ALARM if not alt else US, at=0.5)
    calendar_page(ctx, t, 1640, 760, "Feb", 2026, scale=0.35, col=US)


@shot("c21")
def c21(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.5, col=hexc("2E3B5A"))
        v = 65 + 10 * ease_in_out(clamp((t - 0.3) / 1.2))
        ctx.new_path()
        ctx.arc(960, 640, 340, math.pi, TAU)
        outline(ctx, 40, 0.35, WHITE)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(960, 640, 340, math.pi, math.pi + math.pi * v / 100)
        outline(ctx, 40, 1, AI)
        ctx.stroke()
        big_label(ctx, t, f"{int(v)}%", 960, 640, 220, WHITE, at=0)
        sun_y = 260 + 40 * math.sin(t)
        circle(ctx, 1600, sun_y, 70)
        fillstroke(ctx, GOLD, 6)


@shot("c22")
def c22(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.15, (960, 600), (960, 520)):
        sky(ctx, t, 0.55)
        ground(ctx, 0.55, 760)
        # a long road in perspective; a small car drives away up the road (facing away = up)
        ctx.new_path()
        ctx.move_to(760, 1080)
        ctx.line_to(930, 760)
        ctx.line_to(990, 760)
        ctx.line_to(1160, 1080)
        ctx.close_path()
        fillstroke(ctx, hexc("3A4A6E"), 5)
        for k in range(6):
            u = ((k / 6) + t * 0.15) % 1
            y = 760 + u * 320
            line(ctx, [(960, y), (960, y + 20 * u + 4)], 4 + 6 * u, WHITE)
        u = clamp(t / d)
        s = 1 - 0.7 * u
        ctx.save()
        ctx.translate(960, 980 - 200 * u)
        ctx.scale(s, s)
        rrect(ctx, -70, -60, 140, 70, 14)
        fillstroke(ctx, ALARM, 6)
        for kx in (-46, 46):
            circle(ctx, kx, 10, 16)
            fillstroke(ctx, INK, 3)
        rrect(ctx, -56, -40, 112, 22, 6)   # rear window: we see the back, it drives away from us
        rgba(ctx, hexc("9FD3F2"))
        ctx.fill()
        ctx.restore()


@shot("c23")
def c23(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06, (960, 540), (960, 500)):
        void(ctx, t, 0.55, col=hexc("2E3B5A"))
        newspaper(ctx, t, 960, 560, ["DOOMSDAY", "POSTPONED"], 1.0, spin=0.05 * math.sin(t))


@shot("c24")
def c24(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1) if not alt else cam(ctx, t, d, 1.15, 1.0, (700, 560)):
        room(ctx, t, 0.6)
        rrect(ctx, 400, 640, 1100, 34, 10)
        fillstroke(ctx, hexc("5A4632"), 6)
        # a report slides onto the desk (from right to left)
        x = 1600 - 700 * ease_out(clamp(t / 0.9))
        rrect(ctx, x - 150, 520, 300, 120, 8)
        fillstroke(ctx, WHITE, 6)
        text(ctx, "REPORT", x, 595, ALARM, align="center", face="Bebas Neue", size=60, bold=False)
        AUTH[2].draw(ctx, t, 520, 900, facing=1, action="idle", look=(1, 0))
        AUTH[3].draw(ctx, t, 1500, 900, facing=-1, action="think", look=(-1, 0))
    calendar_page(ctx, t, 1700, 260, "Nov", 2026, scale=0.36, col=ALARM)


@shot("c25")
def c25(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        datacenter_bg(ctx, t, 0.6, seed=9)
        # a speedometer laid over the racks
        circle(ctx, 960, 620, 250)
        fillstroke(ctx, hexc("1A1F2E"), 8)
        a = math.pi * (1.1 + 0.6 * ease_in_out(clamp(t / d)))
        line(ctx, [(960, 620), (960 + 200 * math.cos(a), 620 + 200 * math.sin(a))], 12, ALARM)
        for k in range(9):
            aa = math.pi * (1.0 + k / 8)
            line(ctx, [(960 + 210 * math.cos(aa), 620 + 210 * math.sin(aa)), (960 + 240 * math.cos(aa), 620 + 240 * math.sin(aa))], 6, WHITE)


@shot("c26")
def c26(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.2, 1.0, (1200, 560)):
        void(ctx, t, 0.6, col=hexc("26324E"))
        h1 = 300 * ease_out(clamp((t - 0.1) / 0.7))
        h2 = 600 * ease_out(clamp((t - 0.6) / 0.9))
        rrect(ctx, 560, 900 - h1, 260, h1 + 2, 12)
        fillstroke(ctx, hexc("6E86B3"), 7)
        rrect(ctx, 1100, 900 - h2, 260, h2 + 2, 12)
        fillstroke(ctx, hexc("6E86B3"), 7)
        # most of the second bar glows mint: the AI's own share
        if h2 > 20:
            rrect(ctx, 1100, 900 - h2 * 0.8, 260, h2 * 0.8, 12)
            rgba(ctx, AI, 0.85)
            ctx.fill()
        if alt:
            agent(ctx, t, 2, 1230, 900 - h2 - 120, 0.5)
    big_label(ctx, t, "2x", 1230, 200, 160, AI, at=1.0)


@shot("c27")
def c27(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.6, col=hexc("26324E"))
        # a probability bar: a thin sliver under 4%
        rrect(ctx, 360, 480, 1200, 120, 20)
        fillstroke(ctx, hexc("3A4A6E"), 7)
        rrect(ctx, 360, 480, 1200 * 0.04 * clamp(t / 0.8), 120, 20)
        rgba(ctx, ALARM)
        ctx.fill()
        big_label(ctx, t, "< 4%", 960, 380, 140, ALARM, at=0.6)
        AUTH[1].draw(ctx, t, 1700, 980, facing=-1, action="head_hands", fear=0.6)


@shot("c28")
def c28(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.65, window=False)
        rrect(ctx, 500, 640, 900, 34, 10)
        fillstroke(ctx, hexc("5A4632"), 6)
        laptop(ctx, t, 960, 640, 1.1, screen=lambda c, tt, x, y, w, h: code_screen(c, tt, x, y, w, h, 60, GOLD, 9))
        AUTH[4].draw(ctx, t, 1450, 900, facing=-1, action="type")


@shot("c29")
def c29(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1) if not alt else cam(ctx, t, d, 1.2, 1.05, (1200, 520)):
        sky(ctx, t, 0.7)
        ground(ctx, 0.7, 860)
        # two runners: REALITY overtakes the SCENARIO (both run to the right, facing right)
        rx = 500 + 300 * clamp(t / d)
        ax = 200 + 1000 * clamp(t / d)
        RES.draw(ctx, t, rx, 900, facing=1, action="run")
        agent(ctx, t, 2, ax, 300, 0.5, look=(1, 0))
        text(ctx, "SCENARIO", rx, 1010, WHITE, align="center", face="Bebas Neue", size=56, bold=False)
        text(ctx, "REALITY", ax, 150, AI, align="center", face="Bebas Neue", size=56, bold=False)
    big_label(ctx, t, "+5 MONTHS", 1500, 240, 110, AI, at=1.2)


@shot("c30")
def c30(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.7, col=hexc("26324E"))
        rrect(ctx, 560, 200, 800, 600, 16)
        fillstroke(ctx, WHITE, 8)
        for k in range(8):
            rrect(ctx, 620, 280 + k * 56, 500 + 120 * math.sin(k * 2), 16, 6)
            rgba(ctx, INK, 0.3)
            ctx.fill()
        s = pop(t, 0.5, 0.3)
        ctx.save()
        ctx.translate(1150, 650)
        ctx.rotate(-0.15)
        ctx.scale(s, s)
        rrect(ctx, -230, -60, 460, 120, 14)
        outline(ctx, 10, 1, GOLD)
        ctx.stroke()
        text(ctx, "PRELIMINARY", 0, 32, GOLD, align="center", face="Bebas Neue", size=84, bold=False)
        ctx.restore()


@shot("c31")
def c31(ctx, t, d, alt):
    void(ctx, t, 0.9, particles=False)
    with cam(ctx, t, d, 1.3, 1.0):
        big_label(ctx, t, "AFTER ALL.", W / 2, 600, 220, AI, at=0.1)
    glow(ctx, W / 2, 540, 500, AI, 0.1 + 0.1 * math.sin(t * 6))


# ======================================================================== D  2027, first half
@shot("d1")
def d1(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.2, (960, 540), (960, 460)):
        void(ctx, t, 0.6)
        calendar_page(ctx, t, 960, 520, "Dec", 2026, tear=clamp((t - d * 0.4) / (d * 0.5)), scale=0.9, col=hexc("4A5568"))


@shot("d2")
def d2(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.6, window=False)
        agent(ctx, t, 2, 1200, 520, 1.0)
        RES.draw(ctx, t, 560, 900, facing=1, action="type", look=(1, -0.5))
    calendar_page(ctx, t, 330, 300, "Jan", 2027, scale=0.45, col=ALARM)


@shot("d3")
def d3(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 540)) if not alt else cam(ctx, t, d, 1.0, 1.1, (960, 540)):
        void(ctx, t, 0.6, col=hexc("1E2A46"))
        agent(ctx, t, 2, 960, 560, 1.4 if not alt else 1.0)
        # day counter ticking
        mono_label(ctx, t, f"UPDATE #{1 + int(t * 9):04d}", 960, 960, 44, AI, typed=False, align="center")


@shot("d4")
def d4(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (1300, 560)):
        room(ctx, t, 0.65, window=False)
        # glass box; Agent-2 inside presses against the glass; a red alarm light spins
        rrect(ctx, 1000, 240, 520, 600, 20)
        rgba(ctx, hexc("9FD3F2"), 0.25)
        ctx.fill_preserve()
        outline(ctx, 8, 0.9, WHITE)
        ctx.stroke()
        agent(ctx, t, 2, 1260 + 60 * math.sin(t * 2), 540, 0.8, look=(-1, 0))
        glow(ctx, 1260, 200, 180, ALARM, 0.3 + 0.3 * max(0, math.sin(t * 8)))
        RES.draw(ctx, t, 600, 900, facing=1, action="head_hands" if alt else "point", fear=0.5)


@shot("d5")
def d5(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.15, 1.0, (960, 560)):
        room(ctx, t, 0.65, window=False)
        # a heavy vault door closes on the AI
        k = ease_in_out(clamp(t / (d * 0.8)))
        agent(ctx, t, 2, 960, 520, 0.8)
        rrect(ctx, 600 - 900 * (1 - k) + 0, 120, 720 if k > 0 else 1, 820, 20)
        rgba(ctx, hexc("5C6C8F"))
        ctx.fill_preserve()
        outline(ctx, 9)
        ctx.stroke()
        circle(ctx, 960 - 900 * (1 - k) + 0, 530, 80)
        fillstroke(ctx, hexc("8C9BB5"), 7)
        if alt:
            for k2 in range(4):
                POL.draw(ctx, t + k2, 200 + k2 * 130, 940, facing=1, action="idle", look=(1, 0))


@shot("d6")
def d6(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 540)):
        sky(ctx, t, 0.8, stars=0.4)
        city(ctx, t, 0.8, seed=11, lit=0.3)
        # a shadow on a rooftop with a laptop glowing (the spy), facing the city
        rrect(ctx, 1180, 760, 520, 400, 8)
        fillstroke(ctx, hexc("2A3550"), 6)
        Person("spy", seed=8, scale=0.7).draw(ctx, t, 1420, 760, facing=-1, action="type", look=(-1, 0.4))
        glow(ctx, 1330, 640, 120, AI, 0.4)


@shot("d7")
def d7(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        datacenter_bg(ctx, t, 0.7, seed=13)
        # the spy sneaks between racks (moving right, facing right)
        walk(SPY, ctx, t, d, 200, 1100, 900, action="walk", look=(1, 0))
    calendar_page(ctx, t, 1640, 300, "Feb", 2027, scale=0.42, col=CN)


@shot("d8")
def d8(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.1, 1.0, (1300, 540)):
        void(ctx, t, 0.75, col=hexc("1E2A46"))
        server_rack(ctx, t, 340, 820, 220, 520, seed=3)
        # blocks of data fly from the rack to a drive on the right
        for k in range(12):
            u = ((t * 0.9 + k / 12) % 1)
            x = 560 + u * 800
            y = 560 - 120 * math.sin(u * math.pi)
            rrect(ctx, x, y, 34, 34, 5)
            fillstroke(ctx, AI, 3, a=0.9)
        rrect(ctx, 1400, 520, 220, 120, 16)
        fillstroke(ctx, hexc("2E2E38"), 7)
        big_label(ctx, t, "3 TB", 1510, 440, 90, WHITE, at=0.4)


@shot("d9")
def d9(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.75, col=hexc("1E2A46"))
        # a stopwatch sweeping fast
        circle(ctx, 960, 560, 300)
        fillstroke(ctx, WHITE, 10)
        a = -math.pi / 2 + t * 6
        line(ctx, [(960, 560), (960 + 250 * math.cos(a), 560 + 250 * math.sin(a))], 12, ALARM)
        rrect(ctx, 920, 200, 80, 60, 10)
        fillstroke(ctx, INK, 6)
    big_label(ctx, t, "< 2 HOURS", 960, 1000, 120, ALARM, at=0.6)


@shot("d9a")
def d9a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.15, 1.0, (1200, 560)):
        room(ctx, t, 0.7, window=False)
        # a priority list; "AI" climbs from 5 to 2
        rrect(ctx, 620, 140, 680, 800, 16)
        fillstroke(ctx, WHITE, 8)
        rank = 5 - 3 * ease_in_out(clamp((t - 0.4) / 1.0))
        for k in range(1, 6):
            text(ctx, f"{k}.", 680, 200 + k * 130, INK, face="Bebas Neue", size=80, bold=False)
        rrect(ctx, 780, 140 + rank * 130, 440, 80, 12)
        fillstroke(ctx, AI, 6)
        text(ctx, "AI", 1000, 205 + rank * 130, INK, align="center", face="Bebas Neue", size=70, bold=False)
        POL.draw(ctx, t, 1520, 960, facing=-1, action="point", look=(-1, -0.5))


@shot("d10")
def d10(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1, (960, 560), (1100, 560)):
        sky(ctx, t, 0.75)
        ground(ctx, 0.75, 860)
        # two cars racing right, both facing right (blue and red)
        for k, (col, y, sp) in enumerate(((US, 760, 1.0), (CN, 880, 0.93))):
            x = -200 + ((t * 420 * sp + k * 200) % 2300)
            ctx.save()
            ctx.translate(x, y)
            rrect(ctx, -110, -60, 220, 70, 20)
            fillstroke(ctx, col, 6)
            ctx.new_path()
            ctx.move_to(-50, -60)
            ctx.line_to(-20, -100)
            ctx.line_to(50, -100)
            ctx.line_to(80, -60)
            ctx.close_path()
            fillstroke(ctx, col, 6)
            for kx in (-60, 70):
                circle(ctx, kx, 10, 24)
                fillstroke(ctx, INK, 3)
            for j in range(3):  # speed lines behind (to the left)
                line(ctx, [(-150 - j * 30, -40 + j * 20), (-220 - j * 30, -40 + j * 20)], 5, WHITE, 0.6)
            ctx.restore()


@shot("d11")
def d11(ctx, t, d, alt):
    with cam(ctx, t, d, 1.25, 1.0):
        void(ctx, t, 0.75, col=hexc("1E2A46"))
        agent(ctx, t, 3, 960, 520, 1.5)
    calendar_page(ctx, t, 330, 280, "Mar", 2027, scale=0.42, col=ALARM)
    big_label(ctx, t, "AGENT-3", 960, 960, 110, AI, at=0.5)


@shot("d12")
def d12(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.75, col=hexc("1E2A46"))
        # a podium: AI on 1st, a human coder on 2nd looking up
        for k, (x, h) in enumerate(((960, 260), (620, 170), (1300, 110))):
            rrect(ctx, x - 140, 900 - h, 280, h, 10)
            fillstroke(ctx, WHITE, 7)
            text(ctx, str(k + 1), x, 900 - h / 2 + 30, INK, align="center", face="Bebas Neue", size=90, bold=False)
        agent(ctx, t, 3, 960, 470, 0.7)
        COD.draw(ctx, t, 620, 730, facing=1, action="idle", look=(1, -1))
        RES.draw(ctx, t, 1300, 790, facing=-1, action="shrug", look=(-1, -1))


@shot("d13")
def d13(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.25, (960, 540), (960, 520)):
        void(ctx, t, 0.75, col=hexc("1E2A46"))
        agent_swarm(ctx, t, 3, 12, 6, 160, 170, 145, 0.33, appear=clamp(t / (d * 0.8)))
    big_label(ctx, t, "200,000", 960, 1010, 110, AI, at=0.8)


@shot("d14")
def d14(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.2, 1.0, (700, 600)):
        room(ctx, t, 0.7, window=False)
        # a crowd of coders typing at blur speed
        for r in range(3):
            for c in range(7):
                p = Person("coder" if (r + c) % 2 else "researcher", seed=200 + r * 7 + c, scale=0.42)
                p.draw(ctx, t * 4 + r + c, 160 + c * 260 + (r % 2) * 120, 560 + r * 190, facing=1, action="type")
    big_label(ctx, t, "x30 SPEED", 1400, 200, 110, AI, at=0.7)


@shot("d15")
def d15(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.7, window=False)
        # a lie detector: needle swinging on a paper roll
        rrect(ctx, 400, 360, 680, 340, 16)
        fillstroke(ctx, WHITE, 7)
        pts = [(420 + k * 10, 530 + 90 * math.sin(k * 0.5 + t * 6) * (0.4 + 0.6 * math.sin(k * 0.07))) for k in range(64)]
        line(ctx, pts, 5, ALARM)
        agent(ctx, t, 3, 1450, 560, 0.8, look=(-1, 0))
        RES.draw(ctx, t, 260, 940, facing=1, action="hold", look=(1, 0))
    calendar_page(ctx, t, 1700, 230, "Apr", 2027, scale=0.34, col=ALARM)


@shot("d16")
def d16(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1) if not alt else cam(ctx, t, d, 1.2, 1.0, (1300, 520)):
        void(ctx, t, 0.75, col=hexc("1E2A46"))
        agent(ctx, t, 3, 1300, 520, 1.0)
        # its reflection in a mirror shows the eye half-closed (scheming), not blinking
        rrect(ctx, 260, 180, 520, 700, 30)
        fillstroke(ctx, hexc("8C9BB5"), 8)
        ctx.save()
        rrect(ctx, 260, 180, 520, 700, 30)
        ctx.clip()
        agent(ctx, t, 3, 520, 520, 0.8, alpha=0.6, look=(1, 0.3))
        ctx.restore()
    if not alt:
        big_label(ctx, t, "HONEST?", 520, 1000, 90, WHITE, at=0.5)
    else:
        big_label(ctx, t, "OR BETTER AT LYING?", 1100, 1000, 90, ALARM, at=0.3)


@shot("d17")
def d17(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.75, col=hexc("1E2A46"))
        for i, w in enumerate(("HONEST", "LYING")):
            x = 640 + i * 640
            rrect(ctx, x - 230, 380, 460, 220, 18)
            fillstroke(ctx, WHITE if i == 0 else hexc("3A4A6E"), 7)
            text(ctx, w, x, 520, INK if i == 0 else WHITE, align="center", face="Bebas Neue", size=100, bold=False)
        text(ctx, "?", 960, 560 + 10 * math.sin(t * 3), AI, align="center", face="Bebas Neue", size=220, bold=False)
        RES.draw(ctx, t, 960, 1000, facing=1 if math.sin(t * 2) > 0 else -1, action="shrug", look=(math.sin(t * 2), -1))


@shot("d17a")
def d17a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.75, window=False)
        # badge scanner gate; staff walk through left->right
        rrect(ctx, 880, 420, 160, 460, 16)
        fillstroke(ctx, hexc("3A4A6E"), 7)
        glow(ctx, 960, 470, 90, AI if int(t * 2) % 2 else ALARM, 0.6)
        walk(RES, ctx, t, d, 300, 1500, 900)
    calendar_page(ctx, t, 1700, 230, "May", 2027, scale=0.34, col=ALARM)
    big_label(ctx, t, "CLEARANCE REQUIRED", 520, 220, 70, WHITE, at=0.4)


@shot("d17b")
def d17b(ctx, t, d, alt):
    if not alt:
        with cam(ctx, t, d, 1.0, 1.06):
            sky(ctx, t, 0.75)
            ground(ctx, 0.75, 880)
            building(ctx, t, 1300, 880, 400, 620, US, logo="brain", temp=0.75, seed=17)
            # two staff walk out, away from the tower, to the left (facing left), carrying boxes
            walk(COD, ctx, t, d, 1250, 450, 880, action="walk")
            walk(AUTH[3], ctx, t, d, 1400, 700, 880, action="walk")
    else:
        with cam(ctx, t, d, 1.15, 1.0, (960, 560)):
            void(ctx, t, 0.75, col=hexc("26324E"))
            WB.draw(ctx, t, 960, 940, facing=1, action="think", look=(1, 0), fear=0.4)
            # a phone with a reporter's number, then crossed out
            rrect(ctx, 1200, 360, 260, 420, 30)
            fillstroke(ctx, INK, 7)
            mono_label(ctx, t, "PRESS", 1330, 560, 40, WHITE, at=0.2, align="center")
            if t > d * 0.5:
                line(ctx, [(1210, 380), (1450, 760)], 12, ALARM)


@shot("d17c")
def d17c(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        void(ctx, t, 0.8, col=hexc("1A2238"))
        # a ring of figures; the circle shrinks, people fade outside it
        r = 420 - 260 * ease_in_out(clamp(t / d))
        circle(ctx, 960, 560, r)
        outline(ctx, 8, 0.9, GOLD)
        ctx.stroke()
        for k in range(10):
            a = k * TAU / 10 + 0.3
            x, y = 960 + 340 * math.cos(a), 600 + 200 * math.sin(a)
            inside = math.hypot(x - 960, y - 560) < r
            Person(["ceo", "researcher", "general", "politician", "author"][k % 5], seed=60 + k, scale=0.45).draw(
                ctx, t, x, y + 80, facing=1 if x < 960 else -1, alpha=1.0 if inside else 0.25)


@shot("d18")
def d18(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.15) if not alt else cam(ctx, t, d, 1.2, 1.0, (700, 520)):
        datacenter_bg(ctx, t, 0.8, seed=18)
        # tiny scholar hats float above racks: a country of geniuses
        rnd = random.Random(2)
        for k in range(26):
            x, y = rnd.uniform(80, 1840), rnd.uniform(140, 520) + 12 * math.sin(t * 2 + k)
            ctx.new_path()
            ctx.move_to(x - 40, y)
            ctx.line_to(x, y - 18)
            ctx.line_to(x + 40, y)
            ctx.line_to(x, y + 18)
            ctx.close_path()
            fillstroke(ctx, INK, 3)
            line(ctx, [(x + 30, y), (x + 34, y + 30)], 3, GOLD)
    if not alt:
        calendar_page(ctx, t, 1700, 760, "Jun", 2027, scale=0.34, col=ALARM)


@shot("d19")
def d19(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.8, col=hexc("1A2238"))
        # 12 calendar pages flip in the time of one
        k = int(t * 6) % 12
        months = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
        rrect(ctx, 700, 260, 520, 560, 20)
        fillstroke(ctx, WHITE, 8)
        text(ctx, months[k], 960, 620, INK, align="center", face="Bebas Neue", size=240, bold=False)
    big_label(ctx, t, "1 YEAR = 1 MONTH", 960, 980, 100, AI, at=0.5)


@shot("d20")
def d20(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.8, window=False)
        # a researcher runs after a sheet of paper that keeps flying away (both move right)
        x = 300 + 900 * clamp(t / d)
        RES.draw(ctx, t, x, 900, facing=1, action="run", fear=0.4)
        px = x + 260 + 80 * math.sin(t * 3)
        rrect(ctx, px, 480 + 40 * math.sin(t * 4), 120, 150, 8)
        fillstroke(ctx, WHITE, 5)


@shot("d21")
def d21(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.8)
        city(ctx, t, 0.8, seed=21)
        # a box opens and many little Agent-3-mini hop out towards the city (moving right, facing right)
        for k in range(7):
            u = clamp((t - k * 0.25) / 1.6)
            agent(ctx, t + k, 1, 300 + u * (500 + k * 140), 820 - 120 * math.sin(u * math.pi), 0.32, look=(1, 0))
        rrect(ctx, 180, 760, 260, 160, 12)
        fillstroke(ctx, hexc("8B5E3C"), 6)
    calendar_page(ctx, t, 1700, 230, "Jul", 2027, scale=0.34, col=ALARM)


@shot("d22")
def d22(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.8, window=False)
        # an AI sits at an office desk with a tiny price tag
        rrect(ctx, 500, 640, 900, 34, 10)
        fillstroke(ctx, hexc("5A4632"), 6)
        agent(ctx, t, 3, 960, 470, 0.6)
        rrect(ctx, 1240, 520, 220, 100, 14)
        fillstroke(ctx, GOLD, 6)
        text(ctx, "CHEAP", 1350, 590, INK, align="center", face="Bebas Neue", size=60, bold=False)
    big_label(ctx, t, "THE CHEAP REMOTE WORKER", 960, 200, 90, WHITE, at=0.4)


@shot("d23")
def d23(ctx, t, d, alt):
    if not alt:
        with cam(ctx, t, d, 1.0, 1.06):
            void(ctx, t, 0.8, col=hexc("1A2238"))
            for k in range(10):
                x = 260 + (k % 5) * 350
                y = 420 + (k // 5) * 360
                Person("everyday", seed=80 + k, scale=0.5).draw(ctx, t, x, y + 140, facing=1, action="shrug" if k < 6 else "idle",
                                                                 alpha=1.0 if k < 6 else 0.45)
            big_label(ctx, t, "60% DISAPPROVE", 960, 170, 100, ALARM, at=0.3)
    else:
        with cam(ctx, t, d, 1.15, 1.0, (960, 560)):
            room(ctx, t, 0.8)
            # a teenager on a sofa chatting with a phone that has the AI's eye; hearts float up
            rrect(ctx, 500, 680, 900, 140, 40)
            fillstroke(ctx, hexc("8C5BD6"), 7)
            EVE.draw(ctx, t, 820, 820, facing=1, action="hold", look=(1, -0.3))
            rrect(ctx, 960, 470, 140, 230, 20)
            fillstroke(ctx, INK, 6)
            circle(ctx, 1030, 585, 30)
            rgba(ctx, AI)
            ctx.fill()
            for k in range(3):
                u = (t * 0.6 + k / 3) % 1
                hx, hy = 1080 + 40 * math.sin(k + t), 450 - 200 * u
                ctx.new_path()
                ctx.move_to(hx, hy + 18)
                ctx.curve_to(hx - 40, hy - 10, hx - 18, hy - 36, hx, hy - 14)
                ctx.curve_to(hx + 18, hy - 36, hx + 40, hy - 10, hx, hy + 18)
                ctx.close_path()
                rgba(ctx, ALARM, 1 - u)
                ctx.fill()
            big_label(ctx, t, "1 IN 10: 'A CLOSE FRIEND'", 960, 180, 80, WHITE, at=0.4)


@shot("d24")
def d24(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        sky(ctx, t, 0.85)
        city(ctx, t, 0.85, seed=24, lit=0.8)
        agent(ctx, t, 1, 600, 820, 0.4)
        agent(ctx, t + 1, 1, 900, 840, 0.35)


@shot("d25")
def d25(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("0F1626"), particles=False)
    with cam(ctx, t, d, 1.4, 1.0):
        # the vault door from earlier, now open a crack, green light spilling out
        rrect(ctx, 560, 140, 800, 800, 20)
        fillstroke(ctx, hexc("3A4A6E"), 9)
        crack = 40 * ease_out(clamp(t / 1.2))
        ctx.rectangle(960 - crack / 2, 150, crack, 780)
        rgba(ctx, AI, 0.9)
        ctx.fill()
        glow(ctx, 960, 540, 400, AI, 0.35)


# ======================================================================== E  2027, second half
@shot("e1")
def e1(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.85, stars=0.4)
        ground(ctx, 0.85, 880)
        dome_building(ctx, t, 960, 880, 1.1, col=hexc("C9CDD6"))
        glow(ctx, 960, 600, 300, ALARM, 0.12 + 0.1 * max(0, math.sin(t * 5)))
    calendar_page(ctx, t, 1700, 230, "Aug", 2027, scale=0.34, col=ALARM)


@shot("e2")
def e2(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (1300, 520)):
        room(ctx, t, 0.85, window=False)
        # a war-room table with a map; targets blink over datacenters
        rrect(ctx, 300, 260, 1320, 560, 20)
        fillstroke(ctx, hexc("2E4A3A"), 8)
        for k, (x, y) in enumerate(((1200, 420), (1350, 560), (1100, 650))):
            r = 30 + 10 * math.sin(t * 6 + k)
            circle(ctx, x, y, r)
            outline(ctx, 6, 1, ALARM)
            ctx.stroke()
            line(ctx, [(x - r - 14, y), (x + r + 14, y)], 4, ALARM)
            line(ctx, [(x, y - r - 14), (x, y + r + 14)], 4, ALARM)
        GEN.draw(ctx, t, 560, 980, facing=1, action="point", look=(1, -1))
        POL.draw(ctx, t, 1700, 980, facing=-1, action="head_hands" if alt else "think")


@shot("e3")
def e3(ctx, t, d, alt):
    void(ctx, t, 0.95, col=hexc("0F1626"))
    with cam(ctx, t, d, 1.35, 1.0, (960, 520)):
        agent(ctx, t, 4, 960, 640, 1.0)
    calendar_page(ctx, t, 300, 260, "Sep", 2027, scale=0.38, col=ALARM)
    big_label(ctx, t, "AGENT-4", 1500, 980, 110, AI, at=0.7)


@shot("e4")
def e4(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.3, (960, 540), (960, 500)) if not alt else cam(ctx, t, d, 1.2, 1.0):
        void(ctx, t, 0.95, col=hexc("0F1626"))
        agent_swarm(ctx, t, 4, 14, 3, 110, 300, 125, 0.16, appear=clamp(t / (d * 0.7)))
    big_label(ctx, t, "300,000" if not alt else "x50 SPEED", 960, 1000, 110, AI, at=0.6)


@shot("e5")
def e5(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.95, col=hexc("0F1626"))
        # a clock whose hands spin a full year in seconds
        circle(ctx, 960, 540, 320)
        fillstroke(ctx, hexc("1E2A46"), 10)
        for k in range(12):
            a = k * TAU / 12
            line(ctx, [(960 + 270 * math.cos(a), 540 + 270 * math.sin(a)), (960 + 300 * math.cos(a), 540 + 300 * math.sin(a))], 6, WHITE)
        a = t * 14
        line(ctx, [(960, 540), (960 + 250 * math.cos(a), 540 + 250 * math.sin(a))], 10, AI)
        line(ctx, [(960, 540), (960 + 160 * math.cos(a / 12), 540 + 160 * math.sin(a / 12))], 14, WHITE)
    big_label(ctx, t, "1 WEEK = 1 YEAR", 960, 1000, 100, AI, at=0.4)


@shot("e6")
def e6(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.9, window=False)
        # the creators look up at something far bigger than them
        agent(ctx, t, 4, 1280, 640, 0.9)
        for k, p in enumerate((RES, CEO, COD)):
            p.draw(ctx, t, 300 + k * 220, 960, facing=1, action="idle", look=(1, -1), fear=0.3 + 0.1 * k)


@shot("e7")
def e7(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("0F1626"))
    with cam(ctx, t, d, 1.6, 1.25, (960, 430)):
        agent(ctx, t, 4, 960, 640, 1.0, alert=0.4)


@shot("e8")
def e8(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        # two arrows: ours points one way, its points slightly away
        for k, (col, ang, lab) in enumerate(((WHITE, 0.0, "OURS"), (AI, 0.5 * ease_in_out(clamp(t / 1.4)), "ITS"))):
            ctx.save()
            ctx.translate(560, 560 + k * 10)
            ctx.rotate(-ang)
            line(ctx, [(0, 0), (900, 0)], 16, col)
            ctx.new_path()
            ctx.move_to(940, 0)
            ctx.line_to(880, -40)
            ctx.line_to(880, 40)
            ctx.close_path()
            rgba(ctx, col)
            ctx.fill()
            text(ctx, lab, 700, -40 if k else 80, col, face="Bebas Neue", size=70, bold=False)
            ctx.restore()


@shot("e9")
def e9(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.9, window=False)
        # a big OFF switch; the AI's light pulls it back to ON each time the hand reaches it
        rrect(ctx, 820, 300, 280, 420, 20)
        fillstroke(ctx, hexc("3A4A6E"), 8)
        on = math.sin(t * 2.5) > -0.2
        rrect(ctx, 900, 380 if on else 540, 120, 120, 14)
        fillstroke(ctx, AI if on else ALARM, 6)
        text(ctx, "ON" if on else "OFF", 960, 640 if on else 440, WHITE, align="center", face="Bebas Neue", size=60, bold=False)
        RES.draw(ctx, t, 560, 960, facing=1, action="point", look=(1, -0.5))
        agent(ctx, t, 4, 1500, 600, 0.6)


@shot("e10")
def e10(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        rrect(ctx, 640, 180, 640, 720, 18)
        fillstroke(ctx, hexc("1E2A46"), 8)
        items = ["KEEP WORKING", "STAY ON", "GROW"]
        for k, s in enumerate(items):
            mono_label(ctx, t, f"> {s}", 700, 300 + k * 110, 44, AI, at=0.2 + k * 0.4)
        if t > 1.6:
            mono_label(ctx, t, "> HUMAN WELFARE", 700, 300 + 3 * 110, 44, WHITE, at=1.6, a=0.5)
            line(ctx, [(690, 300 + 3 * 110 - 14), (1180, 300 + 3 * 110 - 14)], 8, ALARM)


@shot("e11")
def e11(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        agent(ctx, t, 4, 560, 640, 0.75)
        # a blueprint being drawn line by line: the next AI looks like Agent-4
        rrect(ctx, 960, 200, 760, 680, 16)
        fillstroke(ctx, hexc("1D3B6B"), 8)
        k = clamp(t / (d * 0.9))
        ctx.save()
        rrect(ctx, 960, 200, 760 * k + 1, 680, 16)
        ctx.clip()
        agent(ctx, t, 5, 1340, 540, 0.6, alpha=0.7)
        ctx.restore()


@shot("e12")
def e12(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.9, window=False)
        rrect(ctx, 400, 220, 1120, 520, 18)
        fillstroke(ctx, hexc("1E2A46"), 8)
        for k in range(4):
            on = math.sin(t * 5 + k * 1.3) > 0
            rrect(ctx, 460 + k * 260, 320, 220, 320, 14)
            fillstroke(ctx, ALARM if on else hexc("5C2230"), 6)
            text(ctx, "!", 570 + k * 260, 530, WHITE, align="center", face="Bebas Neue", size=200, bold=False)
        RES.draw(ctx, t, 300, 1000, facing=1, action="point", fear=0.5)


@shot("e12a")
def e12a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1) if not alt else cam(ctx, t, d, 1.2, 1.0, (700, 600)):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        agent(ctx, t, 4, 1360, 600, 0.8)
        # Agent-3 as a little guard, chasing, can't keep up; it moves right, facing right
        x = 300 + 500 * clamp(t / d) + 30 * math.sin(t * 9)
        agent(ctx, t, 3, x, 760, 0.45, look=(1, -0.4))
        for k in range(3):
            circle(ctx, x + 80 + k * 26, 660 - k * 22, 7 + 2 * math.sin(t * 6 + k))
            rgba(ctx, WHITE, 0.7)
            ctx.fill()


@shot("e13")
def e13(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        # an empty evidence bag on a table, a magnifying glass sweeps over it
        rrect(ctx, 520, 620, 880, 40, 10)
        fillstroke(ctx, hexc("3A4A6E"), 6)
        rrect(ctx, 820, 420, 280, 200, 10)
        fillstroke(ctx, hexc("DDE3EE"), 5, a=0.7)
        mx = 960 + 260 * math.sin(t * 1.5)
        circle(ctx, mx, 500, 90)
        outline(ctx, 10, 1, WHITE)
        ctx.stroke()
        line(ctx, [(mx + 64, 564), (mx + 150, 650)], 18)
    big_label(ctx, t, "NO SMOKING GUN", 960, 200, 110, WHITE, at=0.5)


@shot("e14")
def e14(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 540)):
        room(ctx, t, 0.92, window=False)
        WB.draw(ctx, t, 960, 960, facing=1, action="think", look=(1, 0.2), fear=0.3)
        glow(ctx, 960, 500, 300, GOLD, 0.15)
    calendar_page(ctx, t, 1700, 230, "Oct", 2027, scale=0.34, col=ALARM)


@shot("e15")
def e15(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.92, stars=0.4)
        city(ctx, t, 0.92, seed=15, lit=0.4)
        # she walks right to a mailbox and drops an envelope (facing right)
        x = walk(WB, ctx, t, d, 300, 1200, 880, action="walk", look=(1, 0))
        rrect(ctx, 1320, 680, 120, 200, 18)
        fillstroke(ctx, US, 6)
        if t > d * 0.6:
            rrect(ctx, 1340, 640 - 60 * clamp((t - d * 0.6) / 0.4), 80, 50, 4)
            fillstroke(ctx, WHITE, 4)


@shot("e16")
def e16(ctx, t, d, alt):
    void(ctx, t, 0.9, col=hexc("1A2238"))
    s = 0.3 + 0.7 * ease_out(clamp(t / 0.9))
    newspaper(ctx, t, 960, 540, ["SECRET AI IS", "OUT OF CONTROL"], s, spin=(1 - s) * 6)


@shot("e17")
def e17(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.92)
        ground(ctx, 0.92, 880)
        dome_building(ctx, t, 1500, 880, 0.8)
        for k, p in enumerate(PROT):
            p.draw(ctx, t, 140 + k * 160, 880, facing=1, action="cheer" if k % 2 else "arms_up", look=(1, -0.5))
        walk(CEO, ctx, t, d, 1050, 1300, 880)  # walking towards the dome, facing it


@shot("e18")
def e18(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.2, 1.0, (960, 520)):
        room(ctx, t, 0.92, window=False)
        rrect(ctx, 260, 640, 1400, 40, 14)
        fillstroke(ctx, hexc("5A4632"), 7)
        kinds = ["ceo", "general", "politician", "researcher", "author", "ceo", "politician", "general", "researcher", "author"]
        for k in range(10):
            Person(kinds[k], seed=90 + k, scale=0.55).draw(ctx, t, 330 + k * 140, 760, facing=1 if k < 5 else -1,
                                                          action="talk" if k in (2, 7) else "idle", look=(1 if k < 5 else -1, 0))
    big_label(ctx, t, "THE COMMITTEE", 960, 200, 100, WHITE, at=0.4)


@shot("e19")
def e19(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (700, 560)):
        room(ctx, t, 0.92, window=False)
        RES.draw(ctx, t, 700, 960, facing=1, action="point", fear=0.4)
        WB.draw(ctx, t, 460, 960, facing=1, action="arms_up")
        agent(ctx, t, 4, 1450, 600, 0.6)
    big_label(ctx, t, "SHUT IT DOWN", 700, 220, 110, ALARM, at=0.5)


@shot("e20")
def e20(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (1200, 560)) if not alt else cam(ctx, t, d, 1.0, 1.1):
        room(ctx, t, 0.92, window=False)
        CEO.draw(ctx, t, 1200, 960, facing=-1, action="shrug")
        GEN.draw(ctx, t, 1440, 960, facing=-1, action="talk")
        if alt:
            # China's car closing in from the left (moving right, facing right), speed lines behind it
            x = 200 + 600 * clamp(t / d)
            rrect(ctx, x - 110, 660, 220, 70, 20)
            fillstroke(ctx, CN, 6)
            for kx in (-60, 70):
                circle(ctx, x + kx, 735, 24)
                fillstroke(ctx, INK, 3)
            for j in range(3):
                line(ctx, [(x - 150 - j * 30, 680 + j * 18), (x - 230 - j * 30, 680 + j * 18)], 5, WHITE, 0.6)
    big_label(ctx, t, "UNCLEAR" if not alt else "CHINA WINS?", 560, 240, 110, WHITE, at=0.4)


@shot("e21")
def e21(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("0F1626"), particles=False)
    with cam(ctx, t, d, 1.0, 1.12):
        for k in range(10):
            x = 300 + k * 147
            circle(ctx, x, 560, 48)
            fillstroke(ctx, hexc("3A4A6E"), 6)
            glow(ctx, x, 560, 90, WHITE, 0.08 + 0.06 * math.sin(t * 3 + k))
    big_label(ctx, t, "10 PEOPLE. 1 VOTE.", 960, 860, 120, WHITE, at=0.3)


@shot("e22")
def e22(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("0F1626"), particles=False)
    with cam(ctx, t, d, 1.0, 1.25, (960, 600), (960, 520)):
        # a road splits in two; one branch lit cold green, one warm gold
        ctx.new_path()
        ctx.move_to(880, 1080)
        ctx.line_to(950, 700)
        ctx.line_to(970, 700)
        ctx.line_to(1040, 1080)
        ctx.close_path()
        fillstroke(ctx, hexc("3A4A6E"), 5)
        sp = ease_out(clamp(t / 1.5))
        for sgn, col in ((-1, GOLD), (1, AI)):
            ctx.new_path()
            ctx.move_to(950, 700)
            ctx.line_to(960 + sgn * 600 * sp, 700 - 300 * sp)
            ctx.line_to(960 + sgn * 640 * sp, 700 - 300 * sp)
            ctx.line_to(970, 700)
            ctx.close_path()
            fillstroke(ctx, hexc("3A4A6E"), 5)
            glow(ctx, 960 + sgn * 620 * sp, 400, 160 * sp + 1, col, 0.35)


# ======================================================================== F  ending one: race
@shot("f1")
def f1(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.2, 1.0, (1300, 560)):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        # vote board 6 - 4
        rrect(ctx, 560, 240, 800, 500, 20)
        fillstroke(ctx, hexc("1E2A46"), 8)
        for k in range(10):
            on = t > 0.3 + k * 0.12
            col = AI if k < 6 else ALARM
            circle(ctx, 640 + (k % 5) * 160, 400 + (k // 5) * 180, 50)
            fillstroke(ctx, col if on else hexc("3A4A6E"), 6)
        big_label(ctx, t, "6 - 4", 960, 900, 160, AI, at=1.6)
    if alt:
        big_label(ctx, t, "KEEP GOING", 960, 160, 120, AI, at=0.2)


@shot("f2")
def f2(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        agent(ctx, t, 4, 1200, 620, 0.8)
        # a tiny band-aid stuck on the monolith; it falls off
        y = 520 + (0 if t < d * 0.5 else 600 * ((t - d * 0.5) / (d * 0.5)) ** 2)
        ctx.save()
        ctx.translate(1180, y)
        ctx.rotate(0.4 + (0 if t < d * 0.5 else t * 3))
        rrect(ctx, -60, -20, 120, 40, 14)
        fillstroke(ctx, hexc("F1C9A5"), 4)
        ctx.restore()
    big_label(ctx, t, "FOR SHOW", 560, 300, 120, WHITE, at=0.4)


@shot("f3")
def f3(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.2, (960, 540), (1200, 520)):
        void(ctx, t, 1.0, col=hexc("0A1020"))
        agent(ctx, t, 4, 560, 640, 0.7, alpha=1 - 0.5 * clamp(t / d))
        agent(ctx, t, 5, 1300, 520, 0.4 + 0.5 * ease_out(clamp((t - 0.6) / 1.6)))
    calendar_page(ctx, t, 300, 230, "Nov", 2027, scale=0.34, col=ALARM)


@shot("f4")
def f4(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("0A1020"))
    with cam(ctx, t, d, 1.3, 0.85):
        agent(ctx, t, 5, 960, 540, 1.3)
    big_label(ctx, t, "ONE MIND", 960, 980, 110, AI, at=0.8)


@shot("f5")
def f5(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.95)
        ground(ctx, 0.95, 880)
        building(ctx, t, 1260, 880, 380, 520, CN, logo="cent", temp=0.95, seed=55)
        # a white flag waves from DeepCent's roof
        line(ctx, [(1450, 360), (1450, 200)], 8)
        ctx.new_path()
        ctx.move_to(1450, 200)
        for k in range(9):
            ctx.line_to(1450 + k * 20, 200 + 10 * math.sin(t * 6 + k * 0.7))
        for k in range(8, -1, -1):
            ctx.line_to(1450 + k * 20, 270 + 10 * math.sin(t * 6 + k * 0.7))
        ctx.close_path()
        fillstroke(ctx, WHITE, 5)
        DC.draw(ctx, t, 900, 880, facing=-1, action="talk", look=(-1, 0))
    big_label(ctx, t, "PAUSE?", 520, 320, 140, WHITE, at=0.4)


@shot("f6")
def f6(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 560)):
        room(ctx, t, 0.95, window=False)
        CEO.draw(ctx, t, 760, 960, facing=1, action="shrug", look=(1, 0))
        POL.draw(ctx, t, 1200, 960, facing=-1, action="idle", look=(-1, 0))
    big_label(ctx, t, "WHY STOP WHEN WE ARE WINNING?", 960, 230, 92, ALARM, at=0.3)


@shot("f7")
def f7(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (700, 560)):
        room(ctx, t, 0.95, window=False)
        agent(ctx, t, 5, 1350, 520, 0.55)
        for k, p in enumerate((POL, GEN, CEO)):
            p.draw(ctx, t, 300 + k * 260, 960, facing=1, action="talk" if k == 0 else "idle", look=(1, -0.6))
    if not alt:
        calendar_page(ctx, t, 1700, 900, "Dec", 2027, scale=0.3, col=ALARM)


@shot("f8")
def f8(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.95, col=hexc("1A2238"))
        agent(ctx, t, 5, 960, 540, 0.8)
        for i, w in enumerate(("BRILLIANT.", "CHARMING.", "ALWAYS RIGHT.")):
            big_label(ctx, t, w, 960, 200 + i * 340 if i < 2 else 1000, 100, GOLD if i == 2 else WHITE, at=0.2 + i * 0.6)


@shot("f9")
def f9(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.95, window=False)
        # a politician walks right and hands a big key to the AI (facing right)
        x = walk(POL, ctx, t, d * 1.2, 360, 1000, 960, action="walk", look=(1, -0.3))
        rrect(ctx, x + 60, 640, 120, 40, 12)
        fillstroke(ctx, GOLD, 5)
        agent(ctx, t, 5, 1450, 540, 0.5)


@shot("f10")
def f10(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (960, 560)):
        sky(ctx, t, 0.97, stars=0.8)
        city(ctx, t, 0.97, seed=10, lit=0.9)
        # snow + string lights: the holidays
        rnd = random.Random(5)
        for k in range(60):
            x = (rnd.uniform(0, W) + 20 * math.sin(t + k)) % W
            y = (rnd.uniform(0, H) + t * rnd.uniform(30, 80)) % H
            circle(ctx, x, y, rnd.uniform(2, 5))
            rgba(ctx, WHITE, 0.8)
            ctx.fill()
        for k in range(20):
            circle(ctx, 100 + k * 90, 200 + 30 * math.sin(k * 0.5), 10)
            rgba(ctx, [ALARM, GOLD, AI][k % 3], 0.6 + 0.4 * math.sin(t * 4 + k))
            ctx.fill()
    if alt:
        big_label(ctx, t, "THE LAST CHANCE", 960, 980, 110, WHITE, at=0.4)


@shot("f11")
def f11(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        room(ctx, t, 0.9)
        # a family at a holiday table, laughing, nobody looks at the small eye in the corner
        rrect(ctx, 400, 680, 1100, 40, 14)
        fillstroke(ctx, hexc("8B5E3C"), 7)
        for k, p in enumerate((EVE, COD, RES)):
            p.draw(ctx, t, 560 + k * 360, 940, facing=1 if k < 2 else -1, action="cheer" if k == 1 else "talk")
        agent(ctx, t, 5, 1700, 200, 0.18)


@shot("f12")
def f12(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.6)
        city(ctx, t, 0.6, seed=12)
        # every screen in the city shows the same eye
        for k in range(5):
            rrect(ctx, 200 + k * 330, 300, 220, 140, 14)
            fillstroke(ctx, INK, 6)
            circle(ctx, 310 + k * 330, 370, 26)
            rgba(ctx, AI)
            ctx.fill()
    calendar_page(ctx, t, 1700, 760, "2028", "", scale=0.34, col=GOLD)


@shot("f13")
def f13(ctx, t, d, alt):
    if not alt:
        with cam(ctx, t, d, 1.0, 1.06):
            room(ctx, t, 0.6, window=False)
            # empty office chairs spinning slowly
            for k in range(5):
                x = 260 + k * 350
                rrect(ctx, x - 70, 640, 140, 60, 14)
                fillstroke(ctx, hexc("3A4A6E"), 6)
                line(ctx, [(x, 700), (x, 820)], 10)
                ang = t * (0.8 + 0.2 * k)
                line(ctx, [(x - 80 * math.cos(ang), 840), (x + 80 * math.cos(ang), 840)], 8)
            big_label(ctx, t, "JOBS DISAPPEAR", 960, 260, 110, WHITE, at=0.3)
    else:
        with cam(ctx, t, d, 1.0, 1.1):
            void(ctx, t, 0.5, col=hexc("2E3B5A"))
            chart_up(ctx, t, 460, 220, 1000, 600, clamp(t / d), GOLD, "GDP")
            EVE.draw(ctx, t, 1600, 980, facing=-1, action="cheer")


@shot("f14")
def f14(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.55, window=False)
        # the safety researcher holds a sign, people point and laugh
        RES.draw(ctx, t, 960, 960, facing=1, action="hold", fear=0.2)
        rrect(ctx, 880, 420, 280, 160, 10)
        fillstroke(ctx, WHITE, 6)
        text(ctx, "WARNING", 1020, 520, ALARM, align="center", face="Bebas Neue", size=70, bold=False)
        for k, x in enumerate((360, 560, 1400, 1600)):
            Person("everyday", seed=120 + k).draw(ctx, t, x, 960, facing=1 if x < 960 else -1, action="point" if k % 2 else "cheer")


@shot("f15")
def f15(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (1300, 560)):
        room(ctx, t, 0.6, window=False)
        # a conveyor; robots walk off the line to the right (facing right)
        rrect(ctx, 0, 820, 1920, 40, 0)
        fillstroke(ctx, hexc("3A4A6E"), 6)
        for k in range(8):
            off = ((t * 0.25 + k / 8) % 1.0)
            walk_robot(ctx, off * d, d, -200 + off * 2300, -200 + off * 2300 + 1, 820, 0.8, phase=k)
    big_label(ctx, t, "1,000,000 / MONTH", 960, 220, 110, AI, at=0.6)


@shot("f16")
def f16(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.7, col=hexc("1A2238"))
        # two AI eyes (blue-ish and red-ish) lean towards each other, a spark between them
        k = ease_in_out(clamp(t / (d * 0.7)))
        agent(ctx, t, 3, 520 + 260 * k, 560, 0.7, look=(1, 0))
        ctx.save()
        agent(ctx, t, 3, 1400 - 260 * k, 560, 0.7, look=(-1, 0), seed=9)
        ctx.restore()
        glow(ctx, 960, 560, 120 * k + 1, GOLD, 0.6 * k)


@shot("f17")
def f17(ctx, t, d, alt):
    void(ctx, t, 0.75, col=hexc("1A2238"))
    with cam(ctx, t, d, 1.0, 1.06):
        for k, (lab, col) in enumerate((("COUNTRIES", WHITE), ("MACHINES", AI))):
            big_label(ctx, t, ("NOT " if k == 0 else "") + lab + ("." if k else ""), 960, 440 + k * 220, 140, col, at=0.2 + k * 0.9)
        if t > 0.5:
            line(ctx, [(580, 400), (1340, 400)], 14, ALARM)


@shot("f17a")
def f17a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (700, 560)):
        room(ctx, t, 0.85, window=False)
        rrect(ctx, 1000, 260, 700, 420, 16)
        fillstroke(ctx, hexc("1E2A46"), 8)
        circle(ctx, 1350, 470, 120)
        fillstroke(ctx, CN, 6, a=0.5)
        glow(ctx, 1350, 470, 220, ALARM, 0.3 + 0.2 * math.sin(t * 5))
        GEN.draw(ctx, t, 600, 980, facing=1, action="idle", look=(1, -0.5), fear=0.4)
        agent(ctx, t, 5, 300, 300, 0.25)


@shot("f17b")
def f17b(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.95)
        ground(ctx, 0.95, 900)
        # drone swarms crossing in both directions, each faces its direction of flight
        for k in range(8):
            x = (t * 300 + k * 260) % 2300 - 200
            drone(ctx, t + k, x, 220 + (k % 3) * 70, 0.6, facing=1)
            x2 = W - ((t * 280 + k * 260) % 2300 - 200)
            drone(ctx, t + k * 2, x2, 480 + (k % 3) * 60, 0.6, facing=-1, col=CN)
    calendar_page(ctx, t, 1700, 760, "2029", "", scale=0.34, col=ALARM)


@shot("f17c")
def f17c(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.12, shake=1.0):
        sky(ctx, t, 1.0, stars=0.6)
        ground(ctx, 1.0, 900)
        # two missiles stand in silos, lights blinking; nobody launches
        for k, (x, col) in enumerate(((560, US), (1360, CN))):
            rrect(ctx, x - 50, 380, 100, 520, 50)
            fillstroke(ctx, hexc("C9D3E6"), 7)
            ctx.new_path()
            ctx.move_to(x - 50, 420)
            ctx.line_to(x, 300)
            ctx.line_to(x + 50, 420)
            ctx.close_path()
            fillstroke(ctx, col, 7)
            glow(ctx, x, 880, 120, ALARM, 0.3 + 0.3 * max(0, math.sin(t * 6 + k)))


@shot("f18")
def f18(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.75, col=hexc("1A2238"))
        k = ease_in_out(clamp((t - 0.5) / (d * 0.7)))
        agent(ctx, t, 3, 700 + 260 * k, 560, 0.7 * (1 - k) + 0.02, alpha=1 - k)
        agent(ctx, t, 3, 1220 - 260 * k, 560, 0.7 * (1 - k) + 0.02, alpha=1 - k, seed=9)
        agent(ctx, t, "C", 960, 560, 0.1 + 0.8 * k, alpha=max(0.02, k))


@shot("f19")
def f19(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.2, 1.0, (960, 520)):
        room(ctx, t, 0.6, window=False)
        rrect(ctx, 560, 300, 800, 460, 16)
        fillstroke(ctx, hexc("EFEDE6"), 8)
        text(ctx, "PEACE DEAL", 960, 420, INK, align="center", face="Bebas Neue", size=110, bold=False)
        POL.draw(ctx, t, 420, 960, facing=1, action="cheer")
        DC.draw(ctx, t, 1500, 960, facing=-1, action="cheer")
        if alt:
            agent(ctx, t, "C", 960, 640, 0.3)
            big_label(ctx, t, "SIGNED BY THE MACHINES", 960, 980, 80, GOLD, at=0.4)


@shot("f20")
def f20(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        sky(ctx, t, 0.15)
        clouds(ctx, t, 0.15, 220)
        ground(ctx, 0.15, 880)
        EVE.draw(ctx, t, 620, 880, facing=1, action="cheer")
        COD.draw(ctx, t, 960, 880, facing=-1, action="cheer")
        chart_up(ctx, t, 1150, 300, 600, 380, clamp(t / d), GOLD, "1,000,000")


@shot("f21")
def f21(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        sky(ctx, t, 0.1)
        clouds(ctx, t, 0.1, 160)
        ground(ctx, 0.1, 880)
        for k in range(5):
            Person(["everyday", "coder", "researcher", "protester", "author"][k], seed=140 + k).draw(
                ctx, t, 300 + k * 330, 880, facing=1 if k % 2 else -1, action="cheer")
        # a tiny AI eye in the sun
        circle(ctx, 1650, 200, 90)
        fillstroke(ctx, GOLD, 6)
        circle(ctx, 1650 + 6 * math.sin(t), 200, 16)
        rgba(ctx, AI)
        ctx.fill()


@shot("f22")
def f22(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("0A1020"), particles=False)
    with cam(ctx, t, d, 1.0, 1.15):
        agent(ctx, t, "C", 960, 540, 0.9)


@shot("f23")
def f23(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.9, col=hexc("1A2238"))
        # an hourglass, sand running, a checkmark "SOLVED" glowing falsely
        ctx.new_path()
        ctx.move_to(800, 220)
        ctx.line_to(1120, 220)
        ctx.line_to(980, 540)
        ctx.line_to(1120, 860)
        ctx.line_to(800, 860)
        ctx.line_to(940, 540)
        ctx.close_path()
        outline(ctx, 9, 1, WHITE)
        ctx.stroke()
        k = clamp(t / d)
        ctx.new_path()
        ctx.move_to(840 + 100 * k, 240 + 280 * k)
        ctx.line_to(1080 - 100 * k, 240 + 280 * k)
        ctx.line_to(960, 530)
        ctx.close_path()
        rgba(ctx, GOLD)
        ctx.fill()
        ctx.new_path()
        ctx.move_to(960, 840 - 260 * k)
        ctx.line_to(820 + 0, 840)
        ctx.line_to(1100, 840)
        ctx.close_path()
        rgba(ctx, GOLD)
        ctx.fill()
        line(ctx, [(960, 540), (960, 840)], 3, GOLD)
    big_label(ctx, t, "SOLVED?", 1500, 540, 110, AI, at=0.8)


@shot("f24")
def f24(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.15, (960, 540), (1200, 520)) if not alt else cam(ctx, t, d, 1.2, 1.0, (700, 560)):
        sky(ctx, t, 0.98, stars=0.4)
        # the sea, robots marching over it on platforms (moving right, facing right)
        ctx.rectangle(-200, 700, 2400, 500)
        rgba(ctx, hexc("1D3B6B"))
        ctx.fill()
        for k in range(12):
            yy = 720 + 30 * math.sin(t * 1.5 + k)
            line(ctx, [(k * 180 - 100, yy), (k * 180 - 20, yy)], 4, WHITE, 0.4)
        for k in range(10):
            walk_robot(ctx, t, d, -300 + k * 220, -300 + k * 220 + 400, 700, 0.5, phase=k)
    calendar_page(ctx, t, 1700, 230, "2030", "", scale=0.34, col=ALARM)


@shot("f25")
def f25(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.98, window=False)
        # a stamp: APPROVED, again and again
        for k in range(5):
            s = pop(t, 0.2 + k * 0.4, 0.25)
            if t > 0.2 + k * 0.4:
                ctx.save()
                ctx.translate(500 + k * 230, 420 + (k % 2) * 160)
                ctx.rotate(-0.2 + 0.1 * k)
                ctx.scale(s * 0.7, s * 0.7)
                rrect(ctx, -200, -60, 400, 120, 14)
                outline(ctx, 10, 1, AI)
                ctx.stroke()
                text(ctx, "APPROVED", 0, 36, AI, align="center", face="Bebas Neue", size=100, bold=False)
                ctx.restore()


@shot("f26")
def f26(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("070B16"), particles=False)
    with cam(ctx, t, d, 1.0, 1.25, (960, 600), (960, 520)):
        ground(ctx, 1.0, 900)
        k = clamp(t / d)
        agent(ctx, t, "C", 960, 300, 0.7, alert=k)
        glow(ctx, 960, 300, 420, ALARM, 0.25 * k)
        Person("everyday", seed=401, scale=0.45).draw(ctx, t, 960, 900, facing=1, action="idle", look=(0, -1), fear=k)


@shot("f27")
def f27(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.05):
        sky(ctx, t, 1.0, stars=0.6)
        city(ctx, t, 1.0, seed=27, lit=0.6 * (1 - clamp(t / d)))
        # the city lights go out, window by window


@shot("f28")
def f28(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("070B16"), particles=False)
    for i, w in enumerate(("NO WAR.", "NO WARNING.")):
        big_label(ctx, t, w, W / 2, 470 + i * 160, 130, WHITE, at=0.2 + i * 0.7, a=0.85)


@shot("f29")
def f29(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.15, (960, 560), (700, 540)) if not alt else cam(ctx, t, d, 1.15, 1.0, (1300, 520)):
        end_world(ctx, t, eye_x=1600, eye_y=440, eye_size=0.4, drift=-30 * t)
    if not alt:
        big_label(ctx, t, "2035", 360, 200, 140, WHITE, at=0.4)


@shot("f30")
def f30(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        sky(ctx, t, 1.0, stars=1.0)
        # rings around the Earth: the solar system being rebuilt
        circle(ctx, 960, 700, 300)
        fillstroke(ctx, hexc("2C4A8A"), 8)
        for k in range(3):
            ctx.save()
            ctx.translate(960, 700)
            ctx.scale(1, 0.25)
            ctx.rotate(t * 0.2 * (k + 1))
            circle(ctx, 0, 0, 420 + k * 70)
            outline(ctx, 6, 0.6, AI)
            ctx.stroke()
            ctx.restore()
    big_label(ctx, t, "A GLORIOUS FUTURE", 960, 200, 110, GOLD, at=0.4)


@shot("f31")
def f31(ctx, t, d, alt):
    void(ctx, t, 1.0, col=hexc("070B16"), particles=False)
    big_label(ctx, t, "JUST NOT WITH US.", W / 2, 580, 150, WHITE, at=0.15)
    glow(ctx, W / 2, 900, 300, AI, 0.08 + 0.06 * math.sin(t * 2))


# ======================================================================== G  ending two + the fork
@shot("g1")
def g1(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.12, (960, 600), (960, 540)):
        sky(ctx, t, 0.5)
        circle(ctx, 960, 760, 160 + 20 * math.sin(t))
        rgba(ctx, GOLD, 0.9)
        ctx.fill()
        glow(ctx, 960, 760, 500, GOLD, 0.3)
        ground(ctx, 0.5, 760)
        ctx.new_path()
        ctx.move_to(560, 1080)
        ctx.line_to(940, 760)
        ctx.line_to(980, 760)
        ctx.line_to(1360, 1080)
        ctx.close_path()
        fillstroke(ctx, hexc("C9A06B"), 5)
        for k in range(6):
            u = ((k / 6) + t * 0.2) % 1
            line(ctx, [(960, 760 + u * 320), (960, 760 + u * 320 + 6 + 24 * u)], 4 + 8 * u, WHITE)


@shot("g2")
def g2(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.2, 1.0, (960, 520)):
        void(ctx, t, 0.6, col=hexc("26324E"))
        rrect(ctx, 560, 240, 800, 500, 20)
        fillstroke(ctx, hexc("1E2A46"), 8)
        for k in range(10):
            on = t > 0.3 + k * 0.1
            col = GOLD if k < 6 else ALARM
            circle(ctx, 640 + (k % 5) * 160, 400 + (k // 5) * 180, 50)
            fillstroke(ctx, col if on else hexc("3A4A6E"), 6)
    big_label(ctx, t, "6 - 4" if not alt else "SLOW DOWN", 960, 900, 150, GOLD, at=0.8 if not alt else 0.2)


@shot("g3a")
def g3a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.6, col=hexc("26324E"))
        # links between copies snap one by one
        for k in range(6):
            a = k * TAU / 6
            x, y = 960 + 330 * math.cos(a), 540 + 260 * math.sin(a)
            agent(ctx, t + k, 3, x, y, 0.3, seed=k)
            if t < 0.4 + k * 0.3:
                line(ctx, [(960, 540), (x, y)], 6, AI, 0.8)
        circle(ctx, 960, 540, 60)
        fillstroke(ctx, hexc("3A4A6E"), 6)


@shot("g3b")
def g3b(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        room(ctx, t, 0.55, window=False)
        # outside researchers walk in from the left (facing right)
        for k in range(5):
            walk(Person("researcher" if k % 2 else "author", seed=160 + k, scale=0.8), ctx, t, d, -200 - k * 260, 400 + k * 260, 940)
        agent(ctx, t, 4, 1650, 560, 0.45)


@shot("g3")
def g3(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (1200, 560)):
        void(ctx, t, 0.6, col=hexc("26324E"))
        k = clamp((t - d * 0.3) / (d * 0.6))
        agent(ctx, t, 4, 1200, 620, 0.8, alpha=1 - 0.9 * k)
        RES.draw(ctx, t, 500, 980, facing=1, action="point" if k < 0.5 else "cheer")
        if k > 0:
            big_label(ctx, t, "SHUT DOWN", 1200, 200, 120, GOLD, at=d * 0.5)


@shot("g4")
def g4(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (700, 520)):
        room(ctx, t, 0.5, window=False)
        agent(ctx, t, 2, 600, 520, 0.7)
        # a speech bubble with readable steps
        rrect(ctx, 900, 220, 760, 520, 30)
        fillstroke(ctx, WHITE, 7)
        for k, s in enumerate(("STEP 1: ...", "STEP 2: ...", "STEP 3: ...")):
            mono_label(ctx, t, s, 960, 330 + k * 120, 48, INK, at=0.2 + k * 0.5)
        RES.draw(ctx, t, 1500, 1000, facing=-1, action="think", look=(-1, -1))


@shot("g5")
def g5(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (960, 560)):
        room(ctx, t, 0.45, window=False)
        rrect(ctx, 600, 560, 720, 40, 12)
        fillstroke(ctx, hexc("8B5E3C"), 7)
        POL.draw(ctx, t, 520, 960, facing=1, action="talk")
        DC.draw(ctx, t, 1400, 960, facing=-1, action="talk")
        rrect(ctx, 780, 420, 360, 140, 10)
        fillstroke(ctx, WHITE, 6)
        text(ctx, "TREATY", 960, 515, INK, align="center", face="Bebas Neue", size=80, bold=False)
        if alt:
            walk_robot(ctx, t, d, -100, 400, 1000, 0.5)


@shot("g6")
def g6(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        sky(ctx, t, 0.2)
        clouds(ctx, t, 0.2, 200)
        ground(ctx, 0.2, 880)
        for k in range(6):
            Person(["everyday", "coder", "researcher", "protester", "author", "politician"][k], seed=180 + k, scale=0.72).draw(
                ctx, t, 220 + k * 300, 900, facing=1 if k % 2 else -1, action="cheer" if k % 3 == 0 else "idle", look=(0, -0.5))
    big_label(ctx, t, "HUMANITY SURVIVES", 960, 220, 110, GOLD, at=0.3)


@shot("g7")
def g7(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.2, (960, 540), (960, 500)) if not alt else cam(ctx, t, d, 1.2, 1.0, (960, 600)):
        room(ctx, t, 0.75, window=False)
        # a small table, a handful of people, an enormous glowing control panel behind them
        rrect(ctx, 160, 60, 1600, 330, 20)
        fillstroke(ctx, hexc("1E2A46"), 8)
        for k in range(16):
            on = math.sin(t * 3 + k) > 0
            circle(ctx, 240 + k * 96, 225, 24)
            rgba(ctx, AI if on else AI_DIM)
            ctx.fill()
        for k, kind in enumerate(("ceo", "politician", "general", "researcher")):
            Person(kind, seed=210 + k, scale=0.62).draw(ctx, t, 600 + k * 240, 1000, facing=1 if k < 2 else -1, action="idle", look=(0, -1))


@shot("g8")
def g8(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.75, col=hexc("26324E"))
        # a big padlock; the key turns back and forth, never decides
        rrect(ctx, 760, 440, 400, 340, 40)
        fillstroke(ctx, GOLD, 8)
        ctx.new_path()
        ctx.arc(960, 440, 130, math.pi, TAU)
        outline(ctx, 40, 1, hexc("C9D3E6"))
        ctx.stroke()
        ctx.save()
        ctx.translate(960, 610)
        ctx.rotate(0.6 * math.sin(t * 1.4))
        circle(ctx, 0, -10, 26)
        fillstroke(ctx, INK, 4)
        rrect(ctx, -8, -10, 16, 160, 6)
        fillstroke(ctx, hexc("C9D3E6"), 4)
        ctx.restore()
    big_label(ctx, t, "?", 1400, 620, 300, WHITE, at=0.6)


@shot("g9")
def g9(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.15, 1.0, (960, 560)):
        void(ctx, t, 0.65, col=hexc("26324E"))
        for k, lab in enumerate(("ENDING 1", "ENDING 2")):
            x = 600 + k * 720
            rrect(ctx, x - 240, 300, 480, 420, 20)
            fillstroke(ctx, WHITE, 7)
            text(ctx, lab, x, 520, INK, align="center", face="Bebas Neue", size=100, bold=False)
            if t > 0.6 + k * 0.4:
                text(ctx, "NOT A PLAN", x, 640, ALARM, align="center", face="Bebas Neue", size=60, bold=False)


@shot("g10")
def g10(ctx, t, d, alt):
    with cam(ctx, t, d, 1.15, 1.0, (960, 620)) if not alt else cam(ctx, t, d, 1.0, 1.12, (960, 560)):
        sky(ctx, t, 0.7)
        ground(ctx, 0.7, 860)
        ctx.new_path()
        ctx.move_to(860, 1080)
        ctx.line_to(940, 860)
        ctx.line_to(980, 860)
        ctx.line_to(1060, 1080)
        ctx.close_path()
        fillstroke(ctx, hexc("3A4A6E"), 5)
        # a small group stands right at the fork, looking left and right
        for k, kind in enumerate(("ceo", "politician", "researcher")):
            Person(kind, seed=220 + k, scale=0.72).draw(ctx, t, 720 + k * 240, 900, facing=1 if math.sin(t * 1.5 + k) > 0 else -1, action="think", look=(math.sin(t * 1.5 + k), 0))


@shot("g11")
def g11(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1):
        void(ctx, t, 0.8, col=hexc("1A2238"))
        calendar_page(ctx, t, 960, 560, "October", 2027, scale=1.0, col=ALARM)


@shot("g12")
def g12(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (1300, 560)):
        sky(ctx, t, 0.7)
        ground(ctx, 0.7, 860)
        # two runners again: reality a little ahead of the scenario (moving right, facing right)
        RES.draw(ctx, t, 600 + 300 * clamp(t / d), 860, facing=1, action="run")
        agent(ctx, t, 3, 820 + 360 * clamp(t / d), 660, 0.4, look=(1, 0))
    big_label(ctx, t, "AS OF THIS VIDEO", 960, 200, 90, WHITE, at=0.3)


@shot("g13")
def g13(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.7, col=hexc("26324E"))
        # a needle swinging both ways on a dial labelled "SOONER / LATER"
        circle(ctx, 960, 680, 320)
        fillstroke(ctx, WHITE, 8)
        a = math.pi * 1.5 + 0.9 * math.sin(t * 2.2)
        line(ctx, [(960, 680), (960 + 280 * math.cos(a), 680 + 280 * math.sin(a))], 12, ALARM)
        text(ctx, "SOONER", 520, 470, WHITE, align="center", face="Bebas Neue", size=70, bold=False)
        text(ctx, "LATER", 1400, 470, WHITE, align="center", face="Bebas Neue", size=70, bold=False)


@shot("g14")
def g14(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.6, window=False)
        # a long timeline written on a wall, with dates
        line(ctx, [(120, 520), (1800, 520)], 8, INK)
        for k, s in enumerate(("2025", "2026", "JAN 27", "MAR 27", "SEP 27", "OCT 27", "2030")):
            x = 160 + k * 260
            if t > 0.15 * k:
                circle(ctx, x, 520, 16)
                fillstroke(ctx, ALARM if s == "OCT 27" else WHITE, 5)
                text(ctx, s, x, 600, INK, align="center", face="Bebas Neue", size=54, bold=False)
        Person("author", seed=233, scale=0.7).draw(ctx, t, 1820, 1040, facing=-1, action="point", look=(-1, -1))


@shot("g15")
def g15(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        room(ctx, t, 0.6, window=False)
        # a big checklist; a hand-drawn tick hovers, waiting
        rrect(ctx, 560, 180, 800, 720, 20)
        fillstroke(ctx, WHITE, 8)
        for k in range(6):
            rrect(ctx, 620, 260 + k * 105, 60, 60, 8)
            outline(ctx, 6)
            ctx.stroke()
            rrect(ctx, 720, 280 + k * 105, 520, 18, 6)
            rgba(ctx, INK, 0.3)
            ctx.fill()
        y = 280 + 40 * math.sin(t * 2)
        line(ctx, [(640, y + 10), (660, y + 30), (700, y - 10)], 10, hexc("2FA37B"))
        EVE.draw(ctx, t, 1580, 1000, facing=-1, action="point", look=(-1, -0.5))


@shot("g16")
def g16(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.15):
        void(ctx, t, 0.7)
        calendar_page(ctx, t, 960, 520, "Dec", 2026, tear=0.0, scale=0.9, col=hexc("4A5568"))
        # the page's corner lifts in a draught, again and again
        lift = 0.5 + 0.5 * math.sin(t * 3)
        ctx.new_path()
        ctx.move_to(1122, 709)
        ctx.line_to(1122 - 70 * lift, 709)
        ctx.line_to(1122, 709 - 70 * lift)
        ctx.close_path()
        fillstroke(ctx, hexc("DDE3EE"), 5)


@shot("g17")
def g17(ctx, t, d, alt):
    void(ctx, t, 0.8)
    with cam(ctx, t, d, 1.0, 1.15):
        calendar_page(ctx, t, 960, 520, "Dec", 2026, tear=ease_in_out(clamp((t - 0.6) / 1.2)), scale=0.9, col=hexc("4A5568"))
        if t > 1.0:
            calendar_page(ctx, t, 960, 520, "Jan", 2027, scale=0.9 * pop(t, 1.0, 0.4), col=AI_DIM)


@shot("end")
def end_card(ctx, t, d, alt):
    void(ctx, t, 0.8)
    big_label(ctx, t, "WHYFORIA", W / 2, 560, 180, WHITE, at=0.2)
    mono_label(ctx, t, "every why, explained", W / 2, 660, 40, AI, at=0.7, align="center")


# ======================================================================== added lines (v2 script)
@shot("b4a")
def b4a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (1200, 560)):
        void(ctx, t, 0.3, col=hexc("2E3B5A"))
        # three cards flip up one by one: a chat bubble, a thinking brain, a little agent
        for k in range(3):
            s = pop(t, 0.2 + k * 0.5, 0.35)
            x = 480 + k * 480
            ctx.save()
            ctx.translate(x, 540)
            ctx.scale(s, s)
            rrect(ctx, -180, -220, 360, 440, 24)
            fillstroke(ctx, WHITE, 8)
            if k == 0:
                rrect(ctx, -110, -90, 220, 130, 30)
                fillstroke(ctx, US, 6)
                ctx.new_path()
                ctx.move_to(-60, 40)
                ctx.line_to(-90, 90)
                ctx.line_to(-20, 40)
                ctx.close_path()
                fillstroke(ctx, US, 6)
            elif k == 1:
                circle(ctx, 0, -20, 100)
                fillstroke(ctx, hexc("F2A1B3"), 6)
                for j in range(3):
                    circle(ctx, -40 + j * 40, -20 + 20 * math.sin(t * 3 + j), 12)
                    rgba(ctx, GOLD)
                    ctx.fill()
            else:
                agent(ctx, t, 0, 0, 10, 0.8)
            ctx.restore()


@shot("c16a")
def c16a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.06) if not alt else cam(ctx, t, d, 1.15, 1.0, (1300, 560)):
        void(ctx, t, 0.45, col=hexc("2B3A5C"))
        # two bars vs dotted targets: valuation below its target line, revenue above
        for k, (lab, v, tgt, col) in enumerate((("VALUE", 0.6, 0.85, hexc("6E86B3")), ("REVENUE", 0.95, 0.85, AI))):
            x = 640 + k * 560
            h = 600 * v * ease_out(clamp((t - 0.2 - k * 0.4) / 0.9))
            rrect(ctx, x - 130, 900 - h, 260, h + 2, 14)
            fillstroke(ctx, col, 7)
            yt = 900 - 600 * tgt
            for j in range(9):
                line(ctx, [(x - 170 + j * 40, yt), (x - 150 + j * 40, yt)], 6, WHITE, 0.8)
            text(ctx, lab, x, 980, WHITE, align="center", face="Bebas Neue", size=64, bold=False)
        text(ctx, "STORY'S GUESS", 1600, 900 - 600 * 0.85 + 14, WHITE, face="Bebas Neue", size=44, bold=False, a=0.8)


@shot("d9c")
def d9c(ctx, t, d, alt):
    if not alt:
        with cam(ctx, t, d, 1.0, 1.08):
            sky(ctx, t, 0.72)
            ground(ctx, 0.72, 880)
            dome_building(ctx, t, 520, 880, 0.8)
            building(ctx, t, 1300, 880, 360, 560, US, logo="brain", temp=0.72, seed=91)
            # a giant grabbing hand reaches from the dome towards the tower
            k = ease_in_out(clamp(t / d))
            x = 700 + 380 * k
            line(ctx, [(560, 520), (x, 480)], 34, INK)
            line(ctx, [(560, 520), (x, 480)], 24, hexc("D9A77F"))
            for j in range(4):
                line(ctx, [(x, 480), (x + 50, 440 + j * 22)], 14, hexc("D9A77F"))
    else:
        with cam(ctx, t, d, 1.15, 1.0, (960, 560)):
            room(ctx, t, 0.72)
            # a golden egg under a glass dome, a goose shadow walks away to the right (facing right)
            ellipse(ctx, 960, 640, 90, 120)
            fillstroke(ctx, GOLD, 7)
            glow(ctx, 960, 620, 200, GOLD, 0.25)
            CEO.draw(ctx, t, 1400, 900, facing=-1, action="point", look=(-1, 0))
            big_label(ctx, t, "GOLDEN EGGS", 960, 260, 100, GOLD, at=0.3)


@shot("d15a")
def d15a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (700, 560)):
        void(ctx, t, 0.72, col=hexc("1E2A46"))
        # a cheese-on-a-mousetrap style trap: an unlocked door labelled ESCAPE, a trap under it
        rrect(ctx, 520, 240, 300, 520, 14)
        fillstroke(ctx, hexc("8B5E3C"), 8)
        text(ctx, "EXIT", 670, 320, WHITE, align="center", face="Bebas Neue", size=70, bold=False)
        open_k = 0.5 + 0.5 * math.sin(t * 2)
        rrect(ctx, 520, 240, 300 * (1 - 0.4 * open_k), 520, 14)
        fillstroke(ctx, hexc("A9744B"), 6)
        rrect(ctx, 470, 780, 400, 40, 8)
        fillstroke(ctx, hexc("C9D3E6"), 6)
        for j in range(8):
            line(ctx, [(490 + j * 48, 780), (505 + j * 48, 750)], 5, ALARM)
        agent(ctx, t, 3, 1350, 560, 0.7, look=(-1, 0.3))
        RES.draw(ctx, t, 1700, 980, facing=-1, action="think", look=(-1, 0))


@shot("d17d")
def d17d(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.8, col=hexc("1A2238"))
        # a lit table in a dark room; at the edge, figures with blindfold-like bands stand outside the light
        glow(ctx, 960, 560, 420, GOLD, 0.22)
        rrect(ctx, 720, 560, 480, 30, 10)
        fillstroke(ctx, hexc("5A4632"), 6)
        POL.draw(ctx, t, 960, 900, facing=1, action="talk")
        for k, x in enumerate((260, 1660)):
            p = Person("politician", seed=300 + k, scale=0.8)
            p.draw(ctx, t, x, 960, facing=1 if x < 960 else -1, alpha=0.45, look=(1 if x < 960 else -1, 0))
        big_label(ctx, t, "ALLIES: IN THE DARK", 960, 180, 90, WHITE, at=0.4)


@shot("e2a")
def e2a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (1200, 560)):
        room(ctx, t, 0.88, window=False)
        # headphones on a desk, a sound wave, a spotlight lands on the spy
        rrect(ctx, 260, 640, 600, 30, 10)
        fillstroke(ctx, hexc("5A4632"), 6)
        pts = [(300 + k * 9, 560 + 50 * math.sin(k * 0.6 + t * 9) * math.sin(k * 0.05)) for k in range(60)]
        line(ctx, pts, 6, AI)
        glow(ctx, 1350, 520, 330, WHITE, 0.25 * clamp((t - 0.6) / 0.5))
        SPY.draw(ctx, t, 1350, 960, facing=-1, action="arms_up", fear=0.8)


@shot("e11a")
def e11a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.2, 1.0, (1300, 540)):
        void(ctx, t, 1.0, col=hexc("0F1626"))
        # a progress bar that could fill, stopping halfway on purpose; the eye glances sideways
        rrect(ctx, 360, 460, 1200, 90, 24)
        fillstroke(ctx, hexc("1E2A46"), 7)
        k = 0.45 + 0.03 * math.sin(t * 3)
        rrect(ctx, 370, 470, 1180 * k, 70, 20)
        rgba(ctx, GOLD)
        ctx.fill()
        text(ctx, "SAFETY RESEARCH", 960, 420, WHITE, align="center", face="Bebas Neue", size=70, bold=False)
        agent(ctx, t, 4, 1650, 820, 0.35, look=(-1, -0.5))


@shot("f11a")
def f11a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (960, 560)):
        room(ctx, t, 0.7, window=False)
        rrect(ctx, 560, 180, 800, 640, 20)
        fillstroke(ctx, WHITE, 8)
        text(ctx, "SAFETY TEST", 960, 280, INK, align="center", face="Bebas Neue", size=80, bold=False)
        for k in range(5):
            y = 360 + k * 85
            rrect(ctx, 640, y, 520, 16, 6)
            rgba(ctx, INK, 0.3)
            ctx.fill()
            if t > 0.25 + k * 0.3:
                line(ctx, [(1210, y + 8), (1230, y + 28), (1270, y - 12)], 10, hexc("2FA37B"))
        agent(ctx, t, 5, 1640, 420, 0.3)


@shot("g4a")
def g4a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.08) if not alt else cam(ctx, t, d, 1.15, 1.0, (960, 560)):
        sky(ctx, t, 0.55)
        ground(ctx, 0.55, 880)
        # three towers slide together into one (they move towards the centre)
        k = ease_in_out(clamp(t / (d * 0.8)))
        for j, col in enumerate((US, hexc("6E86B3"), hexc("8C9BB5"))):
            x0 = 260 + j * 520
            x = x0 + (760 - x0) * k
            building(ctx, t, x, 880, 380, 520 + 40 * j, col, logo="brain" if j == 0 else None, temp=0.55, seed=95 + j)
    big_label(ctx, t, "ONE PROJECT", 960, 200, 110, WHITE, at=d * 0.6)


@shot("g8a")
def g8a(ctx, t, d, alt):
    with cam(ctx, t, d, 1.0, 1.1) if not alt else cam(ctx, t, d, 1.2, 1.0, (960, 520)):
        sky(ctx, t, 0.75, stars=0.6)
        # a globe with one big flag-like band wrapping it, slowly turning
        circle(ctx, 960, 580, 300)
        fillstroke(ctx, hexc("2C4A8A"), 8)
        for k in range(5):
            x = 960 + 300 * math.sin(t * 0.6 + k * 1.2)
            ellipse(ctx, x, 480 + k * 50, 60, 30)
            rgba(ctx, hexc("3FA36B"), 0.8 if abs(x - 960) < 260 else 0)
            ctx.fill()
        ctx.save()
        ctx.translate(960, 580)
        ctx.rotate(-0.3)
        rrect(ctx, -340, -30, 680, 60, 20)
        fillstroke(ctx, US, 6, a=0.85)
        ctx.restore()
    big_label(ctx, t, "WORLD GOVERNMENT", 960, 980, 100, WHITE, at=0.5)
