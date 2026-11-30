import pygame

from ..config import KNIFE_COOLDOWN, KNIFE_SPEED, SCREEN_WIDTH, WHIP_COOLDOWN


class Whip:
    FRAME_DURATION = 6
    # (alcance à frente do jogador, altura) por frame da animação
    REACH = [(40, 50), (95, 44), (150, 30)]

    def __init__(self):
        self.cooldown = 0
        self.frame = -1
        self.timer = 0
        self.facing = 1
        self.hit_ids = set()

    @property
    def active(self):
        return self.frame >= 0

    @property
    def ready_fraction(self):
        return 1.0 - self.cooldown / WHIP_COOLDOWN

    def start(self, facing):
        if self.cooldown > 0 or self.active:
            return False
        self.frame = 0
        self.timer = 0
        self.facing = facing
        self.cooldown = WHIP_COOLDOWN
        self.hit_ids.clear()
        return True

    def update(self):
        if self.cooldown > 0:
            self.cooldown -= 1
        if not self.active:
            return
        self.timer += 1
        if self.timer >= self.FRAME_DURATION:
            self.timer = 0
            self.frame += 1
            if self.frame >= len(self.REACH):
                self.frame = -1

    def hitbox(self, player_rect):
        if not self.active:
            return None
        reach, height = self.REACH[self.frame]
        box = pygame.Rect(0, 0, reach, height)
        box.centery = player_rect.top + 16
        if self.facing > 0:
            box.left = player_rect.right - 4
        else:
            box.right = player_rect.left + 4
        return box


class KnifeLauncher:
    def __init__(self):
        self.cooldown = 0
        self.knives = []

    @property
    def ready_fraction(self):
        return 1.0 - self.cooldown / KNIFE_COOLDOWN

    def throw(self, player_rect, facing):
        if self.cooldown > 0:
            return False
        self.knives.append(Knife(player_rect.centerx, player_rect.top + 18, facing))
        self.cooldown = KNIFE_COOLDOWN
        return True

    def update(self):
        if self.cooldown > 0:
            self.cooldown -= 1
        for knife in self.knives:
            knife.update()
        self.knives = [k for k in self.knives if k.active]

    def draw(self, surface, sprite):
        for knife in self.knives:
            knife.draw(surface, sprite)


class Knife:
    def __init__(self, x, y, direction):
        self.direction = direction
        self.rect = pygame.Rect(0, 0, 28, 10)
        self.rect.center = (x, y)
        self.x = float(self.rect.x)
        self.active = True

    def update(self):
        self.x += KNIFE_SPEED * self.direction
        self.rect.x = int(self.x)
        if self.rect.right < -20 or self.rect.left > SCREEN_WIDTH + 20:
            self.active = False

    def draw(self, surface, sprite):
        if self.direction < 0:
            sprite = pygame.transform.flip(sprite, True, False)
        surface.blit(sprite, sprite.get_rect(center=self.rect.center))
