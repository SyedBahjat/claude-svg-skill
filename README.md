<div align="center">

# claude-svg

### Animated cartoons with real voices, written as code in a single SVG file

**A Claude Code skill and Python toolkit for animated SVG with sound, text-to-speech voices,
lip-sync, character animation, calligraphy and MP4 export. It's an open-source implementation of
the Qwen-SVG CodeImage / CodeVideo / CodeLanguage / CodeAudio idea.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![SVG](https://img.shields.io/badge/output-one%20SVG%20file-orange)
![Claude Code Skill](https://img.shields.io/badge/Claude%20Code-skill-8A2BE2)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)

<img src="docs/media/rainbow.gif" width="49%" alt="Kumo and friends under a rainbow, animated SVG cartoon"/> <img src="docs/media/rewind.gif" width="49%" alt="Pip and Milo rewind scene, animated SVG cartoon"/>

<img src="docs/media/flight.gif" width="49%" alt="Characters flying over a lantern town at dusk"/> <img src="docs/media/storm.gif" width="49%" alt="A personal thunderstorm over Gonzo's head"/>

⭐ **If this is useful to you, please star the repo.** It helps other people find it.

</div>

---

## What it does

claude-svg turns a short script into a **complete 2-minute cartoon episode**. The result is **one self-contained `.svg` file**
that holds everything as code:

| | Modality | How it is stored in the SVG |
|---|---|---|
| 🎨 | **CodeImage**: characters, sets, props | `<g>` groups, `<path>`, gradients, patterns, clip-path cel shading |
| 🎬 | **CodeVideo**: animation, camera, lip-sync | CSS `@keyframes` on one shared timeline, `steps()` for mouth shapes and poses, pivot groups for joints |
| ✍️ | **CodeLanguage**: titles, subtitles, calligraphy | `<text>`, glyph-outline handwriting, Chinese stroke-order calligraphy |
| 🔊 | **CodeAudio**: voices, music, sound effects | `<audio>` made of MDCT `<cosine>` coefficients (C-DCT, q9) plus noise-band envelopes, decoded in the browser by a tiny JS decoder |

Open the SVG in a browser and click play. Animation and audio stay in sync from a single file, with no video
codec and no external assets. `render.mjs` exports the same file to **MP4**.

## 📺 Example episodes (all original characters)

| <img src="docs/media/ep02_poster.jpg" width="420"/> | <img src="docs/media/ep01_poster.jpg" width="420"/> |
|---|---|
| **Kumo & Taro: The Mood Weather Jar** (2:06). Kumo the cloud-headed robot gives Taro a jar that makes the sky above you match your mood. Then the town bully grabs it. | **Pip & Milo: The Ten-Second Do-Over** (2:31). A rewind watch, a school race, three do-overs, and a kite that matters more than winning. |
| ▶️ [MP4](episodes/ep02/episode.mp4) · [SVG](episodes/ep02/episode.svg) · [script](episodes/ep02/script.py) | ▶️ [MP4](episodes/ep01/episode.mp4) · [SVG](episodes/ep01/episode.svg) · [script](episodes/ep01/script.py) |
| <img src="docs/media/ep02_sheet.jpg" width="420"/> | <img src="docs/media/ep01_sheet.jpg" width="420"/> |

## ✨ Features

- **Human-sounding voices**: local TTS through VoiceStudio (OmniVoice voice design: gender, age, pitch, accent). It works with any OpenAI-compatible `/v1/audio/speech` server.
- **Whisper-verified dialogue**: every line is transcribed after it's generated. Silent or mumbled takes are regenerated automatically,
  and `tools/check_episode.py` re-checks every line from the **encoded** soundtrack.
- **Character rig**: walk, run, glide, hop, fly, fall, get up, wave, point, cheer, gaze and emote, with automatic **lip-sync**
  driven by speech loudness. Listeners turn to look at whoever is speaking.
- **Scene kit**: skies, hill towns, streets, rooms, rain, rainbows, personal weather clouds, lanterns, a parallax camera and a VHS rewind effect.
- **Procedural sound**: music beds, rain, thunder, pops, whooshes and more. Music ducks automatically under dialogue.
- **Calligraphy**: Latin glyph outlines "written" in ink, and Chinese characters drawn stroke by stroke ([Make Me a Hanzi](https://github.com/skishore/makemeahanzi) data).
- **Two-pass timing**: scenes reference story marks rather than seconds, so every action lands on the real voice timing.
- **Codec parity tests**: the Python encoder and browser decoder match to within 1e-4.

## 🚀 Quick start

```sh
git clone https://github.com/SyedBahjat/claude-svg-skill && cd claude-svg-skill
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
npm install                 # playwright-core, used only for MP4 export
brew install openai-whisper  # voice verification
scripts/fetch_hanzi.sh      # optional: Chinese calligraphy stroke data
```

Start your TTS server (VoiceStudio serves `127.0.0.1:3900`). Then:

```sh
.venv/bin/python -m episodes.ep02.build                       # -> episodes/ep02/episode.svg
.venv/bin/python tools/check_episode.py episodes/ep02          # every line audible?
node render.mjs episodes/ep02/episode.svg episodes/ep02/episode.mp4
.venv/bin/python -m pytest tests -q
```

### Use it as a Claude Code skill

```sh
git clone https://github.com/SyedBahjat/claude-svg-skill ~/.claude/skills/claude-svg
```

Then ask Claude: *"Make a 2-minute animated SVG episode about a robot who loses its umbrella."*
[`SKILL.md`](SKILL.md) teaches Claude the workflow: script → cast → scenes → sound → build → verify.

## 🧩 How an episode is written

```python
# script.py: dialogue and story marks. Timing comes from the real voice clips.
tl.mark("jar")
tl.say("kumo", "Hold it, and the sky above you matches your mood.")
tl.say("taro", "Whoa! I have my own personal sunshine!", "happy")

# scenes.py: actors act on marks
taro = Actor(stage, cast.taro(), "taro", 600, 640)
taro.emote(m["taro_sun"], "happy").cheer(m["taro_sun"] + 0.6, 1.5)
taro.attach(sc.personal_cloud(stage, "sun"), 0, -360, [(m["taro_sun"], t1)])
perform(actors, lines, t0, t1)   # lip-sync, nods, listeners look at the speaker
```

## 🔊 CodeAudio format (C-DCT)

```xml
<audio rate="32000" hop="1024" samples="4035200" profile="q9" peakLimit="0.98">
  <g id="audio-speech" data-language="en">
    <g at="0.512s" gainDb="-13">
      <cosine at="0.544s" gainOffsetDb="0" bins="21:6 44:9,0,-3 66:6"/>
    </g>
    <band lo="51" hi="77" knots="0.000s:-120 0.512s:-41 0.832s:-38"/>
  </g>
  <g id="audio-music">…</g>
  <g id="audio-sound">…</g>
</audio>
```

- MDCT with a sine window, 32 ms hop and 64 ms window. q9 weights: `a = sgn(q)·10^(g/20)·(|q|/9)²`.
- 11 background bands with dB envelopes, filled with seeded noise where the main coefficients are zero.
- About 20 KB per second of speech. The JS decoder is in [`claudesvg/decoder.js`](claudesvg/decoder.js).

## 📁 Layout

```
claudesvg/   codeaudio.py decoder.js motion.py rig.py kids.py robots.py
             scenery.py sound.py tts.py compose.py codelanguage.py
episodes/    ep01 (Pip & Milo), ep02 (Kumo & Taro): script, cast, scenes, build
tools/       check_episode.py decode.js stt.py
render.mjs   SVG → MP4 (headless Chromium + ffmpeg)
```

## Requirements and notes

- macOS is tested. The fonts used are Arial Rounded and Chalkboard SE; change the font paths in the scene files on other systems.
- Python 3.11+, Node 18+, ffmpeg, openai-whisper, and a local TTS server.
- Please keep characters original. The skill is designed for your own characters, not copies of existing franchises.

## Credits

- Representation inspired by the **Qwen-SVG** tech report (CodeImage / CodeVideo / CodeLanguage / CodeAudio). This is an independent
  open implementation and contains no Qwen code or weights.
- Chinese stroke data: [Make Me a Hanzi](https://github.com/skishore/makemeahanzi), downloaded at setup and not redistributed.

## Keywords

animated SVG · SVG animation · SVG with audio · code-generated cartoon · AI animation · AI cartoon generator · text to animation ·
text to video · script to video · Claude Code skill · Claude skill · Anthropic Claude · LLM animation · Qwen-SVG · CodeAudio ·
CodeVideo · MDCT audio codec · lip-sync · character rig · 2D animation in Python · CSS keyframes · TTS · text-to-speech ·
voice design · Whisper · kids cartoon · storytelling · SVG to MP4 · generative media · multimodal SVG

## License

[MIT](LICENSE). Star ⭐, fork it, and make your own episodes.
