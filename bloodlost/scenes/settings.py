import pygame

from ..config import COLORBLIND_ORDER, GOLD, LANGUAGES, LIGHT_GRAY, RED, SCREEN_WIDTH, WHITE
from ..i18n import LANGUAGE_NAMES
from ..input import BACK, CONFIRM, DOWN, LEFT, RIGHT, UP
from .. import ui
from .base import Scene

CENTER_X = SCREEN_WIDTH // 2


def cycle(options, current, step):
    return options[(options.index(current) + step) % len(options)]


def draw_color_preview(surface, assets, mode, center_x, y, scale=1):
    """Mostra alguns sprites no modo de cor escolhido, para o jogador comparar."""
    sprites = [
        assets.enemy_frames("bat", mode)[0],
        assets.enemy_frames("zombie", mode)[0],
        assets.enemy_frames("knight", mode)[0],
        assets.enemy_frames("owl", mode)[0],
        assets.enemy_frames("panther", mode)[0],
        assets.heart(mode),
        pygame.transform.scale_by(assets.dracula[mode]["idle"], 0.5),
    ]
    if scale != 1:
        sprites = [pygame.transform.scale_by(s, scale) for s in sprites]
    gap = 14
    total = sum(s.get_width() for s in sprites) + gap * (len(sprites) - 1)
    x = center_x - total // 2
    tallest = max(s.get_height() for s in sprites)
    ui.panel(surface, pygame.Rect(x - 12, y - 10, total + 24, tallest + 20), alpha=150)
    for s in sprites:
        surface.blit(s, (x, y + tallest - s.get_height()))
        x += s.get_width() + gap


class SettingsScene(Scene):
    ROWS = ["music", "sfx", "language", "color", "fullscreen", "reset", "back"]

    def __init__(self, game, on_back, music="menu"):
        super().__init__(game)
        self.on_back = on_back
        self.music = music
        self.selected = 0
        self.confirm_reset = False
        self.message_timer = 0

    def enter(self):
        if self.music:
            self.audio.play_music(self.music)

    def on_press(self, actions):
        row = self.ROWS[self.selected]
        if UP in actions:
            self.selected = (self.selected - 1) % len(self.ROWS)
            self.confirm_reset = False
        elif DOWN in actions:
            self.selected = (self.selected + 1) % len(self.ROWS)
            self.confirm_reset = False
        elif LEFT in actions:
            self.change(row, -1)
        elif RIGHT in actions:
            self.change(row, 1)
        elif CONFIRM in actions:
            if row == "back":
                self.on_back()
            elif row == "reset":
                if self.confirm_reset:
                    self.save.reset_progress()
                    self.confirm_reset = False
                    self.message_timer = 120
                else:
                    self.confirm_reset = True
            else:
                self.change(row, 1)
        elif BACK in actions:
            self.on_back()

    def change(self, row, step):
        if row in ("music", "sfx"):
            key = f"{row}_volume"
            value = round(min(1.0, max(0.0, getattr(self.save, key) + 0.1 * step)), 1)
            self.save.set(key, value)
            self.audio.apply_volumes()
            if row == "sfx":
                self.audio.play("whip")
        elif row == "language":
            self.save.set("language", cycle(LANGUAGES, self.save.language, step))
        elif row == "color":
            self.save.set("colorblind_mode", cycle(COLORBLIND_ORDER, self.save.colorblind_mode, step))
        elif row == "fullscreen":
            self.game.toggle_fullscreen()

    def labels(self):
        on_off = self.loc.get("on") if self.save.fullscreen else self.loc.get("off")
        return [
            self.loc.get("music_volume", int(round(self.save.music_volume * 100))),
            self.loc.get("sfx_volume", int(round(self.save.sfx_volume * 100))),
            self.loc.get("language", LANGUAGE_NAMES[self.save.language]),
            self.loc.get("color_mode", self.loc.color_name(self.save.colorblind_mode)),
            self.loc.get("fullscreen", on_off),
            self.loc.get("reset_progress"),
            self.loc.get("back"),
        ]

    def update(self):
        if self.message_timer > 0:
            self.message_timer -= 1

    def draw(self, surface):
        surface.blit(self.assets.menu_bg, (0, 0))
        ui.dim(surface, 170)
        ui.draw_text(surface, self.fonts["large"], self.loc.get("settings_title"), RED, center=(CENTER_X, 40))
        ui.menu_list(
            surface, self.fonts["medium"], self.labels(), self.selected, CENTER_X, 95, 38,
            arrows={0, 1, 2, 3, 4},
        )
        y_info = 95 + 38 * len(self.ROWS)
        if self.confirm_reset:
            ui.draw_text(surface, self.fonts["small"], self.loc.get("reset_confirm"), RED, center=(CENTER_X, y_info))
        elif self.message_timer > 0:
            ui.draw_text(surface, self.fonts["small"], self.loc.get("reset_done"), GOLD, center=(CENTER_X, y_info))
        elif self.ROWS[self.selected] == "color":
            ui.draw_text(
                surface, self.fonts["small"], self.loc.color_description(self.save.colorblind_mode),
                LIGHT_GRAY, center=(CENTER_X, y_info),
            )
        ui.footer(surface, self.fonts["tiny"], self.loc.get("hint_settings"))


class SetupScene(Scene):
    """Primeira execução: idioma + modo de cor, com prévia dos sprites."""

    music = "menu"

    def __init__(self, game):
        super().__init__(game)
        self.row = 0

    def on_press(self, actions):
        if UP in actions or DOWN in actions:
            self.row = 1 - self.row
        elif LEFT in actions or RIGHT in actions:
            step = -1 if LEFT in actions else 1
            if self.row == 0:
                self.save.set("language", cycle(LANGUAGES, self.save.language, step))
            else:
                self.save.set("colorblind_mode", cycle(COLORBLIND_ORDER, self.save.colorblind_mode, step))
        elif CONFIRM in actions:
            from .menu import MenuScene

            self.save.set("setup_done", True)
            self.game.change_scene(MenuScene(self.game))

    def draw(self, surface):
        surface.blit(self.assets.menu_bg, (0, 0))
        ui.dim(surface, 200)
        ui.draw_text(surface, self.fonts["large"], self.loc.get("setup_title"), RED, center=(CENTER_X, 50))
        ui.draw_text(surface, self.fonts["small"], self.loc.get("setup_subtitle"), WHITE, center=(CENTER_X, 95))
        labels = [
            self.loc.get("setup_language", LANGUAGE_NAMES[self.save.language]),
            self.loc.get("setup_color", self.loc.color_name(self.save.colorblind_mode)),
        ]
        ui.menu_list(surface, self.fonts["medium"], labels, self.row, CENTER_X, 145, 45, arrows={0, 1})
        ui.draw_text(
            surface, self.fonts["small"], self.loc.color_description(self.save.colorblind_mode),
            LIGHT_GRAY, center=(CENTER_X, 222),
        )
        draw_color_preview(surface, self.assets, self.save.colorblind_mode, CENTER_X, 255)
        ui.footer(surface, self.fonts["tiny"], self.loc.get("setup_hint"))
