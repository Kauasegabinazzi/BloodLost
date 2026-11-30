import sys

import pygame

from .config import (
    BACKGROUND_SCALE,
    COLORBLIND_ORDER,
    ENEMY_SCALE,
    HEART_SCALE,
    HERO_SCALE,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from .paths import asset

BACKGROUNDS = {
    "normal": [f"sprites/Background/Cenario {i}.png" for i in range(1, 6)],
    "protanomalia": ["sprites/Background/protanomalia.png"]
    + [f"sprites/Background/protanomalia{i}.png" for i in range(2, 6)],
    "deuteranomalia": ["sprites/Background/deuteranomalia.png"]
    + [f"sprites/Background/deuteranomalia{i}.png" for i in range(2, 6)],
    "tritanomalia": ["sprites/Background/tritanomalia.png"]
    + [f"sprites/Background/tritanomalia{i}.png" for i in range(2, 6)],
}

ENEMIES_NORMAL = {
    "bat": ["sprites/Bat/bat.png", "sprites/Bat/batWalk.png", "sprites/Bat/batWalk1.png"],
    "zombie": ["sprites/Zombie/Enemie3Idle.png", "sprites/Zombie/Enemie3Walk.png"],
    "knight": [
        "sprites/Knight/Enemie1Idle.png",
        "sprites/Knight/Enemie1Walk1.png",
        "sprites/Knight/Enemie1Walk2.png",
    ],
    "owl": ["sprites/Owl/Enemie2Idle.png", "sprites/Owl/Enemie2Walk.png"],
    "bat1": [
        "sprites/Bat2/Enemie6Idle.png",
        "sprites/Bat2/Enemie6Walk.png",
        "sprites/Bat2/Enemie6Walk2.png",
    ],
    "panther": [
        "sprites/Panther/Enemie4Idle.png",
        "sprites/Panther/Enemie4Walk.png",
        "sprites/Panther/Enemie4Walk1.png",
        "sprites/Panther/Enemie4Walk2.png",
    ],
}

_BAT_DEUTER = [
    "sprites/Bat/batDeuteranomaly.png",
    "sprites/Bat/batWalkDeuteranomaly.png",
    "sprites/Bat/batWalk1Deuteranomaly.png",
]
_PANTHER_PROTAN = [
    "sprites/Panther/Enemie4IdleProtanomaly.png",
    "sprites/Panther/Enemie4WalkProtanomaly.png",
    "sprites/Panther/Enemie4Walk1Protanomaly.png",
    "sprites/Panther/Enemie4Walk2Protanomaly.png",
]

# Só o que muda em relação ao modo normal.
ENEMY_OVERRIDES = {
    "normal": {},
    "protanomalia": {"bat": _BAT_DEUTER, "panther": _PANTHER_PROTAN},
    "deuteranomalia": {"bat": _BAT_DEUTER, "panther": _PANTHER_PROTAN},
    "tritanomalia": {
        "zombie": [
            "sprites/Zombie/Enemie3IdleTritanopia.png",
            "sprites/Zombie/Enemie3WalkTritanopia.png",
        ],
        "knight": [
            "sprites/Knight/Enemie1IdleTritanopia.png",
            "sprites/Knight/Enemie1Walk1Tritanopia.png",
            "sprites/Knight/Enemie1Walk2Tritanopia.png",
        ],
        "owl": [
            "sprites/Owl/Enemie2IdleTritanopia.png",
            "sprites/Owl/Enemie2WalkTritanopia.png",
        ],
        "bat1": [
            "sprites/Bat2/Enemie6IdleTritanomaly.png",
            "sprites/Bat2/Enemie6WalkTritanomaly.png",
            "sprites/Bat2/Enemie6Walk2Tritanomaly.png",
        ],
    },
}

_DRACULA_PROTAN = {
    "idle": "sprites/Dracula/draculaIdleProtanomaly.png",
    "attack": "sprites/Dracula/draculaAttackProtanomaly.png",
}
_DRACULA_NORMAL = {
    "idle": "sprites/Dracula/draculaIdle.png",
    "attack": "sprites/Dracula/draculaAttack.png",
}
DRACULA = {
    "normal": _DRACULA_NORMAL,
    "protanomalia": _DRACULA_PROTAN,
    "deuteranomalia": _DRACULA_PROTAN,
    "tritanomalia": _DRACULA_NORMAL,
}

HEARTS = {
    "normal": "sprites/Item/life.png",
    "protanomalia": "sprites/Item/lifeDeuteranomaly.png",
    "deuteranomalia": "sprites/Item/lifeDeuteranomaly.png",
    "tritanomalia": "sprites/Item/life.png",
}

PLAYER = {
    "walk": ["sprites/Player/walk1.png", "sprites/Player/wal2.png", "sprites/Player/walk3.png", "sprites/Player/wal2.png"],
    "jump": ["sprites/Player/jump.png"],
    "attack": [
        "sprites/Player/attack1.png",
        "sprites/Player/attack2.png",
        "sprites/Player/attack3.png",
    ],
}


class Assets:
    """Carrega todas as imagens uma vez e entrega a variante do modo de cor atual."""

    def __init__(self, save):
        self.save = save
        self._cache = {}
        self.backgrounds = {}
        self.enemies = {}
        self.dracula = {}
        self.hearts = {}
        self._load()

    @property
    def mode(self):
        return self.save.colorblind_mode

    def image(self, path, scale=1.0):
        key = (path, scale)
        if key not in self._cache:
            try:
                surface = pygame.image.load(asset(path)).convert_alpha()
                if scale != 1.0:
                    surface = pygame.transform.scale_by(surface, scale)
            except (pygame.error, FileNotFoundError) as e:
                print(f"[assets] Faltando {path}: {e}", file=sys.stderr)
                surface = pygame.Surface((32, 32))
                surface.fill((255, 0, 255))
            self._cache[key] = surface
        return self._cache[key]

    def _load(self):
        for mode in COLORBLIND_ORDER:
            self.backgrounds[mode] = [self.image(p, BACKGROUND_SCALE) for p in BACKGROUNDS[mode]]
            paths = dict(ENEMIES_NORMAL, **ENEMY_OVERRIDES[mode])
            self.enemies[mode] = {
                name: [self.image(p, ENEMY_SCALE) for p in frames] for name, frames in paths.items()
            }
            self.dracula[mode] = {k: self.image(p, 3.0) for k, p in DRACULA[mode].items()}
            self.hearts[mode] = self.image(HEARTS[mode], HEART_SCALE)

        self.empty_heart = self.image("sprites/Item/empity.png", HEART_SCALE)
        self.fireball = self.image("sprites/Dracula/foguinho.png", 1.5)
        self.knife = self.image("sprites/Item/faquinha2.png", 2.0)
        self.player = {k: [self.image(p, HERO_SCALE) for p in v] for k, v in PLAYER.items()}

        self.menu_bg = self._cover(self.image("sprites/Background/loading.webp"))
        self.gameover_bg = pygame.transform.scale(
            self.image("sprites/Background/gameover.png"), (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

    @staticmethod
    def _cover(surface):
        """Escala mantendo a proporção até cobrir a tela inteira (corta o excesso)."""
        w, h = surface.get_size()
        scale = max(SCREEN_WIDTH / w, SCREEN_HEIGHT / h)
        scaled = pygame.transform.smoothscale(surface, (int(w * scale) + 1, int(h * scale) + 1))
        rect = pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
        rect.center = scaled.get_rect().center
        return scaled.subsurface(rect).copy()

    def background(self, phase):
        return self.backgrounds[self.mode][phase]

    def enemy_frames(self, enemy_type, mode=None):
        return self.enemies[mode or self.mode][enemy_type]

    def dracula_sprite(self, kind):
        return self.dracula[self.mode][kind]

    def heart(self, mode=None):
        return self.hearts[mode or self.mode]
