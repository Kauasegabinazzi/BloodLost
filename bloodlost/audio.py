import sys

import pygame

from .paths import asset

MUSIC = {
    "menu": "music/main-menu.mp3",
    "loading": "music/Loading.mp3",
    "stage": "music/Marble Gallery.mp3",
    "boss": "music/Prologue.mp3",
}

SFX = {
    "whip": ("music/whip.mp3", 0.7),
    "hit": ("music/whipHit.mp3", 0.6),
    "knife": ("music/knife.mp3", 0.5),
    "game_over": ("music/game-over-deep-male-voice-clip-352695.mp3", 1.0),
    "scream": ("music/screaming-101soundboards.mp3", 0.6),
}


class Audio:
    """Música em streaming (pygame.mixer.music) e efeitos com volume base por som."""

    def __init__(self, save):
        self.save = save
        self.enabled = True
        self.current_music = None
        self.sounds = {}
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
        except pygame.error as e:
            print(f"[audio] Áudio desativado: {e}", file=sys.stderr)
            self.enabled = False
            return
        for name, (path, base) in SFX.items():
            try:
                self.sounds[name] = (pygame.mixer.Sound(asset(path)), base)
            except (pygame.error, FileNotFoundError) as e:
                print(f"[audio] Faltando {path}: {e}", file=sys.stderr)
        self.apply_volumes()

    def apply_volumes(self):
        if not self.enabled:
            return
        pygame.mixer.music.set_volume(self.save.music_volume)
        for sound, base in self.sounds.values():
            sound.set_volume(base * self.save.sfx_volume)

    def play_music(self, name, loops=-1):
        if not self.enabled or self.current_music == name:
            return
        try:
            pygame.mixer.music.load(asset(MUSIC[name]))
            pygame.mixer.music.set_volume(self.save.music_volume)
            pygame.mixer.music.play(loops, fade_ms=400)
            self.current_music = name
        except (pygame.error, FileNotFoundError) as e:
            print(f"[audio] Erro na música {name}: {e}", file=sys.stderr)
            self.current_music = None

    def stop_music(self, fade_ms=300):
        if self.enabled:
            pygame.mixer.music.fadeout(fade_ms)
        self.current_music = None

    def pause_music(self, paused):
        if self.enabled:
            if paused:
                pygame.mixer.music.pause()
            else:
                pygame.mixer.music.unpause()

    def play(self, name):
        if name in self.sounds:
            self.sounds[name][0].play()
