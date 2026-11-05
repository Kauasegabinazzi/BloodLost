# BloodLost

A 2D action game set in Dracula's castle, written in Python with [Pygame](https://www.pygame.org/) and no game engine. Fight your way through five stages of bats, zombies, knights, owls and panthers, then face Dracula.

Play it on [itch.io](https://kaluhnat.itch.io).

## Features

- **Combat:** a whip attack with per-frame hitboxes and thrown knives. Jumping over an enemy scores 50 points, killing one scores 20.
- **Lives:** three hearts, with invulnerability frames after a hit, plus screen shake and a hit flash.
- **Stages:** five stages unlock as the score grows (Castle Entrance, Dark Corridors, Ancient Library, Vampire's Chamber, Dracula's Lair), each with its own background and on-screen announcement.
- **Boss fight:** at 800 points Dracula appears. The fight runs on a state machine (entrance, fighting, defeat), with fireball attacks and a health bar. Defeating him is worth 1,000 points.
- **Accessibility:** colour-vision modes for protanomaly, deuteranomaly and tritanomaly, using recoloured sprite sets. The game asks for the mode on first launch.
- **Localisation:** every menu and message in English and Portuguese.
- **Persistence:** the chosen language, colour mode and best score are saved to JSON.

## Controls

| Action | Keys |
| --- | --- |
| Move | A / D or ← / → |
| Jump | Space, W or ↑ (or click the player) |
| Whip attack | Q |
| Throw knife | E |
| Back to menu | Esc |
| Menus | W / S or ↑ / ↓ to move, Enter to select, ← / → to change a setting |

## Running the game

Requires Python 3.7 or newer.

```bash
pip install pygame
python main.py
```

## Code structure

All game code lives in `main.py`, organised in classes:

| Class | Responsibility |
| --- | --- |
| `BloodLostGame` | Game loop, screen states (menu, settings, high scores, game, game over, victory) and event handling |
| `PlayerAttackSystem`, `WhipAttack`, `KnifeProjectile` | Player combat and hitboxes |
| `BossManager`, `DraculaBattle` | Boss trigger and the boss state machine |
| `PhaseManager` | Stage progression by score |
| `LifeManager` | Hearts and damage |
| `ResourceManager`, `AnimationManager` | Loading sprites, sounds and fonts; frame animation |
| `LanguageManager`, `HighscoreManager` | Localisation, colour mode and saved data |

Assets are in `sprites/`, `music/` and `fonts/`.
