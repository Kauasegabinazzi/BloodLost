class Scene:
    """Uma tela do jogo. O Game chama on_press/on_release/on_event, depois update e draw a cada frame."""

    music = None

    def __init__(self, game):
        self.game = game
        self.save = game.save
        self.loc = game.loc
        self.fonts = game.fonts
        self.assets = game.assets
        self.audio = game.audio
        self.input = game.input

    def enter(self):
        if self.music:
            self.audio.play_music(self.music)

    def on_press(self, actions):
        pass

    def on_release(self, actions):
        pass

    def on_event(self, event):
        pass

    def update(self):
        pass

    def draw(self, surface):
        pass
