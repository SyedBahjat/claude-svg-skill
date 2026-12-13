"""Pip & Milo cast on the shared rig (original designs from episode 1)."""
from claudesvg.kids import Kid, Look
from claudesvg.robots import Pip

MILO = Look(
    skin="#f6cfa6", hair="#ef7d2d", shirt="#3fa66b", bottom="#2f4f8a", shoes="#e84a3a",
    hair_front=('<path d="M-56,-10 L-66,-44 L-42,-34 L-36,-70 L-14,-44 L0,-78 L14,-46 L38,-70 L40,-34 L66,-44 L56,-8 '
                'Q34,-34 0,-32 Q-34,-34 -56,-10 Z" fill="#ef7d2d" stroke="#231a1f" stroke-width="4" stroke-linejoin="round"/>'),
    torso_extra=('<path d="M-18,-96 L18,-96 L14,-80 L-14,-80 Z" fill="#358f5b" stroke="#231a1f" stroke-width="2.5"/>'
                 '<path d="M-26,-140 Q0,-124 26,-140" fill="none" stroke="#231a1f" stroke-width="3"/>'),
)

HANA = Look(
    skin="#f1c19b", hair="#1e1e2a", shirt="#8b5cc7", bottom="#8b5cc7", bottom_kind="dress",
    shoes="#d83a5a", eye_style="lash",
    hair_back='<path d="M-60,-10 Q-64,-66 0,-66 Q64,-66 60,-10 L64,40 Q50,52 40,36 L40,0 L-40,0 L-40,36 Q-50,52 -64,40 Z" fill="#1e1e2a" stroke="#231a1f" stroke-width="4"/>',
    hair_front=('<path d="M-56,-14 Q-52,-62 0,-62 Q52,-62 56,-14 Q30,-40 0,-36 Q-30,-40 -56,-14 Z" fill="#1e1e2a" stroke="#231a1f" stroke-width="4"/>'
                '<g transform="translate(36,-46) rotate(20)"><rect x="-14" y="-6" width="28" height="12" rx="5" fill="#ffd23f" stroke="#231a1f" stroke-width="2.5"/></g>'),
    torso_extra='<path d="M-14,-140 L0,-126 L14,-140" fill="#fff" stroke="#231a1f" stroke-width="2.5"/>',
)

BRICK = Look(
    skin="#c98d5e", hair="#3a2a20", shirt="#d23b3b", bottom="#1f2330", shoes="#f4f4f4", socks="#f4f4f4",
    torso_w=92, head_r=62, leg_len=70, brow_w=7,
    hair_front='<path d="M-56,-18 Q-54,-66 0,-68 Q54,-66 56,-18 Q28,-40 0,-40 Q-28,-40 -56,-18 Z" fill="#3a2a20" stroke="#231a1f" stroke-width="4"/>',
    torso_extra=('<text x="0" y="-98" text-anchor="middle" font-family="\'Arial Rounded MT Bold\', sans-serif" font-size="34" '
                 'fill="#fff" stroke="#231a1f" stroke-width="1.5">1</text>'),
)

THEO = Look(
    skin="#ffe0bd", hair="#7a4a24", shirt="#4e6fd6", bottom="#5a4a3a", shoes="#2f2f38", head_r=54,
    hair_front='<path d="M-52,-14 Q-52,-64 6,-64 Q54,-60 52,-12 Q22,-40 -4,-32 Q-30,-32 -52,-14 Z" fill="#7a4a24" stroke="#231a1f" stroke-width="4"/>',
    head_extra=('<g fill="none" stroke="#3b3b45" stroke-width="3.5"><circle cx="-19" cy="4" r="15"/><circle cx="19" cy="4" r="15"/>'
                '<path d="M-4,3 Q0,-1 4,3"/></g>'),
    torso_extra=('<path d="M-24,-138 L0,-108 L24,-138" fill="none" stroke="#e7b52c" stroke-width="9"/>'),
)

MOM_UNSEEN = None  # Mom is only heard from downstairs


def milo() -> Kid: return Kid(MILO)
def hana() -> Kid: return Kid(HANA)
def brick() -> Kid: return Kid(BRICK)
def theo() -> Kid: return Kid(THEO)
def pip() -> Pip: return Pip()
