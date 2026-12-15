# BloodLost

A 2D action game set in Dracula's castle, written in Python with [pygame-ce](https://pyga.me/) and no game engine. Fight your way through five stages of bats, zombies, knights, owls and panthers, then face Dracula.

Play it on [itch.io](https://kaluhnat.itch.io/bloodlost).

> **Fan game.** BloodLost is a free, non-commercial fan game inspired by Konami's Castlevania series. Its sprites, backgrounds and music come from Castlevania games and are © Konami. It is not affiliated with or endorsed by Konami.

![Fighting through Stage 2, Dark Corridors](docs/media/stage.gif)

## Features

- **Combat:** a whip with per-frame hitboxes and thrown knives. Stomping an enemy scores 50 points and destroying one scores 20. Knights take two knife hits.
- **Stages:** five stages unlock as the score grows. Each stage is faster, spawns enemies more often and adds new enemy types.
- **Boss fight:** at 800 points Dracula appears. He has several fireball patterns (low, high, spread). Below half health he becomes enraged, attacks faster and aims at the player. Defeating him is worth 1,000 points.
- **Game feel:** screen shake, hit-stop, particles, floating score text, variable jump height and jump buffering.
- **Lives:** three hearts, with invulnerability after a hit. Enemies sometimes drop a heart.
- **Accessibility:** colour-vision modes for protanomaly, deuteranomaly and tritanomaly, with a sprite preview. Gamepad support.
- **Localisation:** every screen in English and Portuguese.
- **Persistence:** settings, best score and stats are saved in the user's data folder.

![The Dracula boss fight](docs/media/dracula.gif)

## Controls

| Action | Keyboard | Gamepad |
| --- | --- | --- |
| Move | A / D or ← / → | Left stick / D-pad |
| Jump (hold to jump higher) | Space, W or ↑ | A |
| Whip | Z or Q | X |
| Throw knife | X or E | Y or B |
| Pause | Esc or P | Start |
| Fullscreen | F11 | |
| Menus | W / S or ↑ / ↓, Enter to select, ← / → to change a value, Esc to go back | D-pad, A, B |

## Running the game

Requires Python 3.9 or newer.

```bash
pip install -r requirements.txt
python main.py
```

## Building an executable

```bash
pip install -r requirements-dev.txt
python build.py
```

The game is written to `dist/BloodLost/`. The GitHub Actions workflow in `.github/workflows/build.yml` builds Windows and Linux versions when a `v*` tag is pushed. It can also be started by hand from the Actions tab.

## Save data

Settings and progress are stored in `save.json` in:

- Windows: `%APPDATA%\BloodLost\`
- Linux: `~/.local/share/BloodLost/`
- macOS: `~/Library/Application Support/BloodLost/`

Saves from version 1.0 (`highscore.json` and `language_settings.json` next to the game) are imported automatically on first launch.

## Code structure

```
main.py                 entry point
bloodlost/
  game.py               window, main loop, scene switching
  config.py             constants and gameplay tuning (difficulty table, enemy stats)
  paths.py              asset paths (works in PyInstaller builds) and the save folder
  save.py               settings and progress in a single JSON file
  i18n.py               all texts in English and Portuguese
  resources.py          image loading and the colour-mode asset manifest
  audio.py              streamed music and sound effects with separate volumes
  input.py              keyboard and gamepad mapped to game actions
  ui.py                 text, panels, bars and menu lists
  effects.py            screen shake, particles, floating text
  entities/             player, enemies and spawner, whip and knives, Dracula
  scenes/               setup, menu, instructions, hall of fame, settings,
                        loading, gameplay (with pause and HUD), game over, victory
```

Each screen is a `Scene` with `on_press(actions)`, `update()` and `draw(surface)`. `Game.change_scene()` switches between them. Gameplay balance (speeds, spawn rates, points, boss HP) is set in `config.py`.

Assets are in `sprites/`, `music/` and `fonts/`.

## Credits

BloodLost is a non-commercial fan game, made to study game programming. The code is original; the art and music are not.

- **Sprites, backgrounds and music:** from the Castlevania series, © Konami. All rights to these assets belong to Konami.
- **Font:** Pixeltype.

BloodLost is not affiliated with or endorsed by Konami. If you hold rights to any of these assets and want them removed, please open an issue.
