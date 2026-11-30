import unicodedata

import pygame

from .config import BLACK, GRAY, SCREEN_HEIGHT, SCREEN_WIDTH, YELLOW
from .paths import asset

FONT_PATH = "fonts/Pixeltype.ttf"


def strip_accents(text):
    """A fonte Pixeltype não tem acentos: o texto fica certo no código e é simplificado só na hora de desenhar."""
    normalized = unicodedata.normalize("NFKD", text)
    return "".join(c for c in normalized if not unicodedata.combining(c))


class Fonts:
    SIZES = {"title": 80, "large": 50, "medium": 40, "small": 25, "tiny": 20}

    def __init__(self):
        self._fonts = {}
        for name, size in self.SIZES.items():
            try:
                self._fonts[name] = pygame.font.Font(asset(FONT_PATH), size)
            except (pygame.error, FileNotFoundError):
                self._fonts[name] = pygame.font.Font(None, size)

    def __getitem__(self, name):
        return self._fonts[name]


def render(font, text, color):
    return font.render(strip_accents(str(text)), False, color)


def draw_text(surface, font, text, color, shadow=True, alpha=None, **anchor):
    """Desenha texto com sombra. Ex.: draw_text(screen, f, "Oi", WHITE, center=(400, 50))."""
    if not anchor:
        anchor = {"topleft": (0, 0)}
    text_surf = render(font, text, color)
    rect = text_surf.get_rect(**anchor)
    if shadow:
        shadow_surf = render(font, text, BLACK)
        if alpha is not None:
            shadow_surf.set_alpha(alpha // 2)
        surface.blit(shadow_surf, rect.move(2, 2))
    if alpha is not None:
        text_surf.set_alpha(alpha)
    surface.blit(text_surf, rect)
    return rect


_overlay_cache = {}


def dim(surface, alpha=160, color=(0, 0, 0)):
    key = (surface.get_size(), alpha, color)
    if key not in _overlay_cache:
        overlay = pygame.Surface(surface.get_size())
        overlay.fill(color)
        overlay.set_alpha(alpha)
        _overlay_cache[key] = overlay
    surface.blit(_overlay_cache[key], (0, 0))


def panel(surface, rect, alpha=190, border=(120, 20, 30)):
    box = pygame.Surface(rect.size, pygame.SRCALPHA)
    box.fill((10, 5, 10, alpha))
    surface.blit(box, rect.topleft)
    pygame.draw.rect(surface, border, rect, 2)


def bar(surface, rect, fraction, color, back=(40, 30, 40), border=(10, 5, 10)):
    fraction = max(0.0, min(1.0, fraction))
    pygame.draw.rect(surface, border, rect.inflate(4, 4))
    pygame.draw.rect(surface, back, rect)
    if fraction > 0:
        pygame.draw.rect(surface, color, (rect.x, rect.y, int(rect.w * fraction), rect.h))


def menu_list(surface, font, options, selected, center_x, top, spacing=40, arrows=()):
    """Lista vertical de opções. `arrows` = índices que mostram < > (valores ajustáveis)."""
    for i, label in enumerate(options):
        y = top + i * spacing
        is_selected = i == selected
        color = YELLOW if is_selected else GRAY
        rect = draw_text(surface, font, label, color, shadow=is_selected, center=(center_x, y))
        if is_selected:
            if i in arrows:
                draw_text(surface, font, "<", YELLOW, midright=(rect.left - 14, y))
                draw_text(surface, font, ">", YELLOW, midleft=(rect.right + 14, y))
            else:
                draw_text(surface, font, "-", YELLOW, midright=(rect.left - 14, y))
                draw_text(surface, font, "-", YELLOW, midleft=(rect.right + 14, y))


def footer(surface, font, text, color=(130, 130, 130)):
    draw_text(surface, font, text, color, center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 18))
