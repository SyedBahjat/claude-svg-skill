"""Props for The Mood Weather Jar (all original drawings)."""
from claudesvg.kids import INK, OUT, THIN
from claudesvg.motion import Stage, g


def jar(stage: Stage) -> str:
    """Glass jar with a tiny swirling sky inside."""
    swirl = stage.loop("transform", [(0, "rotate(0deg)"), (1, "rotate(360deg)")], 4, "jarswirl", ease="linear")
    return ('<g><clipPath id="jarclip"><path d="M-22,-50 L22,-50 Q30,-40 30,-20 L30,10 Q30,22 18,22 L-18,22 Q-30,22 -30,10 L-30,-20 Q-30,-40 -22,-50 Z"/></clipPath>'
            '<g clip-path="url(#jarclip)"><rect x="-34" y="-54" width="68" height="80" fill="#7cc8ff"/>'
            + g('<circle cx="-8" cy="-6" r="12" fill="#ffe066"/><ellipse cx="10" cy="4" rx="16" ry="8" fill="#fff"/>'
                '<ellipse cx="-12" cy="10" rx="12" ry="6" fill="#fff"/>', swirl, extra='transform-origin="0 -4"') +
            '</g><path d="M-22,-50 L22,-50 Q30,-40 30,-20 L30,10 Q30,22 18,22 L-18,22 Q-30,22 -30,10 L-30,-20 Q-30,-40 -22,-50 Z" '
            f'fill="#ffffff" fill-opacity="0.18" {OUT}/>'
            f'<rect x="-26" y="-62" width="52" height="14" rx="5" fill="#ff9f43" {OUT}/>'
            '<path d="M-20,-36 Q-24,-10 -18,10" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.7" fill="none"/></g>')


def umbrella(color: str = "#e0414f") -> str:
    return (f'<path d="M-90,0 Q0,-96 90,0 Q68,-12 45,0 Q22,-12 0,0 Q-22,-12 -45,0 Q-68,-12 -90,0 Z" fill="{color}" {OUT}/>'
            f'<path d="M0,-64 Q-22,-40 -45,0 M0,-64 Q22,-40 45,0" fill="none" stroke="#a82c38" stroke-width="3"/>'
            f'<path d="M0,-64 V84" stroke="{INK}" stroke-width="5"/><circle cx="0" cy="-68" r="5" fill="{INK}"/>')


def bubble(stage: Stage) -> str:
    wob = stage.loop("transform", [(0, "scale(1,1)"), (0.5, "scale(1.03,0.97)"), (1, "scale(1,1)")], 1.2, "bubble")
    return g('<ellipse cx="0" cy="-150" rx="110" ry="170" fill="#bfe9ff" fill-opacity="0.28" stroke="#7fd3ff" stroke-width="4"/>'
             '<path d="M-60,-270 Q-90,-210 -86,-150" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.7"/>', wob)


def pop_burst() -> str:
    return "".join(f'<path d="M0,-150 l0,-26" transform="rotate({a} 0 -150) translate(0,-90)" stroke="#7fd3ff" stroke-width="6" stroke-linecap="round"/>'
                   for a in range(0, 360, 36))


def hopper(stage: Stage, delay: float = 0.0) -> str:
    puff = stage.loop("transform", [(0, "translateY(0px)"), (0.5, "translateY(-6px)"), (1, "translateY(0px)")], 1.3, "hop", delay=delay)
    return g('<ellipse cx="0" cy="14" rx="74" ry="20" fill="#7ff6e6" opacity="0.35"/>'
             f'<g fill="#ffffff" {THIN}><ellipse cx="-34" cy="6" rx="34" ry="18"/><ellipse cx="34" cy="6" rx="34" ry="18"/>'
             '<ellipse cx="0" cy="-2" rx="42" ry="22"/></g><ellipse cx="0" cy="10" rx="60" ry="10" fill="#fff"/>', puff)


def lantern(x: float, y: float, color: str, stage: Stage, lit_at: float, i: int) -> str:
    sway = stage.loop("transform", [(0, "rotate(-4deg)"), (0.5, "rotate(4deg)"), (1, "rotate(-4deg)")], 2.4 + i % 3 * 0.4, "lant", delay=i * 0.3)
    glow = stage.track("opacity", [(lit_at + i * 0.08, "0"), (lit_at + i * 0.08 + 0.4, "1")], "lit")
    return (f'<g transform="translate({x},{y})">' + g(
        f'<line x1="0" y1="-30" x2="0" y2="-12" stroke="{INK}" stroke-width="2"/>'
        f'<circle r="34" fill="#ffd36b" opacity="0.35" style="{glow}"/>'
        f'<ellipse rx="16" ry="20" fill="{color}" {THIN}/><path d="M-16,0 H16 M-12,-12 H12 M-12,12 H12" stroke="#8a2b2b" stroke-width="2"/>'
        f'<rect x="-8" y="-24" width="16" height="6" fill="#3b2a20"/><rect x="-8" y="18" width="16" height="6" fill="#3b2a20"/>', sway) + "</g>")
