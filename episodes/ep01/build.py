"""Build Pip & Milo ep.1 (The Ten-Second Do-Over) into one SVG.

    .venv/bin/python -m episodes.ep01.build
    node render.mjs episodes/ep01/episode.svg episodes/ep01/episode.mp4
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from claudesvg import scenery as sc
from claudesvg import sound
from claudesvg.compose import Mixer, document, run_script, subtitles
from claudesvg.motion import Stage
from claudesvg.robots import FLAME_CSS

from . import scenes
from .script import NAMES, REWIND, VOICES, script

HERE = Path(__file__).parent


def soundtrack(tl, m: dict, total: float) -> Mixer:
    mx = Mixer(total)
    for ln in tl.lines:
        mx.add("speech", ln.sig, ln.start)
    mx.add("music", sound.music(m["sunset"] - m["title"], 112, "bright"), m["title"], 0.5)
    mx.add("music", sound.music(total - m["sunset"] + 1, 76, "warm", calm=True), m["sunset"], 0.45)
    music = mx.tracks["music"]
    for t in (m["rewind1"], m["rewind2"], m["rewind3"]):
        a, b = int(t * 32000), int((t + REWIND) * 32000)
        music[a:b] *= np.linspace(0.15, 0.15, b - a)
    mx.duck(tl.lines)
    cues = [(m["room"], sound.alarm(), 0.35), (m["wake"], sound.boing(), 0.4), (m["watch"], sound.sparkle(), 0.45),
            (m["run1"] - 0.6, sound.whistle(), 0.35), (m["trip1"] - 0.1, sound.splash(), 0.55),
            (m["trip1"], sound.thud(), 0.4), (m["cards"], sound.boing(), 0.35), (m["cards"] + 0.3, sound.thud(), 0.4),
            (m["snap1"], sound.snap(), 0.6), (m["finish"] - 0.3, sound.cheer(), 0.35)]
    cues += [(m["rummage"] + 0.2 + i * 0.8, sound.pop(), 0.4) for i in range(3)]
    cues += [(t, sound.rewind(REWIND), 0.4) for t in (m["rewind1"], m["rewind2"], m["rewind3"])]
    cues += [(t, sound.bird(), 0.15) for t in np.arange(m["park"] + 0.5, m["sunset"], 7.3)]
    for at, sig, gain in cues:
        mx.add("sound", sig, at, gain)
    return mx


def build(out: Path = HERE / "episode.svg") -> Path:
    tl = run_script(script, VOICES, HERE / ".tts")
    total, m = tl.t, tl.marks
    stage = Stage(total)
    body = "\n".join([
        sc.defs(),
        scenes.title(stage, m, tl.lines), scenes.room(stage, m, tl.lines), scenes.park(stage, m, tl.lines),
        scenes.sunset(stage, m, tl.lines), scenes.end_card(stage, m, tl.lines),
        sc.overlay(),
        subtitles(stage, tl.lines, NAMES, scenes.W, scenes.H - 30),
    ])
    stream = soundtrack(tl, m, total).stream()
    out.write_text(document(scenes.W, scenes.H, stage, body, stream, "Pip & Milo - The Ten-Second Do-Over", FLAME_CSS))
    return out


if __name__ == "__main__":
    path = build()
    print(f"{path} {path.stat().st_size / 1e6:.1f} MB")
