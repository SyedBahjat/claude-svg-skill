"""Pip & Milo ep.1 staging on the shared rig.

Race: a 2600px-wide park scrolls under a camera that follows Milo. Brick runs
in the far lane, Milo in the near lane (no overlap). Each rewind plays the
runners backwards to the start of the attempt with a VHS overlay.
"""
from __future__ import annotations

from claudesvg import scenery as sc
from claudesvg.codelanguage import hanzi, ink, typeset
from claudesvg.compose import Line
from claudesvg.kids import INK, OUT, THIN
from claudesvg.motion import Stage, g
from claudesvg.rig import Actor

from . import cast
from .script import REWIND

W, H = 1280, 720
ROUNDED = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"
CHALK = "/System/Library/Fonts/Supplemental/ChalkboardSE.ttc"
FAR_LANE, NEAR_LANE = 600, 668
TRACK_W = 2600


def perform(actors: dict[str, Actor], lines: list[Line], t0: float, t1: float, gestures: bool = True) -> None:
    for ln in lines:
        if not (t0 <= ln.start < t1) or ln.who not in actors:
            continue
        sp = actors[ln.who]
        sp.speak(ln.start, ln.sig, ln.emotion, gesture=gestures)
        sx, _ = sp.where(ln.start)
        for n, a in actors.items():
            if n != ln.who:
                a.gaze(ln.start + 0.1, max(-1.0, min(1.0, (sx - a.where(ln.start)[0]) / 250)))


def scene(stage: Stage, t0: float, t1: float, inner: str) -> str:
    return g(inner, stage.show([(t0, t1)], "scene"))


# ---------------------------------------------------------------- title
def title(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["title"], m["room"]
    bg = f'<rect width="{W}" height="{H}" fill="#fbf3e2"/><circle cx="1080" cy="150" r="130" fill="#ffd9a0" opacity="0.7"/>'
    logo = ink(stage, "Pip & Milo", ROUNDED, 120, W / 2, 240, "#f08a24", begin=t0 + 0.3, dur=2.0, stroke=INK)
    cjk = hanzi(stage, "十秒倒带", 440, 280, 100, begin=t0 + 1.4, per_stroke=0.07, color=INK, uid="t1")
    sub = g(typeset("Episode 1  ·  The Ten-Second Do-Over", W / 2, 470, 38, INK, extra='font-weight="bold"'),
            stage.track("opacity", [(t0 + 2.6, "0"), (t0 + 3.2, "1")], "sub"))
    pip = Actor(stage, cast.pip(), "t_pip", 1400, 650, 1.0).emote(t0, "happy")
    pip.move(t0, t0 + 2.0, 1060, gait="glide").wave(t0 + 2.2, 1.4, side=-1)
    return scene(stage, t0, t1, bg + logo + cjk + sub + pip.render())


# ---------------------------------------------------------------- bedroom
def room(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["room"], m["park"]
    wake, rum, watch = m["wake"], m["rummage"], m["watch"]
    bg = sc.room("day", stage, floor_y=560)
    sleeper = g('<g transform="translate(150,445) rotate(-90)"><ellipse cx="0" cy="0" rx="40" ry="44" fill="#f6cfa6" '
                f'{OUT}/><path d="M-44,-6 L-54,-34 L-30,-28 L-22,-56 L-4,-34 L8,-60 L18,-36 L40,-50 L38,-24 L46,-6 Q20,-24 -44,-6 Z" '
                f'fill="#ef7d2d" {OUT}/><path d="M-20,4 Q-12,10 -4,4 M8,4 Q16,10 24,4" fill="none" {THIN}/></g>'
                '<text x="210" y="360" font-family="sans-serif" font-size="34" fill="#4e6fd6" font-weight="bold">z z z</text>',
                stage.show([(t0, wake)], "sleep"))
    milo = Actor(stage, cast.milo(), "r_milo", 260, 600, 1.0).emote(wake, "surprised")
    milo.hop(wake, 150, 0.7, dx=300).face(wake + 0.8, 1)
    milo_vis = stage.show([(wake, t1)], "milovis")
    pip = Actor(stage, cast.pip(), "r_pip", 880, 600, 1.0, facing=-1)
    pip.gesture(rum, rum + 2.4, 40, 40, 0.2)
    items = _rummage_items(stage, rum)
    watch_fx = _watch(stage, watch)
    milo.gesture(watch + 4.2, watch + 6.5, 6, 70, 0.3).emote(watch + 4.2, "happy")
    actors = {"milo": milo, "pip": pip}
    perform(actors, lines, wake, t1)
    return scene(stage, t0, t1, bg + sleeper + g(milo.render(), milo_vis) + pip.render() + items + watch_fx)


def _rummage_items(stage: Stage, t: float) -> str:
    duck = (f'<g><ellipse rx="26" ry="20" fill="#ffd23f" {THIN}/><circle cx="18" cy="-20" r="14" fill="#ffd23f" {THIN}/>'
            '<path d="M30,-20 L44,-16 L30,-12 Z" fill="#f08a24"/><circle cx="22" cy="-24" r="2.5" fill="#231a1f"/></g>')
    umb = (f'<g><path d="M-40,0 Q0,-50 40,0 Q30,-6 20,0 Q10,-6 0,0 Q-10,-6 -20,0 Q-30,-6 -40,0 Z" fill="#e84a3a" {THIN}/>'
           '<path d="M0,0 V40 Q0,50 -10,46" fill="none" stroke="#231a1f" stroke-width="4"/></g>')
    sock = (f'<g><path d="M-10,-30 H12 V14 Q12,26 -2,26 H-24 Q-34,26 -34,16 Q-34,6 -22,6 H-10 Z" fill="#fff" {THIN}/>'
            '<path d="M-10,-18 H12 M-10,-6 H12" stroke="#4e6fd6" stroke-width="6"/></g>')
    out = []
    for i, (art, lx) in enumerate([(duck, 1060), (umb, 720), (sock, 1150)]):
        s = t + 0.2 + i * 0.8
        mv = stage.translate([(0, 880, 520), (s, 880, 520), (s + 0.35, (880 + lx) / 2, 330), (s + 0.7, lx, 600)], "item")
        spin = stage.rotate([(s, 0), (s + 0.7, 360 if i % 2 else -360)], "spin", ease="linear")
        out.append(g(g(g(art, spin), mv), stage.show([(s, 1e9)], "itemvis")))
    return "".join(out)


def _watch(stage: Stage, t: float) -> str:
    rays = "".join(f'<line x1="0" y1="-50" x2="0" y2="-80" transform="rotate({a})" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/>'
                   for a in range(0, 360, 30))
    spin = stage.loop("transform", [(0, "rotate(0deg)"), (1, "rotate(360deg)")], 4, "rays", ease="linear")
    art = (g(rays, spin) + f'<rect x="-14" y="-60" width="28" height="120" rx="10" fill="#4e6fd6" {THIN}/>'
           f'<circle r="34" fill="#ffd23f" {OUT}/><circle r="24" fill="#6ff0ff" {THIN}/>'
           '<path d="M8,-10 L-6,0 L8,10 Z M-2,-10 L-16,0 L-2,10 Z" fill="#231a1f"/>')
    mv = stage.translate([(t, 880, 420), (t + 0.5, 880, 300), (t + 3.6, 880, 300), (t + 4.2, 600, 470)], "watch")
    vis = stage.track("opacity", [(t, "0"), (t + 0.3, "1"), (t + 3.9, "1"), (t + 4.2, "0")], "watchvis")
    return g(g(art, mv), vis)


# ---------------------------------------------------------------- park + race
def _park_bg(stage: Stage) -> str:
    sky = sc.sky("day", TRACK_W) + sc.clouds(stage, [(300, 110, 1), (900, 80, 0.8), (1500, 140, 0.9), (2200, 100, 1.1)], 60)
    hills = ('<path d="M0,430 Q400,330 800,420 T1600,400 T2600,410 V720 H0 Z" fill="#8fd18b"/>'
             '<path d="M0,480 Q600,420 1200,470 T2600,460 V720 H0 Z" fill="#6cbf6a"/>')
    trees = "".join(sc.tree(x, 520, 0.9) for x in range(120, TRACK_W, 340))
    flag = "".join(f'<rect x="{5 + c * 18}" y="{-260 + r * 14}" width="18" height="14" fill="{INK}"/>'
                   for r in range(4) for c in range(5) if (r + c) % 2)
    track = (f'<rect x="0" y="{FAR_LANE - 40}" width="{TRACK_W}" height="{NEAR_LANE - FAR_LANE + 70}" fill="#d9754a"/>'
             f'<path d="M0,{(FAR_LANE + NEAR_LANE) / 2 - 8} H{TRACK_W}" stroke="#fff" stroke-width="4" stroke-dasharray="40 24"/>'
             f'<rect x="300" y="{FAR_LANE - 40}" width="10" height="{NEAR_LANE - FAR_LANE + 70}" fill="#fff"/>'
             f'<g transform="translate(2300,{NEAR_LANE + 30})"><rect x="-5" y="-260" width="10" height="260" fill="{INK}"/>'
             f'<rect x="5" y="-260" width="90" height="56" fill="#fff" {THIN}/>{flag}</g>')
    puddle = f'<ellipse cx="760" cy="{NEAR_LANE - 4}" rx="70" ry="13" fill="#4a9fd8" {THIN}/>'
    grass = f'<rect y="{NEAR_LANE + 30}" width="{TRACK_W}" height="80" fill="#5fb35d"/>'
    return sky + hills + trees + track + puddle + grass


def _race(m: dict, milo: Actor, brick: Actor, hana: Actor, theo: Actor) -> None:
    t0 = m["park"]
    r1, tr1, rw1 = m["run1"], m["trip1"], m["rewind1"]
    s2, cards, rw2 = rw1 + REWIND, m["cards"], m["rewind2"]
    s3, snap, rw3 = rw2 + REWIND, m["snap1"], m["rewind3"]
    helpt, fin = m["help"], m["finish"]
    line_x = 370
    milo.move(t0 + 0.4, t0 + 1.4, line_x)
    brick.move(t0 + 0.3, t0 + 1.4, line_x + 150)
    # attempt 1: run, trip in the puddle; rewind back to the line
    milo.move(r1, tr1 - 0.1, 700, gait="run").fall(tr1 - 0.1, 1)
    brick.move(r1, rw1, 1150, gait="run")
    milo.get_up(rw1 + 0.2, 0.4).move(rw1 + 0.2, rw1 + REWIND - 0.1, line_x).face(rw1 + REWIND, 1)
    brick.move(rw1 + 0.2, rw1 + REWIND - 0.1, line_x + 150).face(rw1 + REWIND, 1)
    # attempt 2: hop the puddle, slip on Theo's cards; rewind
    milo.move(s2, s2 + 1.0, 680, gait="run").hop(s2 + 1.0, 90, 0.5, dx=160).move(s2 + 1.5, cards + 0.3, 1060, gait="run")
    milo.fall(cards + 0.3, -1)
    brick.move(s2, rw2, 1200, gait="run")
    milo.get_up(rw2 + 0.2, 0.4).move(rw2 + 0.2, rw2 + REWIND - 0.1, 900).face(rw2 + REWIND, 1)
    brick.move(rw2 + 0.2, rw2 + REWIND - 0.1, 1060).face(rw2 + REWIND, 1)
    # attempt 3: jump the cards, take the lead, the kite snaps; rewind
    milo.move(s3, s3 + 0.5, 1000, gait="run").hop(s3 + 0.5, 100, 0.5, dx=170).move(s3 + 1.0, snap, 1760, gait="run")
    brick.move(s3, snap, 1700, gait="run")
    milo.move(snap, snap + 1.6, 1770).face(snap + 1.6, 1)
    brick.move(snap, rw3, 2050, gait="run")
    milo.move(rw3 + 0.1, rw3 + REWIND - 0.1, 1700)
    brick.move(rw3 + 0.1, rw3 + REWIND - 0.1, 1560).face(rw3 + REWIND, 1)
    # Milo chooses Hana's kite over the win
    milo.move(helpt, helpt + 1.2, 1790, gait="run").gesture(helpt + 1.2, helpt + 3.5, 150, 150, 0.2)
    brick.move(helpt, fin - 0.2, 2360, gait="run").cheer(fin, 1.6).face(fin + 2.0, -1)
    hana.gesture(t0, snap, 6, 150, 0.01).emote(snap, "sad").gesture(helpt + 1.2, helpt + 3.5, 150, 150, 0.2)
    hana.emote(m["catch"], "happy")
    theo.cheer(r1 - 0.4, 0.8).emote(cards, "surprised")


def park(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["park"], m["sunset"]
    rw1, rw2, rw3 = m["rewind1"], m["rewind2"], m["rewind3"]
    milo = Actor(stage, cast.milo(), "p_milo", 220, NEAR_LANE, 0.95)
    brick = Actor(stage, cast.brick(), "p_brick", 420, FAR_LANE, 0.85)
    theo = Actor(stage, cast.theo(), "p_theo", 200, NEAR_LANE + 24, 0.9)
    hana = Actor(stage, cast.hana(), "p_hana", 1920, NEAR_LANE + 30, 0.95, facing=-1)
    pip = Actor(stage, cast.pip(), "p_pip", 240, 420, 0.7)
    theo.attach(f'<line x1="0" y1="0" x2="0" y2="-110" stroke="{INK}" stroke-width="4"/>'
                f'<path d="M0,-110 L46,-98 L0,-82 Z" fill="#ffd23f" {THIN}/>', 60, -60)
    _race(m, milo, brick, hana, theo)
    for t in [t0 + i * 0.5 for i in range(int((t1 - t0) / 0.5) + 1)]:
        x, _ = milo.where(t)
        pip.pos.append((t, x - 170, 410 + (14 if int(t * 2) % 2 else -6)))
    cam_keys = []
    for t in [t0 + i * 0.25 for i in range(int((t1 - t0) / 0.25) + 1)]:
        x, _ = milo.where(t)
        cam_keys.append((t, -max(0.0, min(TRACK_W - W, x - 480)), 0))
    cam = stage.translate(cam_keys, "cam")
    cards = m["cards"]
    cards_svg = "".join(
        g(g(f'<rect x="-11" y="-7" width="22" height="14" rx="2" transform="rotate({(i * 47) % 90 - 45})" '
            f'fill="{["#fff", "#ffd23f", "#6ff0ff"][i % 3]}" {THIN}/>',
            stage.translate([(cards - 0.8, 1000, 560), (cards - 0.2 + i * 0.05, 1000 + i * 22, NEAR_LANE - 8)], "card")),
          stage.show([(cards - 0.8, t1)], "cardvis")) for i in range(8))
    kite = _kite(stage, m["snap1"], rw3, m["help"], m["catch"])
    actors = {"milo": milo, "brick": brick, "theo": theo, "hana": hana, "pip": pip}
    perform(actors, lines, t0, t1, gestures=False)
    world = (_park_bg(stage) + theo.render() + brick.render() + cards_svg + hana.render() + kite
             + milo.render() + pip.render())
    fx = "".join(_rewind_fx(stage, t, i + 1) for i, t in enumerate((rw1, rw2, rw3)))
    return scene(stage, t0, t1, g(world, cam) + fx)


def _kite(stage: Stage, snap: float, rw3: float, helpt: float, catch: float) -> str:
    keys = [(0, 1970, 260), (snap, 1970, 260), (snap + 2.4, 2370, 40), (rw3, 2370, 40), (rw3 + REWIND, 1970, 260),
            (helpt + 1.2, 1900, 330), (catch, 1890, 360)]
    art = ('<path d="M0,-50 L36,0 L0,60 L-36,0 Z" fill="#e84a3a" stroke="#231a1f" stroke-width="3"/>'
           '<path d="M0,-50 V60 M-36,0 H36" stroke="#231a1f" stroke-width="2"/>'
           '<path d="M0,60 Q-14,80 0,100 Q14,120 0,140" fill="none" stroke="#231a1f" stroke-width="2"/>')
    sway = stage.loop("transform", [(0, "rotate(-8deg)"), (0.5, "rotate(8deg)"), (1, "rotate(-8deg)")], 1.4, "kite")
    string = g(f'<path d="M1860,560 L1970,320" stroke="{INK}" stroke-width="2"/>',
               stage.show([(0, snap), (rw3 + REWIND, 1e9)], "string"))
    return string + g(g(art, sway), stage.translate(keys, "kitepos"))


def _rewind_fx(stage: Stage, t: float, n: int) -> str:
    roll = stage.loop("transform", [(0, "translateY(0px)"), (1, "translateY(8px)")], 0.12, "roll", ease="linear")
    scan = "".join(f'<rect y="{y}" width="{W}" height="3" fill="#fff" opacity="0.2"/>' for y in range(-8, H + 8, 8))
    label = typeset(f"◀◀  REWIND  {n}/3", W - 60, 80, 48, "#fff", family="'Arial Rounded MT Bold', sans-serif",
                    anchor="end", extra='stroke="#1b2a6b" stroke-width="6" paint-order="stroke"')
    return g(f'<rect width="{W}" height="{H}" fill="#3a5bff" opacity="0.28"/>' + g(scan, roll) + label,
             stage.show([(t, t + REWIND)], "vhs"))


# ---------------------------------------------------------------- sunset
def sunset(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["sunset"], m["end"]
    bg = (f'<rect width="{W}" height="{H}" fill="url(#sky-dusk3)"/>' + sc.sun(900, 400, 90)
          + f'<g transform="translate(0,120)">{sc.hill_town(21, W, "dusk", lit=True)}</g>'
          + '<path d="M0,610 Q400,520 800,570 T1280,580 V720 H0 Z" fill="#3a2f55"/>')
    milo = Actor(stage, cast.milo(), "u_milo", 520, 640, 1.0).emote(t0, "happy")
    pip = Actor(stage, cast.pip(), "u_pip", 760, 600, 1.0, facing=-1)
    perform({"milo": milo, "pip": pip}, lines, t0, t1)
    push = stage.track("transform", [(t0, "translate(0px,0px) scale(1)"), (t1, "translate(-60px,-40px) scale(1.08)")], "push")
    return scene(stage, t0, t1, g(bg + milo.render() + pip.render(), push))


# ---------------------------------------------------------------- end card
def end_card(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["end"], m["fin"] + 0.05
    up = stage.loop("transform", [(0, "translateY(0px)"), (1, "translateY(-300px)")], 1.3, "up", ease="linear")
    drops = "".join(f'<path d="M{x},{500 + (x * 37) % 120} q-6,10 0,16 q6,-6 0,-16 Z" fill="#6ff0ff"/>' for x in range(560, 740, 22))
    umb = ('<g transform="translate(650,470)"><path d="M-110,0 Q0,-120 110,0 Q80,-14 55,0 Q28,-14 0,0 Q-28,-14 -55,0 Q-80,-14 -110,0 Z" '
           'fill="#e84a3a" stroke="#fff" stroke-width="4"/><path d="M0,0 V110 Q0,130 -20,122" fill="none" stroke="#fff" stroke-width="6"/></g>')
    text = ink(stage, "Next time...", CHALK, 64, W / 2, 140, "#ffd23f", begin=t0 + 0.2, dur=1.4, stroke="#fff", font_number=2)
    sub = typeset("The Umbrella That Rains Upward!", W / 2, 640, 44, "#fff", family="'Chalkboard SE', sans-serif", extra='font-weight="bold"')
    return scene(stage, t0, t1, f'<rect width="{W}" height="{H}" fill="#1f2a4a"/>' + g(drops, up) + umb + text + sub)
