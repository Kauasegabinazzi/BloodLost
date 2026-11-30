import math
import random

import pygame

from ..config import BOSS_MAX_HP, GROUND_Y, SCREEN_WIDTH

ENTRANCE_X = 600
FIREBALL_SPEED = 5.0
ATTACK_INTERVAL = 95
ATTACK_INTERVAL_ENRAGED = 62
DEFEAT_FRAMES = 120

LOW_Y = GROUND_Y - 20
HIGH_Y = GROUND_Y - 110


class Fireball:
    def __init__(self, x, y, vx, vy, sprite):
        self.x = float(x)
        self.y = float(y)
        self.vx = vx
        self.vy = vy
        # O sprite aponta para a esquerda (180°); gira até apontar na direção do movimento.
        angle = 180 - math.degrees(math.atan2(vy, vx))
        self.sprite = pygame.transform.rotate(sprite, angle)
        self.rect = pygame.Rect(0, 0, 22, 16)
        self.active = True

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.center = (int(self.x), int(self.y))
        if self.x < -40 or self.x > SCREEN_WIDTH + 40 or self.y < -40 or self.y > GROUND_Y + 40:
            self.active = False

    def draw(self, surface):
        surface.blit(self.sprite, self.sprite.get_rect(center=self.rect.center))


class Dracula:
    """Estados: entrance -> fighting -> defeat -> dead. Abaixo de 50% de HP fica 'enraged'."""

    def __init__(self, assets):
        self.assets = assets
        self.hp = BOSS_MAX_HP
        self.max_hp = BOSS_MAX_HP
        self.state = "entrance"
        idle = assets.dracula_sprite("idle")
        self.size = idle.get_size()
        self.x = float(SCREEN_WIDTH + 20)
        self.base_y = GROUND_Y - self.size[1]
        self.y = float(self.base_y)
        self.t = 0
        self.timer = 0
        self.attack_timer = 70
        self.attack_anim = 0
        self.flash = 0
        self.invulnerable = 0
        self.enraged = False
        self.fireballs = []
        self.rect = pygame.Rect(0, 0, self.size[0] - 36, self.size[1] - 20)
        self._sync_rect()

    def _sync_rect(self):
        self.rect.midbottom = (int(self.x + self.size[0] / 2), int(self.y + self.size[1]))

    @property
    def fighting(self):
        return self.state == "fighting"

    def update(self, player_rect):
        """Atualiza e devolve uma lista de eventos ('fight_start', 'enraged', 'attack', 'dead')."""
        events = []
        self.t += 1
        if self.flash > 0:
            self.flash -= 1
        if self.invulnerable > 0:
            self.invulnerable -= 1
        if self.attack_anim > 0:
            self.attack_anim -= 1

        if self.state == "entrance":
            if self.x > ENTRANCE_X:
                self.x -= 3
            else:
                self.timer += 1
                if self.timer > 40:
                    self.state = "fighting"
                    events.append("fight_start")
        elif self.state == "fighting":
            if self.enraged:
                self.y = self.base_y - 20 + math.sin(self.t * 0.05) * 20
            self.attack_timer -= 1
            if self.attack_timer <= 0:
                self._attack(player_rect)
                self.attack_timer = ATTACK_INTERVAL_ENRAGED if self.enraged else ATTACK_INTERVAL
                events.append("attack")
        elif self.state == "defeat":
            self.timer += 1
            self.flash = 4 if (self.timer // 6) % 2 else 0
            self.y += 0.6
            if self.timer >= DEFEAT_FRAMES:
                self.state = "dead"
                events.append("dead")

        for fireball in self.fireballs:
            fireball.update()
        self.fireballs = [f for f in self.fireballs if f.active]
        self._sync_rect()
        return events

    def _mouth(self):
        return self.x + 10, self.y + self.size[1] * 0.35

    def _shoot(self, y, vx, vy):
        mx, _ = self._mouth()
        self.fireballs.append(Fireball(mx, y, vx, vy, self.assets.fireball))

    def _attack(self, player_rect):
        self.attack_anim = 40
        mx, my = self._mouth()
        patterns = ["low", "high", "spread"]
        if self.enraged:
            patterns += ["aimed", "aimed", "burst"]
        pattern = random.choice(patterns)
        if pattern == "low":
            self._shoot(LOW_Y, -FIREBALL_SPEED, 0)
        elif pattern == "high":
            self._shoot(HIGH_Y, -FIREBALL_SPEED, 0)
        elif pattern == "spread":
            for vy in (-1.1, 0.0, 1.1):
                self._shoot(my, -FIREBALL_SPEED, vy)
        else:
            dx = player_rect.centerx - mx
            dy = player_rect.centery - my
            dist = max(1.0, math.hypot(dx, dy))
            speed = FIREBALL_SPEED + 0.8
            base = math.atan2(dy, dx)
            angles = (base,) if pattern == "aimed" else (base - 0.18, base, base + 0.18)
            for a in angles:
                self._shoot(my, math.cos(a) * speed, math.sin(a) * speed)

    def take_damage(self, amount):
        """Retorna (acertou, ficou_furioso)."""
        if self.state != "fighting" or self.invulnerable > 0:
            return False, False
        self.hp = max(0, self.hp - amount)
        self.flash = 10
        self.invulnerable = 20
        became_enraged = False
        if not self.enraged and self.hp <= self.max_hp // 2:
            self.enraged = True
            became_enraged = True
        if self.hp <= 0:
            self.state = "defeat"
            self.timer = 0
            self.fireballs.clear()
        return True, became_enraged

    def hits_player(self, player_rect):
        if self.state != "fighting":
            return False
        for fireball in self.fireballs:
            if fireball.rect.colliderect(player_rect):
                fireball.active = False
                return True
        return self.rect.colliderect(player_rect)

    def draw(self, surface):
        for fireball in self.fireballs:
            fireball.draw(surface)
        sprite = self.assets.dracula_sprite("attack" if self.attack_anim > 0 else "idle")
        if self.flash > 0:
            sprite = sprite.copy()
            sprite.fill((255, 255, 255), special_flags=pygame.BLEND_RGB_ADD)
        elif self.enraged and (self.t // 10) % 2:
            sprite = sprite.copy()
            sprite.fill((70, 0, 0), special_flags=pygame.BLEND_RGB_ADD)
        surface.blit(sprite, sprite.get_rect(midbottom=(self.rect.centerx, int(self.y + self.size[1]))))
