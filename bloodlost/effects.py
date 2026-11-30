import math
import random

import pygame


class ScreenShake:
    """Tremor por 'trauma': cada impacto soma trauma e ele decai com o tempo."""

    def __init__(self, max_offset=10, decay=0.06):
        self.trauma = 0.0
        self.max_offset = max_offset
        self.decay = decay

    def add(self, amount):
        self.trauma = min(1.0, self.trauma + amount)

    def update(self):
        self.trauma = max(0.0, self.trauma - self.decay)

    def offset(self):
        if self.trauma <= 0:
            return 0, 0
        power = self.trauma * self.trauma * self.max_offset
        return (random.uniform(-power, power), random.uniform(-power, power))


class Particles:
    def __init__(self):
        self.items = []

    def burst(self, x, y, color, count=12, speed=3.0, life=30, size=3, gravity=0.15):
        for _ in range(count):
            angle = random.uniform(0, math.tau)
            magnitude = random.uniform(speed * 0.3, speed)
            self.items.append(
                {
                    "x": x,
                    "y": y,
                    "vx": math.cos(angle) * magnitude,
                    "vy": math.sin(angle) * magnitude - 1.0,
                    "life": random.randint(life // 2, life),
                    "max_life": life,
                    "size": random.randint(max(1, size - 1), size + 1),
                    "color": color,
                    "gravity": gravity,
                }
            )

    def update(self, scroll=0.0):
        alive = []
        for p in self.items:
            p["x"] += p["vx"] - scroll
            p["y"] += p["vy"]
            p["vy"] += p["gravity"]
            p["life"] -= 1
            if p["life"] > 0:
                alive.append(p)
        self.items = alive

    def draw(self, surface):
        for p in self.items:
            size = max(1, int(p["size"] * p["life"] / p["max_life"]) + 1)
            pygame.draw.rect(surface, p["color"], (int(p["x"]), int(p["y"]), size, size))


class FloatingText:
    """Textos que sobem e somem (+50, +1 VIDA...)."""

    def __init__(self):
        self.items = []

    def add(self, text, x, y, color, life=45):
        self.items.append({"text": text, "x": x, "y": y, "color": color, "life": life, "max": life})

    def update(self):
        for t in self.items:
            t["y"] -= 0.8
            t["life"] -= 1
        self.items = [t for t in self.items if t["life"] > 0]

    def draw(self, surface, font, draw_text):
        for t in self.items:
            alpha = int(255 * t["life"] / t["max"])
            draw_text(surface, font, t["text"], t["color"], alpha=alpha, center=(int(t["x"]), int(t["y"])))
