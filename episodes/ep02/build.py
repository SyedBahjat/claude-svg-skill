"""Build Kumo & Taro - The Mood Weather Jar into one SVG.

    .venv/bin/python -m episodes.ep02.build
    node render.mjs episodes/ep02/episode.svg episodes/ep02/episode.mp4
"""
from __future__ import annotations

from pathlib import Path

from claudesvg import scenery as sc
from claudesvg import sound
from claudesvg.compose import Mixer, document, run_script, subtitles
from claudesvg.motion import Stage
from claudesvg.robots import FLAME_CSS

from . import scenes
from .script import NAMES, VOICES, script

HERE = Path(__file__).parent


def soundtrack(tl, m: dict, total: float) -> Mixer:
    mx = Mixer(total)
    for ln in tl.lines:
        mx.add("speech", ln.sig, ln.start)
    mx.add("music", sound.music(m["room"] - m["title"], 120, "bright"), m["title"], 0.5)
    mx.add("music", sound.music(m["street"] - m["room"], 84, "warm", calm=True), m["room"], 0.4)
    mx.add("music", sound.music(m["clear"] - m["street"], 104, "sneaky"), m["street"], 0.42)
    mx.add("music", sound.music(m["end"] - m["clear"], 118, "bright"), m["clear"], 0.5)
    mx.add("music", sound.music(m["fin"] - m["end"] + 1, 90, "warm", calm=True), m["end"], 0.45)
    mx.duck(tl.lines)
    mx.add("sound", sound.rain_bed(m["street"] - m["room"]), m["room"], 0.10)
    mx.add("sound", sound.rain_bed(m["clear"] + 1.2 - m["street"]), m["street"], 0.16)
    cues = [(m["drawer"], sound.drawer(), 0.5), (m["drawer"] + 0.6, sound.sparkle(), 0.35),
            (m["pico_out"] - 1.2, sound.boing(), 0.4), (m["jar"], sound.sparkle(), 0.4),
            (m["taro_sun"], sound.sparkle(), 0.45), (m["shield_pop"], sound.pop(), 0.6),
            (m["gonzo_in"], sound.whoosh(), 0.4), (m["grab"], sound.whoosh(0.4), 0.5),
            (m["storm"], sound.thunder(), 0.45), (m["zap"], sound.zap(), 0.5), (m["zap"], sound.thunder(1.5), 0.35),
            (m["clear"], sound.sparkle(), 0.4), (m["rainbow"], sound.cheer(2.5), 0.25),
            (m["flight"], sound.whoosh(1.2), 0.4), (m["end"], sound.boing(), 0.3)]
    cues += [(m["flight"] + 3 + i * 6.5, sound.bird(), 0.15) for i in range(3)]
    for at, sig, gain in cues:
        mx.add("sound", sig, at, gain)
    return mx


def build(out: Path = HERE / "episode.svg") -> Path:
    tl = run_script(script, VOICES, HERE / ".tts")
    total, m = tl.t, tl.marks
    stage = Stage(total)
    body = "\n".join([
        sc.defs(),
        scenes.title(stage, m, tl.lines), scenes.room(stage, m, tl.lines), scenes.street(stage, m, tl.lines),
        scenes.flight(stage, m, tl.lines), scenes.end_card(stage, m, tl.lines),
        sc.overlay(),
        subtitles(stage, tl.lines, NAMES, scenes.W, scenes.H - 30),
    ])
    stream = soundtrack(tl, m, total).stream()
    out.write_text(document(scenes.W, scenes.H, stage, body, stream, "Kumo & Taro - The Mood Weather Jar", FLAME_CSS))
    return out


if __name__ == "__main__":
    path = build()
    print(f"{path} {path.stat().st_size / 1e6:.1f} MB")
