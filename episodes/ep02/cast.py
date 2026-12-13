"""Kumo & Taro - original cast.

Kumo  : mint cloud-headed helper robot from the year 2199, tummy drawer of gadgets.
Pico  : Kumo's tiny pink sister.
Taro  : curly-haired, square-glasses daydreamer in a yellow hoodie. Always late.
Mei   : bob haircut, star clip, green pinafore, sketchbook. The clever one.
Gonzo : the big kid - backwards red cap, denim overalls, loud.
Kenji : side-parted show-off in a purple vest and bow tie, always has the newest toy.
"""
from claudesvg.kids import INK, OUT, THIN, Kid, Look
from claudesvg.robots import Kumo, Pico

TARO = Look(
    skin="#f7d2b0", hair="#6b3f24", shirt="#ffd23f", bottom="#2c4b8f", shoes="#e5483b", socks="#fff",
    hair_back="",
    hair_front=(
        '<g fill="#6b3f24" stroke="#231a1f" stroke-width="4">'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in
                  [(-44, -24, 16), (-28, -44, 18), (-6, -54, 19), (18, -50, 18), (38, -36, 17), (50, -16, 13), (-52, -4, 11)])
        + '</g><path d="M-40,-30 Q0,-44 44,-28 Q20,-20 -6,-26 Q-26,-22 -40,-30 Z" fill="#6b3f24"/>'),
    head_extra=('<g fill="none" stroke="#1f8a8a" stroke-width="5"><rect x="-38" y="-6" width="30" height="24" rx="6"/>'
                '<rect x="8" y="-6" width="30" height="24" rx="6"/><path d="M-8,4 Q0,0 8,4"/></g>'
                '<path d="M-38,-2 L-56,-6 M38,-2 L56,-6" stroke="#1f8a8a" stroke-width="5"/>'),
    torso_extra=('<path d="M-22,-90 L22,-90 L18,-72 L-18,-72 Z" fill="#f2b705" stroke="#231a1f" stroke-width="3"/>'
                 '<path d="M-26,-140 Q0,-124 26,-140" fill="none" stroke="#231a1f" stroke-width="3"/>'
                 '<path d="M-6,-132 L-8,-112 M6,-132 L8,-112" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'),
)

MEI = Look(
    skin="#f3c6a5", hair="#22213a", shirt="#3fae74", bottom="#3fae74", bottom_kind="dress",
    shoes="#e0414f", socks="#fff", eye_style="lash",
    hair_back='<path d="M-62,-8 Q-66,-66 0,-66 Q66,-66 62,-8 L58,30 Q40,38 30,22 L-30,22 Q-40,38 -58,30 Z" fill="#22213a" stroke="#231a1f" stroke-width="4"/>',
    hair_front=('<path d="M-56,-12 Q-52,-62 0,-62 Q52,-62 56,-12 Q44,-36 24,-30 Q10,-44 -4,-30 Q-22,-42 -34,-28 Q-46,-34 -56,-12 Z" '
                'fill="#22213a" stroke="#231a1f" stroke-width="4"/>'
                '<path d="M30,-46 l6,-12 l6,12 l13,1 l-10,8 l4,13 l-13,-7 l-12,7 l4,-13 l-10,-8 Z" fill="#ffd23f" stroke="#231a1f" stroke-width="2.5"/>'),
    torso_extra=('<path d="M-30,-140 L30,-140 L24,-120 L-24,-120 Z" fill="#fff" stroke="#231a1f" stroke-width="3"/>'
                 '<rect x="-14" y="-108" width="28" height="18" rx="4" fill="#2f8f5d" stroke="#231a1f" stroke-width="3"/>'),
)

GONZO = Look(
    skin="#d9a27a", hair="#3a2a1f", shirt="#f08a3a", bottom="#3d6fb6", bottom_kind="overalls",
    shoes="#6d4a2f", socks="#6d4a2f", torso_w=108, head_r=64, leg_len=66, brow_w=7,
    hair_front=('<path d="M-60,-14 Q-62,-70 0,-72 Q62,-70 60,-14 Q30,-34 0,-36 Q-30,-34 -60,-14 Z" fill="#e5483b" stroke="#231a1f" stroke-width="4"/>'
                '<path d="M30,-50 Q66,-62 84,-40 Q60,-34 44,-30 Z" fill="#c23a2f" stroke="#231a1f" stroke-width="4"/>'
                '<circle cx="0" cy="-70" r="6" fill="#c23a2f" stroke="#231a1f" stroke-width="3"/>'),
    torso_extra='<rect x="-22" y="-112" width="44" height="26" rx="6" fill="#335f9e" stroke="#231a1f" stroke-width="3"/>',
)

KENJI = Look(
    skin="#f6d5b8", hair="#141420", shirt="#ffffff", bottom="#5b5f6e", bottom_kind="pants",
    shoes="#3b2a20", socks="#3b2a20", eye_style="smug", torso_w=70,
    hair_front=('<path d="M-58,-6 Q-62,-66 2,-66 Q60,-64 58,-8 Q50,-30 24,-38 Q-6,-30 -30,-44 Q-48,-34 -58,-6 Z" fill="#141420" stroke="#231a1f" stroke-width="4"/>'
                '<path d="M-20,-52 Q8,-60 34,-48" fill="none" stroke="#fff" stroke-width="4" opacity="0.5" stroke-linecap="round"/>'),
    torso_extra=('<path d="M-34,-136 L-10,-136 L-4,-70 L-34,-74 Z M34,-136 L10,-136 L4,-70 L34,-74 Z" fill="#7a4bc2" stroke="#231a1f" stroke-width="3"/>'
                 '<path d="M-12,-138 L0,-132 L12,-138 L12,-126 L0,-132 L-12,-126 Z" fill="#e5483b" stroke="#231a1f" stroke-width="2.5"/>'),
)


def taro() -> Kid: return Kid(TARO)
def mei() -> Kid: return Kid(MEI)
def gonzo() -> Kid: return Kid(GONZO)
def kenji() -> Kid: return Kid(KENJI)
def kumo() -> Kumo: return Kumo()
def pico() -> Pico: return Pico()
