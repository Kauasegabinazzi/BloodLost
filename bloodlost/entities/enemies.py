import math
import random

import pygame

from ..config import DIFFICULTY, ENEMY_TYPES, MIN_ENEMY_GAP, SCREEN_WIDTH

ANIM_FRAMES = 9


class Enemy:
    def __init__(self, kind, assets, x, base_speed):
        cfg = ENEMY_TYPES[kind]
        self.kind = kind
        self.assets = assets
        self.hp = cfg["hp"]
        self.x = float(x)
        self.base_y = cfg["y"]
        self.y = float(self.base_y)
        self.speed = base_speed * cfg["speed"]
        self.bob = cfg["bob"]
        self.t = random.uniform(0, 100)
        self.anim_timer = 0
        self.frame = 0
        self.flash = 0
        w, h = assets.enemy_frames(kind)[0].get_size()
        self.size = (w, h)
        self.rect = pygame.Rect(0, 0, w - 10, h - 8)
        self._sync_rect()

    def _sync_rect(self):
        self.rect.midbottom = (int(self.x + self.size[0] / 2), int(self.y + self.size[1]) - 2)

    @property
    def center(self):
        return self.rect.center

    def update(self):
        self.t += 1
        self.x -= self.speed
        if self.bob:
            self.y = self.base_y + math.sin(self.t * 0.08) * self.bob
        self.anim_timer += 1
        if self.anim_timer >= ANIM_FRAMES:
            self.anim_timer = 0
            self.frame += 1
        if self.flash > 0:
            self.flash -= 1
        self._sync_rect()

    @property
    def offscreen(self):
        return self.x < -120

    def draw(self, surface):
        frames = self.assets.enemy_frames(self.kind)
        sprite = frames[self.frame % len(frames)]
        if self.flash > 0:
            sprite = sprite.copy()
            sprite.fill((200, 200, 200), special_flags=pygame.BLEND_RGB_ADD)
        surface.blit(sprite, (int(self.x), int(self.y)))


class Spawner:
    def __init__(self):
        self.timer = 50

    def update(self, phase, enemies):
        """Devolve o tipo do inimigo a criar neste frame, ou None."""
        self.timer -= 1
        if self.timer > 0:
            return None
        # Garante um espaço mínimo entre inimigos para nunca gerar situação impossível.
        if enemies and max(e.x for e in enemies) > SCREEN_WIDTH - MIN_ENEMY_GAP:
            self.timer = 8
            return None
        settings = DIFFICULTY[phase]
        self.timer = random.randint(*settings["spawn"])
        return random.choice(settings["enemies"])


class HeartPickup:
    def __init__(self, x, y, assets):
        self.assets = assets
        self.x = float(x)
        self.y = float(y)
        self.t = 0
        self.rect = pygame.Rect(0, 0, 27, 27)
        self.life = 600

    def update(self, scroll):
        self.t += 1
        self.life -= 1
        self.x -= scroll
        self.y = min(self.y + 2.5, 270)
        self.rect.center = (int(self.x), int(self.y + math.sin(self.t * 0.1) * 4))

    @property
    def gone(self):
        return self.x < -30 or self.life <= 0

    def draw(self, surface):
        if self.life < 120 and (self.life // 6) % 2:
            return
        surface.blit(self.assets.heart(), self.rect)
