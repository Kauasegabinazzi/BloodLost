import pygame

from ..config import (
    GRAVITY_ASCEND,
    GRAVITY_DESCEND,
    GROUND_Y,
    INVULNERABLE_FRAMES,
    JUMP_BUFFER_FRAMES,
    JUMP_CUT_VELOCITY,
    JUMP_FORCE,
    PLAYER_MIN_X,
    PLAYER_SPEED,
    PLAYER_START_X,
)

HITBOX_W = 28
HITBOX_H = 56


class Player:
    def __init__(self, assets):
        self.assets = assets
        self.rect = pygame.Rect(0, 0, HITBOX_W, HITBOX_H)
        self.rect.midbottom = (PLAYER_START_X, GROUND_Y)
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.vel_y = 0.0
        self.on_ground = True
        self.facing = 1
        self.jump_buffer = 0
        self.invulnerable = 0
        self.walk_frame = 0.0

    def request_jump(self):
        """Guarda o pedido por alguns frames: apertar pouco antes de tocar o chão ainda pula."""
        self.jump_buffer = JUMP_BUFFER_FRAMES

    def bounce(self, force=-7.0):
        self.vel_y = force
        self.on_ground = False

    def hurt(self):
        self.invulnerable = INVULNERABLE_FRAMES

    def update(self, move_dir, jump_held, max_x):
        if self.invulnerable > 0:
            self.invulnerable -= 1

        if self.jump_buffer > 0:
            self.jump_buffer -= 1
            if self.on_ground:
                self.vel_y = JUMP_FORCE
                self.on_ground = False
                self.jump_buffer = 0

        # Pulo variável: soltar o botão durante a subida corta a altura.
        if not jump_held and self.vel_y < JUMP_CUT_VELOCITY:
            self.vel_y = JUMP_CUT_VELOCITY

        self.vel_y += GRAVITY_ASCEND if self.vel_y < 0 else GRAVITY_DESCEND
        self.y += self.vel_y
        if self.y + HITBOX_H >= GROUND_Y:
            self.y = GROUND_Y - HITBOX_H
            self.vel_y = 0.0
            self.on_ground = True

        if move_dir:
            self.facing = 1 if move_dir > 0 else -1
            self.x += move_dir * PLAYER_SPEED
        self.x = max(PLAYER_MIN_X, min(max_x, self.x))

        self.rect.x = round(self.x)
        self.rect.y = round(self.y)
        self.walk_frame = (self.walk_frame + 0.12) % len(self.assets.player["walk"])

    def draw(self, surface, attack_frame=None):
        if self.invulnerable > 0 and (self.invulnerable // 4) % 2:
            return

        if attack_frame is not None:
            sprite = self.assets.player["attack"][attack_frame]
            rect = sprite.get_rect(bottom=self.rect.bottom)
            # attack1/2: corpo à direita do sprite; attack3: corpo à esquerda (chicote esticado).
            if attack_frame < 2:
                rect.right = self.rect.right + 8
            else:
                rect.left = self.rect.left - 8
        elif not self.on_ground:
            sprite = self.assets.player["jump"][0]
            rect = sprite.get_rect(midbottom=self.rect.midbottom)
        else:
            sprite = self.assets.player["walk"][int(self.walk_frame)]
            rect = sprite.get_rect(midbottom=self.rect.midbottom)

        if self.facing < 0:
            sprite = pygame.transform.flip(sprite, True, False)
            offset = rect.centerx - self.rect.centerx
            rect.centerx = self.rect.centerx - offset
        surface.blit(sprite, rect)
