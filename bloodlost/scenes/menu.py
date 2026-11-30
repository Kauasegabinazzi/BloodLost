from ..config import (
    GOLD,
    LIGHT_GRAY,
    RED,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    VERSION,
    WHITE,
    YELLOW,
)
from ..input import BACK, CONFIRM, DOWN, LEFT, RIGHT, UP
from .. import ui
from .base import Scene

CENTER_X = SCREEN_WIDTH // 2


class MenuScene(Scene):
    music = "menu"
    OPTIONS = ["menu_start", "menu_instructions", "menu_highscores", "menu_settings", "menu_quit"]

    def __init__(self, game, selected=0):
        super().__init__(game)
        self.selected = selected

    def on_press(self, actions):
        if UP in actions:
            self.selected = (self.selected - 1) % len(self.OPTIONS)
        elif DOWN in actions:
            self.selected = (self.selected + 1) % len(self.OPTIONS)
        elif CONFIRM in actions:
            self.select()

    def select(self):
        from .gameplay import GameplayScene
        from .loading import LoadingScene
        from .settings import SettingsScene

        choice = self.OPTIONS[self.selected]
        if choice == "menu_start":
            if self.game.intro_seen:
                self.game.change_scene(GameplayScene(self.game))
            else:
                self.game.change_scene(LoadingScene(self.game))
        elif choice == "menu_instructions":
            self.game.change_scene(InstructionsScene(self.game))
        elif choice == "menu_highscores":
            self.game.change_scene(HallOfFameScene(self.game))
        elif choice == "menu_settings":
            self.game.change_scene(
                SettingsScene(self.game, on_back=lambda: self.game.change_scene(MenuScene(self.game, 3)))
            )
        elif choice == "menu_quit":
            self.game.quit()

    def draw(self, surface):
        surface.blit(self.assets.menu_bg, (0, 0))
        ui.dim(surface, 90)
        ui.draw_text(surface, self.fonts["title"], self.loc.get("title"), RED, center=(CENTER_X, 70))
        ui.draw_text(
            surface,
            self.fonts["small"],
            self.loc.get("best_score", self.save.highscore),
            GOLD,
            center=(CENTER_X, 120),
        )
        labels = [self.loc.get(key) for key in self.OPTIONS]
        ui.menu_list(surface, self.fonts["medium"], labels, self.selected, CENTER_X, 175, 42)
        ui.footer(surface, self.fonts["tiny"], self.loc.get("hint_menu"))
        ui.draw_text(
            surface, self.fonts["tiny"], f"v{VERSION}", (90, 90, 90), shadow=False,
            bottomright=(SCREEN_WIDTH - 8, SCREEN_HEIGHT - 6),
        )


class InstructionsScene(Scene):
    music = "menu"
    PAGES = 2

    def __init__(self, game):
        super().__init__(game)
        self.page = 0

    def on_press(self, actions):
        if LEFT in actions:
            self.page = (self.page - 1) % self.PAGES
        elif RIGHT in actions:
            self.page = (self.page + 1) % self.PAGES
        elif BACK in actions or CONFIRM in actions:
            self.game.change_scene(MenuScene(self.game, 1))

    def draw(self, surface):
        surface.blit(self.assets.menu_bg, (0, 0))
        ui.dim(surface, 190)
        ui.draw_text(surface, self.fonts["large"], self.loc.get("instr_title"), RED, center=(CENTER_X, 32))

        if self.page == 0:
            ui.draw_text(surface, self.fonts["medium"], self.loc.get("instr_controls"), YELLOW, center=(CENTER_X, 80))
            y = 120
            for action, keys in self.loc.get("instr_keyboard"):
                ui.draw_text(surface, self.fonts["small"], action, (150, 150, 255), midright=(300, y))
                ui.draw_text(surface, self.fonts["small"], keys, (120, 255, 120), midleft=(330, y))
                y += 34
            ui.draw_text(surface, self.fonts["small"], self.loc.get("instr_gamepad"), LIGHT_GRAY, center=(CENTER_X, y + 18))
        else:
            ui.draw_text(surface, self.fonts["medium"], self.loc.get("instr_gameplay"), YELLOW, center=(CENTER_X, 80))
            y = 118
            for line in self.loc.get("instr_rules"):
                ui.draw_text(surface, self.fonts["small"], line, WHITE, center=(CENTER_X, y))
                y += 32

        ui.footer(surface, self.fonts["tiny"], self.loc.get("instr_page", self.page + 1, self.PAGES))


class HallOfFameScene(Scene):
    music = "menu"

    def on_press(self, actions):
        if BACK in actions or CONFIRM in actions:
            self.game.change_scene(MenuScene(self.game, 2))

    def draw(self, surface):
        surface.blit(self.assets.menu_bg, (0, 0))
        ui.dim(surface, 150)
        ui.draw_text(surface, self.fonts["large"], self.loc.get("hall_of_fame"), RED, center=(CENTER_X, 60))

        if self.save.runs == 0 and self.save.highscore == 0:
            ui.draw_text(surface, self.fonts["medium"], self.loc.get("no_records"), LIGHT_GRAY, center=(CENTER_X, 200))
        else:
            ui.draw_text(
                surface, self.fonts["large"], self.loc.get("hof_best", self.save.highscore), GOLD,
                center=(CENTER_X, 130),
            )
            rank, color = self.loc.rank(self.save.highscore, self.save.boss_defeated_ever)
            ui.draw_text(surface, self.fonts["medium"], self.loc.get("hof_rank", rank), color, center=(CENTER_X, 180))
            boss_key = "hof_boss_yes" if self.save.boss_defeated_ever else "hof_boss_no"
            lines = [
                self.loc.get(boss_key),
                self.loc.get("hof_phase", self.loc.phase_name(self.save.best_phase)),
                self.loc.get("hof_kills", self.save.total_kills),
                self.loc.get("hof_runs", self.save.runs),
            ]
            for i, line in enumerate(lines):
                ui.draw_text(surface, self.fonts["small"], line, WHITE, center=(CENTER_X, 235 + i * 32))

        ui.footer(surface, self.fonts["tiny"], self.loc.get("hint_back"))
