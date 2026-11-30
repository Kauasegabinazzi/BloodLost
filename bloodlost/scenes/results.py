from ..config import GOLD, GRAY, LIGHT_GRAY, SCREEN_WIDTH, WHITE
from ..input import BACK, CONFIRM, DOWN, UP
from .. import ui
from .base import Scene

CENTER_X = SCREEN_WIDTH // 2


def format_time(frames):
    seconds = frames // 60
    return f"{seconds // 60}:{seconds % 60:02d}"


class ResultsScene(Scene):
    """Base do Game Over e da Vitória: estatísticas da partida + Jogar de novo / Menu."""

    title_key = ""
    title_color = WHITE
    OPTIONS = ["play_again", "main_menu"]

    def __init__(self, game, stats):
        super().__init__(game)
        self.stats = stats
        self.selected = 0
        self.timer = 0

    def on_press(self, actions):
        if self.timer < 30:
            return
        if UP in actions or DOWN in actions:
            self.selected = 1 - self.selected
        elif CONFIRM in actions:
            self.choose(self.OPTIONS[self.selected])
        elif BACK in actions:
            self.choose("main_menu")

    def choose(self, option):
        from .gameplay import GameplayScene
        from .menu import MenuScene

        if option == "play_again":
            self.game.change_scene(GameplayScene(self.game))
        else:
            self.game.change_scene(MenuScene(self.game))

    def update(self):
        self.timer += 1

    def draw_background(self, surface):
        pass

    def draw(self, surface):
        self.draw_background(surface)
        s = self.stats
        y = 50
        ui.draw_text(surface, self.fonts["title"], self.loc.get(self.title_key), self.title_color, center=(CENTER_X, y))
        y += 55
        ui.draw_text(surface, self.fonts["large"], self.loc.get("your_score", s["score"]), WHITE, center=(CENTER_X, y))
        y += 35
        if s["new_record"]:
            if (self.timer // 25) % 2 == 0:
                ui.draw_text(surface, self.fonts["medium"], self.loc.get("new_record"), GOLD, center=(CENTER_X, y))
        else:
            ui.draw_text(surface, self.fonts["small"], self.loc.get("best", self.save.highscore), GOLD, center=(CENTER_X, y))
        y += 35

        rank, color = self.loc.rank(s["score"], s["boss_defeated"])
        ui.draw_text(surface, self.fonts["small"], self.loc.get("hof_rank", rank), color, center=(CENTER_X, y))
        y += 28
        lines = [
            self.loc.get("stat_phase", f"{s['phase'] + 1} - {self.loc.phase_name(s['phase'])}"),
            self.loc.get("stat_kills", s["kills"]),
            self.loc.get("stat_stomps", s["stomps"]),
            self.loc.get("stat_time", format_time(s["frames"])),
        ]
        for line in lines:
            ui.draw_text(surface, self.fonts["small"], line, LIGHT_GRAY, center=(CENTER_X, y))
            y += 26

        labels = [self.loc.get(o) for o in self.OPTIONS]
        ui.menu_list(surface, self.fonts["medium"], labels, self.selected, CENTER_X, y + 22, 38)


class GameOverScene(ResultsScene):
    title_key = "game_over"
    title_color = (230, 40, 40)

    def draw_background(self, surface):
        surface.blit(self.assets.gameover_bg, (0, 0))
        ui.dim(surface, 215)


class VictoryScene(ResultsScene):
    title_key = "victory"
    title_color = GOLD
    music = "menu"

    def draw_background(self, surface):
        surface.fill((0, 0, 0))
        surface.blit(self.assets.background(4), (0, 60))
        ui.dim(surface, 160)
        ui.footer(surface, self.fonts["small"], self.loc.get("victory_sub"), GRAY)
