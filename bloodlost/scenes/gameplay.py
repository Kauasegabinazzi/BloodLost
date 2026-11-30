import random

import pygame

from ..config import (
    BLOOD,
    BOSS_KNIFE_DAMAGE,
    BOSS_TRIGGER,
    BOSS_WHIP_DAMAGE,
    COMBO_WINDOW,
    DIFFICULTY,
    GOLD,
    GREEN,
    HEART_DROP_CHANCE,
    HITSTOP_FRAMES,
    HUD_BG,
    HUD_TOP,
    LIGHT_GRAY,
    MAX_LIVES,
    PHASE_THRESHOLDS,
    PLAYER_MAX_X_RUNNER,
    POINTS_BOSS_DEFEAT,
    POINTS_KILL_ENEMY,
    POINTS_STOMP_ENEMY,
    RED,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    WHITE,
    WORLD_HEIGHT,
    YELLOW,
)
from ..effects import FloatingText, Particles, ScreenShake
from ..entities.boss import Dracula
from ..entities.enemies import Enemy, HeartPickup, Spawner
from ..entities.player import Player
from ..entities.weapons import KnifeLauncher, Whip
from ..input import BACK, CONFIRM, DOWN, JUMP, KNIFE, LEFT, PAUSE, RIGHT, UP, WHIP
from .. import ui
from .base import Scene

BG_SCROLL = 2.0
BANNER_FRAMES = 150
DEATH_FRAMES = 70
VICTORY_FRAMES = 200
PAUSE_OPTIONS = ["pause_resume", "pause_restart", "pause_settings", "pause_menu"]


def phase_for(score):
    phase = 0
    for i, threshold in enumerate(PHASE_THRESHOLDS):
        if score >= threshold:
            phase = i
    return phase


class GameplayScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.world = pygame.Surface((SCREEN_WIDTH, WORLD_HEIGHT))
        self.player = Player(self.assets)
        self.whip = Whip()
        self.knives = KnifeLauncher()
        self.enemies = []
        self.pickups = []
        self.spawner = Spawner()
        self.boss = None
        self.boss_defeated = False

        self.score = 0
        self.kills = 0
        self.stomps = 0
        self.frames = 0
        self.lives = MAX_LIVES
        self.phase = 0
        self.best_at_start = self.save.highscore

        self.bg_x = 0.0
        self.shake = ScreenShake()
        self.particles = Particles()
        self.floaters = FloatingText()
        self.hitstop = 0
        self.combo = 0
        self.combo_timer = 0

        self.state = "playing"
        self.end_timer = 0
        self.banner = None
        self.show_banner(self.loc.get("phase_banner", 1), self.loc.phase_name(0))

        self.paused = False
        self.pause_index = 0

    # ---------------------------------------------------------------- cena

    def enter(self):
        if self.state == "playing":
            self.audio.play_music("boss" if self.boss else "stage")
        if self.paused:
            self.audio.pause_music(True)

    def on_press(self, actions):
        if self.paused:
            self.on_press_paused(actions)
            return
        if self.state != "playing":
            return
        if PAUSE in actions:
            self.set_paused(True)
            return
        if JUMP in actions:
            self.player.request_jump()
        if WHIP in actions and self.whip.start(self.player.facing):
            self.audio.play("whip")
        if KNIFE in actions and self.knives.throw(self.player.rect, self.player.facing):
            self.audio.play("knife")

    def on_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not self.paused:
            self.player.request_jump()

    def on_press_paused(self, actions):
        if UP in actions:
            self.pause_index = (self.pause_index - 1) % len(PAUSE_OPTIONS)
        elif DOWN in actions:
            self.pause_index = (self.pause_index + 1) % len(PAUSE_OPTIONS)
        elif PAUSE in actions or BACK in actions:
            self.set_paused(False)
        elif CONFIRM in actions:
            choice = PAUSE_OPTIONS[self.pause_index]
            if choice == "pause_resume":
                self.set_paused(False)
            elif choice == "pause_restart":
                self.audio.pause_music(False)
                self.game.change_scene(GameplayScene(self.game))
            elif choice == "pause_settings":
                from .settings import SettingsScene

                self.game.change_scene(
                    SettingsScene(self.game, on_back=lambda: self.game.change_scene(self), music=None)
                )
            elif choice == "pause_menu":
                from .menu import MenuScene

                self.audio.pause_music(False)
                self.game.change_scene(MenuScene(self.game))

    def set_paused(self, paused):
        self.paused = paused
        self.pause_index = 0
        self.audio.pause_music(paused)

    # ---------------------------------------------------------------- lógica

    def show_banner(self, title, subtitle="", color=GOLD):
        self.banner = {"title": title, "subtitle": subtitle, "color": color, "timer": BANNER_FRAMES}

    def update(self):
        if self.paused:
            return
        self.shake.update()
        if self.banner:
            self.banner["timer"] -= 1
            if self.banner["timer"] <= 0:
                self.banner = None
        if self.hitstop > 0:
            self.hitstop -= 1
            return

        self.particles.update(0 if self.boss else BG_SCROLL)
        self.floaters.update()

        if self.state == "dying":
            self.end_timer -= 1
            if self.end_timer <= 0:
                self.finish(victory=False)
            return
        if self.state == "victory":
            self.end_timer -= 1
            if self.end_timer % 12 == 0:
                self.particles.burst(random.randint(100, 700), random.randint(40, 200), GOLD, 16, 4, 50, 3)
            if self.end_timer <= 0:
                self.finish(victory=True)
            return

        self.frames += 1
        self.update_player()
        self.update_enemies()
        self.update_weapons()
        self.update_pickups()
        if self.boss:
            self.update_boss()
        elif self.score >= BOSS_TRIGGER and not self.boss_defeated:
            self.start_boss()
        else:
            self.update_phase()

        if self.combo_timer > 0:
            self.combo_timer -= 1
            if self.combo_timer == 0:
                self.combo = 0

    def update_player(self):
        move = int(self.input.held(RIGHT)) - int(self.input.held(LEFT))
        max_x = SCREEN_WIDTH - self.player.rect.w - 10 if self.boss else PLAYER_MAX_X_RUNNER
        self.player.update(move, self.input.held(JUMP), max_x)
        if not self.boss:
            self.bg_x += BG_SCROLL

    def update_enemies(self):
        if not self.boss:
            kind = self.spawner.update(self.phase, self.enemies)
            if kind:
                x = SCREEN_WIDTH + random.randint(10, 80)
                self.enemies.append(Enemy(kind, self.assets, x, DIFFICULTY[self.phase]["speed"]))

        for enemy in self.enemies:
            enemy.update()
        self.enemies = [e for e in self.enemies if not e.offscreen]

        for enemy in list(self.enemies):
            if not self.player.rect.colliderect(enemy.rect):
                continue
            falling_onto = self.player.vel_y > 0 and self.player.rect.bottom <= enemy.rect.centery + 10
            if falling_onto:
                self.stomps += 1
                self.kill_enemy(enemy, POINTS_STOMP_ENEMY)
                self.player.bounce()
            elif self.player.invulnerable == 0:
                self.remove_enemy(enemy)
                self.damage_player()

    def update_weapons(self):
        self.whip.update()
        self.knives.update()

        hitbox = self.whip.hitbox(self.player.rect)
        if hitbox:
            for enemy in list(self.enemies):
                if id(enemy) not in self.whip.hit_ids and hitbox.colliderect(enemy.rect):
                    self.whip.hit_ids.add(id(enemy))
                    self.kill_enemy(enemy, POINTS_KILL_ENEMY)
                    self.hitstop = HITSTOP_FRAMES
            if self.boss and "boss" not in self.whip.hit_ids and hitbox.colliderect(self.boss.rect):
                if self.hit_boss(BOSS_WHIP_DAMAGE):
                    self.whip.hit_ids.add("boss")

        for knife in self.knives.knives:
            for enemy in list(self.enemies):
                if knife.rect.colliderect(enemy.rect):
                    knife.active = False
                    enemy.hp -= 1
                    if enemy.hp <= 0:
                        self.kill_enemy(enemy, POINTS_KILL_ENEMY)
                    else:
                        enemy.flash = 8
                        self.audio.play("hit")
                        self.particles.burst(*knife.rect.center, (230, 230, 230), 6, 2, 15, 2)
                    break
            if knife.active and self.boss and knife.rect.colliderect(self.boss.rect) and self.boss.fighting:
                knife.active = False
                self.hit_boss(BOSS_KNIFE_DAMAGE)

    def update_pickups(self):
        scroll = 0 if self.boss else BG_SCROLL
        for pickup in self.pickups:
            pickup.update(scroll)
            if pickup.rect.colliderect(self.player.rect) and self.lives < MAX_LIVES:
                self.lives += 1
                pickup.life = 0
                self.floaters.add(self.loc.get("life_up"), *pickup.rect.midtop, GREEN)
                self.particles.burst(*pickup.rect.center, (255, 80, 110), 14, 2.5, 30, 2)
        self.pickups = [p for p in self.pickups if not p.gone]

    def update_phase(self):
        new_phase = phase_for(self.score)
        if new_phase != self.phase:
            self.phase = new_phase
            self.show_banner(self.loc.get("phase_banner", new_phase + 1), self.loc.phase_name(new_phase))

    def start_boss(self):
        self.phase = len(PHASE_THRESHOLDS) - 1
        self.boss = Dracula(self.assets)
        for enemy in self.enemies:
            self.particles.burst(*enemy.center, (120, 120, 140), 10, 2.5, 25, 3)
        self.enemies.clear()
        self.show_banner(self.loc.get("boss_approaching"), self.loc.get("boss_name"), RED)
        self.audio.play_music("boss")
        self.shake.add(0.5)

    def update_boss(self):
        events = self.boss.update(self.player.rect)
        if "fight_start" in events:
            self.shake.add(0.6)
        if "dead" in events:
            self.boss_defeated = True
            self.score += POINTS_BOSS_DEFEAT
            self.floaters.add(f"+{POINTS_BOSS_DEFEAT}", self.boss.rect.centerx, self.boss.rect.top, GOLD, 90)
            self.boss = None
            self.state = "victory"
            self.end_timer = VICTORY_FRAMES
            self.show_banner(self.loc.get("boss_defeated"), "", GOLD)
            self.audio.stop_music(800)
            return
        if self.player.invulnerable == 0 and self.boss.hits_player(self.player.rect):
            self.damage_player()

    def hit_boss(self, damage):
        hit, enraged = self.boss.take_damage(damage)
        if not hit:
            return False
        self.audio.play("hit")
        self.hitstop = HITSTOP_FRAMES
        self.shake.add(0.35)
        self.particles.burst(*self.boss.rect.center, BLOOD, 14, 3.5, 30, 3)
        if enraged:
            self.show_banner(self.loc.get("boss_enraged"), "", RED)
            self.shake.add(0.6)
        if self.boss.state == "defeat":
            self.audio.play("scream")
            self.shake.add(1.0)
        return True

    def kill_enemy(self, enemy, points):
        self.remove_enemy(enemy)
        self.kills += 1
        self.score += points
        self.combo += 1
        self.combo_timer = COMBO_WINDOW
        self.audio.play("hit")
        self.shake.add(0.2)
        self.particles.burst(*enemy.center, BLOOD, 14, 3.0, 32, 3)
        self.floaters.add(f"+{points}", enemy.rect.centerx, enemy.rect.top, YELLOW)
        if self.lives < MAX_LIVES and random.random() < HEART_DROP_CHANCE:
            self.pickups.append(HeartPickup(enemy.rect.centerx, enemy.rect.centery, self.assets))

    def remove_enemy(self, enemy):
        if enemy in self.enemies:
            self.enemies.remove(enemy)
            self.particles.burst(*enemy.center, (120, 120, 140), 6, 2, 20, 2)

    def damage_player(self):
        self.lives -= 1
        self.player.hurt()
        self.hitstop = 8
        self.shake.add(0.7)
        self.combo = 0
        self.particles.burst(*self.player.rect.center, (220, 30, 40), 18, 3.5, 35, 3)
        if self.lives <= 0:
            self.state = "dying"
            self.end_timer = DEATH_FRAMES
            self.audio.stop_music(500)
            self.audio.play("game_over")
            self.particles.burst(*self.player.rect.center, (220, 30, 40), 40, 5, 60, 4)

    def finish(self, victory):
        from .results import GameOverScene, VictoryScene

        new_record = self.save.submit_run(self.score, self.kills, self.phase, self.boss_defeated)
        stats = {
            "score": self.score,
            "kills": self.kills,
            "stomps": self.stomps,
            "phase": self.phase,
            "frames": self.frames,
            "boss_defeated": self.boss_defeated,
            "new_record": new_record,
        }
        scene = VictoryScene if victory else GameOverScene
        self.game.change_scene(scene(self.game, stats))

    # ---------------------------------------------------------------- desenho

    def draw(self, surface):
        world = self.world
        background = self.assets.background(4 if self.boss or self.state == "victory" else self.phase)
        width = background.get_width()
        offset = int(self.bg_x) % width
        world.blit(background, (-offset, 0))
        if width - offset < SCREEN_WIDTH:
            world.blit(background, (width - offset, 0))

        for pickup in self.pickups:
            pickup.draw(world)
        for enemy in self.enemies:
            enemy.draw(world)
        if self.boss:
            self.boss.draw(world)
        self.knives.draw(world, self.assets.knife)
        if self.state != "dying":
            attack_frame = self.whip.frame if self.whip.active else None
            self.player.draw(world, attack_frame)
        self.particles.draw(world)
        self.floaters.draw(world, self.fonts["small"], ui.draw_text)
        self.draw_banner(world)
        if self.combo > 1:
            color = (255, 100, 100) if self.combo >= 5 else (255, 200, 100)
            ui.draw_text(world, self.fonts["medium"], self.loc.get("combo", self.combo), color, center=(SCREEN_WIDTH // 2, 30))

        surface.fill((0, 0, 0))
        dx, dy = self.shake.offset()
        surface.blit(world, (int(dx), int(dy)))
        self.draw_hud(surface)

        if self.paused:
            self.draw_pause(surface)

    def draw_banner(self, world):
        if not self.banner:
            return
        t = self.banner["timer"]
        alpha = min(255, t * 8, (BANNER_FRAMES - t) * 12)
        box = pygame.Rect(0, 0, 440, 78 if self.banner["subtitle"] else 52)
        box.center = (SCREEN_WIDTH // 2, 105)
        panel = pygame.Surface(box.size, pygame.SRCALPHA)
        panel.fill((0, 0, 0, min(180, alpha)))
        world.blit(panel, box)
        title_y = box.top + 26
        ui.draw_text(world, self.fonts["large"], self.banner["title"], self.banner["color"], alpha=alpha, center=(box.centerx, title_y))
        if self.banner["subtitle"]:
            ui.draw_text(world, self.fonts["medium"], self.banner["subtitle"], WHITE, alpha=alpha, center=(box.centerx, title_y + 32))

    def draw_hud(self, surface):
        hud = pygame.Rect(0, HUD_TOP, SCREEN_WIDTH, SCREEN_HEIGHT - HUD_TOP)
        surface.fill(HUD_BG, hud)
        pygame.draw.line(surface, BLOOD, (0, HUD_TOP), (SCREEN_WIDTH, HUD_TOP), 3)
        pygame.draw.line(surface, (60, 10, 20), (0, HUD_TOP + 4), (SCREEN_WIDTH, HUD_TOP + 4), 1)
        top = HUD_TOP + 14

        ui.draw_text(surface, self.fonts["large"], self.loc.get("hud_score", self.score), WHITE, topleft=(18, top))
        if self.score > self.best_at_start and self.best_at_start > 0:
            if (self.frames // 20) % 2 == 0:
                ui.draw_text(surface, self.fonts["small"], self.loc.get("new_record"), GOLD, topleft=(18, top + 42))
        else:
            best = max(self.best_at_start, self.score)
            ui.draw_text(surface, self.fonts["small"], self.loc.get("hud_best", best), GOLD, topleft=(18, top + 42))

        center = SCREEN_WIDTH // 2
        bar_rect = pygame.Rect(center - 130, top + 34, 260, 12)
        if self.boss:
            ui.draw_text(surface, self.fonts["medium"], self.loc.get("boss_name"), RED, center=(center, top + 12))
            ui.bar(surface, bar_rect, self.boss.hp / self.boss.max_hp, (200, 20, 30))
            ui.draw_text(surface, self.fonts["tiny"], f"HP {self.boss.hp}/{self.boss.max_hp}", LIGHT_GRAY, center=(center, top + 66))
        else:
            ui.draw_text(
                surface, self.fonts["small"],
                self.loc.get("hud_phase", self.phase + 1, self.loc.phase_name(self.phase)),
                YELLOW, center=(center, top + 12),
            )
            start = PHASE_THRESHOLDS[self.phase]
            if self.boss_defeated:
                goal = start
                caption = self.loc.get("boss_defeated")
            elif self.phase + 1 < len(PHASE_THRESHOLDS):
                goal = PHASE_THRESHOLDS[self.phase + 1]
                caption = self.loc.get("hud_next_phase", max(0, goal - self.score))
            else:
                goal = BOSS_TRIGGER
                caption = self.loc.get("hud_boss_in", max(0, goal - self.score))
            fraction = (self.score - start) / max(1, goal - start) if goal > start else 1.0
            ui.bar(surface, bar_rect, fraction, (180, 140, 40))
            ui.draw_text(surface, self.fonts["tiny"], caption, LIGHT_GRAY, center=(center, top + 66))

        heart_w = self.assets.empty_heart.get_width()
        x = SCREEN_WIDTH - 18 - MAX_LIVES * (heart_w + 6)
        for i in range(MAX_LIVES):
            sprite = self.assets.heart() if i < self.lives else self.assets.empty_heart
            surface.blit(sprite, (x + i * (heart_w + 6), top))
        self.draw_cooldown(surface, self.loc.get("hud_whip"), self.whip.ready_fraction, top + 44)
        self.draw_cooldown(surface, self.loc.get("hud_knife"), self.knives.ready_fraction, top + 70)

    def draw_cooldown(self, surface, label, fraction, y):
        ready = fraction >= 1.0
        color = GREEN if ready else (120, 120, 120)
        ui.draw_text(surface, self.fonts["tiny"], label, color, shadow=False, midright=(SCREEN_WIDTH - 98, y))
        ui.bar(surface, pygame.Rect(SCREEN_WIDTH - 88, y - 4, 70, 8), fraction, (90, 200, 90) if ready else (160, 160, 160))

    def draw_pause(self, surface):
        ui.dim(surface, 170)
        box = pygame.Rect(0, 0, 340, 260)
        box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        ui.panel(surface, box)
        ui.draw_text(surface, self.fonts["large"], self.loc.get("paused"), RED, center=(box.centerx, box.top + 38))
        labels = [self.loc.get(o) for o in PAUSE_OPTIONS]
        ui.menu_list(surface, self.fonts["medium"], labels, self.pause_index, box.centerx, box.top + 100, 42)
