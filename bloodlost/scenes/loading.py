import random

from ..config import SCREEN_HEIGHT, SCREEN_WIDTH
from ..input import BACK, CONFIRM, JUMP
from .. import ui
from .base import Scene

LINE_INTERVAL = 80
LINE_SPEED = 2.2


class LoadingScene(Scene):
    """Abertura com a história. Aparece só no primeiro START da sessão e pode ser pulada."""

    music = "loading"

    def __init__(self, game):
        super().__init__(game)
        self.timer = 0
        lines = self.loc.get("loading_lore")
        self.duration = LINE_INTERVAL * (len(lines) - 1) + int((SCREEN_HEIGHT + 120) / LINE_SPEED)
        self.dust = [
            [random.uniform(0, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT), random.uniform(0.2, 0.8)]
            for _ in range(60)
        ]

    def on_press(self, actions):
        if CONFIRM in actions or JUMP in actions or BACK in actions:
            self.finish()

    def finish(self):
        from .gameplay import GameplayScene

        self.game.intro_seen = True
        self.game.change_scene(GameplayScene(self.game))

    def update(self):
        self.timer += 1
        for d in self.dust:
            d[1] -= d[2]
            if d[1] < 0:
                d[1] = SCREEN_HEIGHT
        if self.timer >= self.duration:
            self.finish()

    def draw(self, surface):
        surface.fill((0, 0, 0))
        for x, y, speed in self.dust:
            shade = int(60 + speed * 80)
            surface.fill((shade, shade - 20, shade), (int(x), int(y), 2, 2))

        lines = self.loc.get("loading_lore")
        for i, text in enumerate(lines):
            age = self.timer - i * LINE_INTERVAL
            if age < 0:
                continue
            y = SCREEN_HEIGHT + 40 - age * LINE_SPEED
            if y < -60:
                continue
            distance = abs(y - SCREEN_HEIGHT / 2) / (SCREEN_HEIGHT / 2 + 60)
            alpha = max(30, 255 - int(distance * 225))
            last = i in (0, len(lines) - 1)
            font = self.fonts["large"] if last else self.fonts["medium"]
            color = (220, 50, 50) if last else (210, 210, 210)
            ui.draw_text(surface, font, text, color, alpha=alpha, center=(SCREEN_WIDTH // 2, int(y)))

        if (self.timer // 30) % 2 == 0:
            ui.draw_text(
                surface, self.fonts["tiny"], self.loc.get("loading_skip"), (120, 120, 120),
                bottomright=(SCREEN_WIDTH - 14, SCREEN_HEIGHT - 10),
            )
