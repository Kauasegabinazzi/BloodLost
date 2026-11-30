VERSION = "1.1.0"

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 450
WORLD_HEIGHT = 330
HUD_TOP = WORLD_HEIGHT
FPS = 60

GROUND_Y = 310
PLAYER_START_X = 260
PLAYER_SPEED = 4
PLAYER_MIN_X = 20
PLAYER_MAX_X_RUNNER = 520

JUMP_FORCE = -9
JUMP_CUT_VELOCITY = -4
GRAVITY_ASCEND = 0.4
GRAVITY_DESCEND = 0.8
JUMP_BUFFER_FRAMES = 8
INVULNERABLE_FRAMES = 120

BACKGROUND_SCALE = 1.5
HERO_SCALE = 2
ENEMY_SCALE = 2
HEART_SCALE = 3

MAX_LIVES = 3
HEART_DROP_CHANCE = 0.06

KNIFE_COOLDOWN = 20
KNIFE_SPEED = 10
WHIP_COOLDOWN = 30
COMBO_WINDOW = 120
HITSTOP_FRAMES = 4

PHASE_THRESHOLDS = [0, 200, 400, 600, 800]
BOSS_TRIGGER = 800

POINTS_STOMP_ENEMY = 50
POINTS_KILL_ENEMY = 20
POINTS_BOSS_DEFEAT = 1000

ENEMY_TYPES = {
    "bat": {"y": 255, "speed": 1.0, "hp": 1, "bob": 6},
    "zombie": {"y": 248, "speed": 0.8, "hp": 1, "bob": 0},
    "knight": {"y": 250, "speed": 0.75, "hp": 2, "bob": 0},
    "owl": {"y": 150, "speed": 1.1, "hp": 1, "bob": 30},
    "bat1": {"y": 255, "speed": 1.15, "hp": 1, "bob": 10},
    "panther": {"y": 278, "speed": 1.45, "hp": 1, "bob": 0},
}

DIFFICULTY = [
    {"speed": 4.5, "spawn": (85, 120), "enemies": ["bat", "zombie"]},
    {"speed": 5.0, "spawn": (75, 110), "enemies": ["bat", "zombie", "knight"]},
    {"speed": 5.5, "spawn": (65, 100), "enemies": ["bat", "zombie", "knight", "owl"]},
    {"speed": 6.0, "spawn": (58, 90), "enemies": ["bat", "zombie", "knight", "owl", "bat1"]},
    {"speed": 6.5, "spawn": (52, 80), "enemies": list(ENEMY_TYPES)},
]
MIN_ENEMY_GAP = 170

BOSS_MAX_HP = 25
BOSS_WHIP_DAMAGE = 2
BOSS_KNIFE_DAMAGE = 1

COLORBLIND_ORDER = ["normal", "protanomalia", "deuteranomalia", "tritanomalia"]
LANGUAGES = ["pt", "en"]

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 50, 50)
BLOOD = (150, 15, 25)
YELLOW = (255, 255, 100)
GOLD = (255, 215, 0)
GRAY = (200, 200, 200)
LIGHT_GRAY = (150, 150, 150)
DARK_GRAY = (100, 100, 100)
GREEN = (100, 255, 100)
HUD_BG = (14, 8, 14)
