import pygame

from .audio import Audio
from .config import FPS, SCREEN_HEIGHT, SCREEN_WIDTH
from .i18n import Localization
from .input import Input
from .paths import asset
from .resources import Assets
from .save import SaveData
from .ui import Fonts


class Game:
    def __init__(self):
        pygame.init()
        self.save = SaveData()
        self.loc = Localization(self.save)
        self.screen = self._create_window(self.save.fullscreen)
        pygame.display.set_caption("BloodLost")
        try:
            pygame.display.set_icon(pygame.image.load(asset("sprites/Item/life.png")))
        except (pygame.error, FileNotFoundError):
            pass

        self.assets = Assets(self.save)
        self.audio = Audio(self.save)
        self.fonts = Fonts()
        self.input = Input()
        self.clock = pygame.time.Clock()
        self.running = True
        self.intro_seen = False
        self.scene = None

        from .scenes.menu import MenuScene
        from .scenes.settings import SetupScene

        self.change_scene(MenuScene(self) if self.save.setup_done else SetupScene(self))

    @staticmethod
    def _create_window(fullscreen):
        # SCALED: a janela 800x450 é ampliada em múltiplos inteiros, ideal para pixel art.
        flags = pygame.SCALED | (pygame.FULLSCREEN if fullscreen else 0)
        try:
            return pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags, vsync=1)
        except pygame.error:
            return pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags)

    def change_scene(self, scene):
        self.scene = scene
        scene.enter()

    def toggle_fullscreen(self):
        pygame.display.toggle_fullscreen()
        self.save.set("fullscreen", not self.save.fullscreen)

    def quit(self):
        self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
                return
            if event.type in (pygame.JOYDEVICEADDED, pygame.JOYDEVICEREMOVED):
                self.input.handle_device_event(event)
                continue
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                self.toggle_fullscreen()
                continue

            scene = self.scene
            pressed = set(self.input.actions_from_event(event))
            released = set(self.input.released_from_event(event))
            if pressed:
                scene.on_press(pressed)
            if released and scene is self.scene:
                scene.on_release(released)
            if scene is self.scene:
                scene.on_event(event)

    def run(self):
        while self.running:
            self.handle_events()
            if not self.running:
                break
            self.scene.update()
            self.scene.draw(self.screen)
            pygame.display.flip()
            self.clock.tick(FPS)
        pygame.quit()


def main():
    Game().run()
