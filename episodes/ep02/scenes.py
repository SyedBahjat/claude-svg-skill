"""Staging for The Mood Weather Jar. Each scene builds its own actors and props."""
from __future__ import annotations

from claudesvg import scenery as sc
from claudesvg.codelanguage import hanzi, ink, typeset
from claudesvg.compose import Line
from claudesvg.kids import INK, OUT, THIN
from claudesvg.motion import Stage, g
from claudesvg.rig import Actor

from . import cast, props

W, H = 1280, 720
FLOOR = 640
ROUNDED = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"
CHALK = "/System/Library/Fonts/Supplemental/ChalkboardSE.ttc"


def perform(actors: dict[str, Actor], lines: list[Line], t0: float, t1: float) -> None:
    """Speakers lip-sync and gesture; everyone else looks at whoever is talking."""
    for ln in lines:
        if not (t0 <= ln.start < t1) or ln.who not in actors:
            continue
        sp = actors[ln.who]
        sp.speak(ln.start, ln.sig, ln.emotion)
        sx, _ = sp.where(ln.start)
        for name, a in actors.items():
            if name == ln.who:
                continue
            ax, _ = a.where(ln.start)
            a.gaze(ln.start + 0.1, max(-1.0, min(1.0, (sx - ax) / 250)))
        others = [a for n, a in actors.items() if n != ln.who]
        if others:
            nearest = min(others, key=lambda a: abs(a.where(ln.start)[0] - sx))
            sp.gaze(ln.start, max(-1.0, min(1.0, (nearest.where(ln.start)[0] - sx) / 250)))


def scene(stage: Stage, t0: float, t1: float, inner: str) -> str:
    return g(inner, stage.show([(t0, t1)], "scene"))


# ---------------------------------------------------------------- title
def title(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["title"], m["room"]
    bg = (f'<rect width="{W}" height="{H}" fill="#fff6e4"/>'
          f'<circle cx="1050" cy="160" r="150" fill="#ffe1a8"/><circle cx="210" cy="560" r="120" fill="#d8f3ea"/>')
    logo = ink(stage, "Kumo & Taro", ROUNDED, 116, W / 2, 230, "#2bb39a", begin=t0 + 0.2, dur=1.8, stroke=INK)
    cjk = hanzi(stage, "心情天气", 432, 270, 104, begin=t0 + 1.2, per_stroke=0.06, color=INK, uid="ttl")
    sub = g(typeset("The Mood Weather Jar", W / 2, 470, 44, INK, family="'Chalkboard SE', sans-serif", extra='font-weight="bold"'),
            stage.track("opacity", [(t0 + 2.4, "0"), (t0 + 3.0, "1")], "sub"))
    kumo = Actor(stage, cast.kumo(), "t_kumo", 1400, 660, 0.9)
    kumo.move(t0, t0 + 1.6, 1080, gait="glide").emote(t0 + 1.6, "happy").wave(t0 + 1.8, 1.6, side=-1)
    pico = Actor(stage, cast.pico(), "t_pico", -120, 660, 0.55)
    pico.move(t0 + 0.6, t0 + 2.0, 180, gait="glide").emote(t0 + 2.0, "happy")
    return scene(stage, t0, t1, bg + logo + cjk + sub + kumo.render() + pico.render())


# ---------------------------------------------------------------- room
def room(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["room"], m["street"]
    bg = sc.room("rain", stage, weather="rain", floor_y=560)
    taro = Actor(stage, cast.taro(), "r_taro", 600, FLOOR, 1.05).emote(t0, "sad").gaze(t0, -0.2, -0.6)
    kumo = Actor(stage, cast.kumo(), "r_kumo", 930, 610, 1.0, facing=-1)
    pico = Actor(stage, cast.pico(), "r_pico", 930, 560, 0.55)
    taro.move(t0 + 0.2, t0 + 1.2, 560, gait="tiptoe")
    # drawer: Kumo rummages, sparkle, Pico pops out and lands on the desk side
    kumo.gesture(m["drawer"], m["drawer"] + 1.4, 30, 30, 0.2)
    pico.hop(m["pico_out"] - 1.2, 160, 0.7, dx=150)
    pico_vis = [(m["pico_out"] - 1.2, t1)]
    # jar: rises out of the drawer, floats to Taro's hands
    jar_pos = stage.translate([(0, 930, 520), (m["jar"], 930, 520), (m["jar"] + 0.6, 930, 380),
                               (m["jar"] + 2.4, 930, 380), (m["jar"] + 3.2, 640, 470), (t1, 640, 470)], "jar")
    jar = g(g(props.jar(stage), jar_pos), stage.show([(m["jar"], t1)], "jarvis"))
    taro.gesture(m["jar"] + 3.0, t1, 40, 40, 0.3)
    taro.emote(m["taro_sun"], "happy").cheer(m["taro_sun"] + 0.6, 1.5)
    sun_pop = stage.scale([(m["taro_sun"], 0.01, 0.01), (m["taro_sun"] + 0.5, 1, 1)], "sunpop", ease="cubic-bezier(.3,1.6,.6,1)")
    taro.attach(g(sc.personal_cloud(stage, "sun"), sun_pop), 0, -360, [(m["taro_sun"], t1)])
    sparkle = g(''.join(f'<path d="M0,-18 L4,-4 L18,0 L4,4 L0,18 L-4,4 L-18,0 L-4,-4 Z" fill="#fff6a8" {THIN} transform="translate({x},{y})"/>'
                        for x, y in ((880, 470), (990, 440), (940, 400))),
                stage.show([(m["drawer"] + 0.6, m["drawer"] + 1.8), (m["jar"], m["jar"] + 1.0)], "spark"))
    snow_pop = stage.scale([(m["pico_snow"], 0.01, 0.01), (m["pico_snow"] + 0.4, 1, 1)], "snowpop", ease="cubic-bezier(.3,1.6,.6,1)")
    pico.attach(g(f'<g transform="scale(2.4)">{sc.personal_cloud(stage, "snow")}</g>', snow_pop), 0, -300, [(m["pico_snow"], m["snow_end"])])
    pico.emote(m["pico_snow"], "surprised").hop(m["pico_snow"] + 0.2, 40, 0.35).emote(m["snow_end"], "happy")
    actors = {"taro": taro, "kumo": kumo, "pico": pico}
    perform(actors, lines, t0, t1)
    pico_svg = g(pico.render(), stage.show(pico_vis, "picovis"))
    return scene(stage, t0, t1, bg + kumo.render() + pico_svg + taro.render() + sparkle + jar)


# ---------------------------------------------------------------- street
def street(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["street"], m["flight"]
    clear, rb = m["clear"], m["rainbow"]
    day = g(sc.sky("day") + sc.sun(1080, 130, 60), stage.track("opacity", [(clear + 0.3, "0"), (clear + 2.2, "1")], "dayfade"))
    town_rain = sc.hill_town(11, W, "rain")
    town_day = g(sc.hill_town(11, W, "day"), stage.track("opacity", [(clear + 0.3, "0"), (clear + 2.2, "1")], "towndayfade"))
    bow = g(sc.rainbow(640, 470, 420, 20), stage.track("opacity", [(rb - 0.4, "0"), (rb + 1.2, "0.9")], "bow"))
    weather = g(sc.rain(stage, W, H, 120, seed=3), stage.track("opacity", [(clear, "1"), (clear + 1.2, "0")], "rainfade"))
    ground = sc.street(W, 600, "rain")
    ground_day = g(sc.street(W, 600, "day"), stage.track("opacity", [(clear + 0.3, "0"), (clear + 2.2, "1")], "streetday"))
    bg = sc.sky("rain") + day + sc.clouds(stage, [(200, 90, 1.1), (700, 60, 0.9), (1100, 120, 1.0)], 50, "#c9d2dd") \
        + town_rain + town_day + bow + sc.power_lines(W, 250) + ground + ground_day

    taro = Actor(stage, cast.taro(), "s_taro", -120, FLOOR, 1.0).emote(t0, "happy")
    kumo = Actor(stage, cast.kumo(), "s_kumo", -300, 600, 0.95)
    pico = Actor(stage, cast.pico(), "s_pico", -380, 480, 0.5)
    mei = Actor(stage, cast.mei(), "s_mei", 860, FLOOR, 1.0).face(t0, -1)
    kenji = Actor(stage, cast.kenji(), "s_kenji", 1420, FLOOR, 1.0)
    gonzo = Actor(stage, cast.gonzo(), "s_gonzo", -200, FLOOR, 1.05)

    taro.move(t0 + 0.2, m["walk_in"] + 2.2, 610)
    kumo.move(t0 + 0.4, m["walk_in"] + 2.4, 190, gait="glide")
    pico.move(t0 + 0.5, m["walk_in"] + 2.5, 70, gait="glide")
    mei.emote(m["walk_in"], "surprised")
    mei.attach(props.umbrella(), 30, -300, [(t0, clear + 1.5)], behind=False)
    mei.gesture(t0, clear + 1.5, 6, 70, 0.01)
    taro.attach(sc.personal_cloud(stage, "sun"), 0, -360, [(t0, m["grab"])])
    taro.attach(props.jar(stage), 52, -110, [(t0, m["grab"])])

    kenji.move(m["kenji_in"], m["kenji_in"] + 1.6, 1060).face(m["kenji_in"] + 1.7, -1).emote(m["kenji_in"], "smug")
    kenji.attach(props.bubble(stage), 0, 0, [(m["kenji_in"], m["shield_pop"])])
    kenji.attach(props.pop_burst(), 0, 0, [(m["shield_pop"], m["shield_pop"] + 0.3)])
    kenji.emote(m["shield_pop"] + 0.3, "sad").hop(m["shield_pop"], 30, 0.35)

    gonzo.move(m["gonzo_in"], m["gonzo_in"] + 1.4, 390, gait="run").emote(m["gonzo_in"], "angry")
    gonzo.move(m["grab"], m["grab"] + 0.6, 500, gait="run").gesture(m["grab"] + 0.3, m["clear"] + 1.0, 6, 60, 0.2)
    gonzo.move(m["grab"] + 0.8, m["storm"] + 0.8, 390, gait="walk")
    taro.emote(m["grab"], "surprised").hop(m["grab"] + 0.2, 40, 0.4)
    gonzo.attach(props.jar(stage), 56, -112, [(m["grab"] + 0.6, t1)])
    gonzo.attach(f'<g transform="scale(1.7)">{sc.personal_cloud(stage, "storm")}</g>', 0, -330, [(m["storm"], m["gonzo_rain"])])
    gonzo.attach(f'<g transform="scale(1.7)">{sc.personal_cloud(stage, "rain")}</g>', 0, -330, [(m["gonzo_rain"], clear)])
    sun_pop = stage.scale([(clear, 0.01, 0.01), (clear + 0.6, 1, 1)], "gsun", ease="cubic-bezier(.3,1.6,.6,1)")
    gonzo.attach(g(sc.personal_cloud(stage, "sun"), sun_pop), 0, -400, [(clear, t1)])
    gonzo.hop(m["zap"], 50, 0.4).emote(m["zap"] + 0.4, "angry")
    zap_flash = g(f'<rect width="{W}" height="{H}" fill="#fff"/>', stage.show([(m["zap"], m["zap"] + 0.08), (m["zap"] + 0.16, m["zap"] + 0.22)], "flash"))
    gonzo.emote(m["gonzo_rain"] + 0.5, "sad")

    for a in (taro, mei, kenji, gonzo):
        a.cheer(rb + 0.4, 1.8)
    kumo.wave(rb + 0.5, 1.6)
    actors = {"taro": taro, "kumo": kumo, "pico": pico, "mei": mei, "kenji": kenji, "gonzo": gonzo}
    perform(actors, lines, t0, t1)
    shake = stage.translate([(m["zap"] - 0.01, 0, 0), (m["zap"] + 0.06, 8, -4), (m["zap"] + 0.12, -8, 3),
                             (m["zap"] + 0.18, 5, 2), (m["zap"] + 0.26, 0, 0)], "shake")
    cast_svg = "".join(a.render() for a in (kumo, pico, gonzo, taro, mei, kenji))
    return scene(stage, t0, t1, g(bg + cast_svg + weather, shake) + zap_flash)


# ---------------------------------------------------------------- flight
def flight(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["flight"], m["end"]
    width = 3200
    pan = stage.translate([(t0, 0, 0), (t1, -(width - W), 0)], "pan")
    far_pan = stage.translate([(t0, 0, 0), (t1, -(width - W) * 0.35, 0)], "farpan")
    lit = next((ln.start for ln in lines if ln.who == "mei" and "lantern" in ln.text.lower()), t0 + 10)
    lanterns = "".join(props.lantern(200 + i * 150, 390 + (i % 3) * 18, ["#e5483b", "#ff9f43", "#ffd23f"][i % 3], stage, lit, i)
                       for i in range(int(width / 150)))
    town = g(f'<g transform="translate(0,140)">{sc.hill_town(5, width, "dusk", lit=True)}</g>' + lanterns, pan)
    bg = (f'<rect width="{W}" height="{H}" fill="url(#sky-dusk3)"/>' + sc.sun(980, 380, 80)
          + g(sc.clouds(stage, [(300, 140, 1.2), (900, 90, 1.0), (1500, 160, 1.3), (2100, 100, 1.1)], 40, "#ffd9e6"), far_pan) + town)
    crew = [("kumo", cast.kumo(), 640, 300, 0.85, 0.0), ("taro", cast.taro(), 450, 360, 0.75, 0.4),
            ("mei", cast.mei(), 830, 370, 0.75, 0.8), ("gonzo", cast.gonzo(), 270, 450, 0.75, 1.2),
            ("kenji", cast.kenji(), 1010, 460, 0.72, 1.6), ("pico", cast.pico(), 780, 230, 0.5, 2.0)]
    actors = {}
    for name, parts, x, y, s, ph in crew:
        a = Actor(stage, parts, f"f_{name}", x, y, s)
        path = []
        t = t0
        i = 0
        while t <= t1:
            path.append((t, x + (14 if i % 2 else -14), y + (12 if (i + int(ph * 2)) % 2 else -12)))
            t += 1.6
            i += 1
        if name in ("kumo", "pico"):
            a.pos += path
        else:
            a.fly(t0, t1, path)
            a.attach(props.hopper(stage, ph), 0, 6, None, behind=True)
        a.emote(t0, "happy")
        actors[name] = a
    actors["kenji"].emote(t0, "surprised")
    perform(actors, lines, t0, t1)
    for n, a in actors.items():
        if n not in ("kumo", "pico"):
            a.busy = [(t0, t1)]
    zoom_at = next((ln.start for ln in lines if ln.who == "kumo" and ln.text.startswith("You know")), t1 - 6)
    cam = stage.track("transform", [(zoom_at - 0.1, "translate(0px,0px) scale(1)"), (zoom_at + 2.0, "translate(-320px,-150px) scale(1.5)"),
                                    (t1 - 0.5, "translate(-320px,-150px) scale(1.5)"), (t1, "translate(0px,0px) scale(1)")],
                      "cam", ease="ease-in-out")
    order = ["gonzo", "kenji", "taro", "mei", "kumo", "pico"]
    return scene(stage, t0, t1, bg + g("".join(actors[n].render() for n in order), cam))


# ---------------------------------------------------------------- end card
def end_card(stage: Stage, m: dict, lines: list[Line]) -> str:
    t0, t1 = m["end"], m["fin"] + 0.05
    bg = f'<rect width="{W}" height="{H}" fill="url(#sky-night)"/>'
    stars = "".join(f'<circle cx="{(i * 197) % W}" cy="{(i * 89) % 360 + 20}" r="{1.5 + i % 3}" fill="#fff" opacity="0.8"/>' for i in range(40))
    up = stage.loop("transform", [(0, "translateY(0px)"), (1, "translateY(-260px)")], 1.2, "uprain", ease="linear")
    drops = "".join(f'<path d="M{x},{520 + (x * 37) % 120} q-5,-10 0,-16 q5,6 0,16 Z" fill="#7ff6e6"/>' for x in range(560, 740, 22))
    umb = (f'<g transform="translate(650,470) rotate(180)">{props.umbrella("#2bb39a")}</g>')
    text = ink(stage, "Next time...", CHALK, 70, W / 2, 150, "#ffd23f", begin=t0 + 0.2, dur=1.4, stroke="#fff", font_number=2)
    sub = typeset("Kumo's Upside-Down Umbrella!", W / 2, 640, 46, "#fff", family="'Chalkboard SE', sans-serif", extra='font-weight="bold"')
    kumo = Actor(stage, cast.kumo(), "e_kumo", 960, 560, 0.7).emote(t0, "happy")
    kumo.wave(t0 + 0.8, 1.8, side=-1)
    return scene(stage, t0, t1, bg + stars + g(drops, up) + umb + text + sub + kumo.render())
