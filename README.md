# Asteroid Game

A simple Asteroids-style arcade game built with Python and Pygame. Fly the ship, shoot asteroids, and survive as long as you can.

![Gameplay screenshot](Assets/gameplay.png)

## Requirements

- Python 3.13 or newer
- `pygame` 2.6.1

## Installation

Clone the repository and move into the project folder:

```bash
git clone <https://github.com/tamim2763/asteroid-pygame.git>
cd asteroid-game
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the dependency:

```bash
pip install pygame==2.6.1
```

If you prefer using `uv`, you can also install dependencies with:

```bash
uv sync
```

## Run the game

From the project root, start the game with:

```bash
python main.py
```

If you are using `uv`, you can run it with:

```bash
uv run python main.py
```

## Controls

- `W` - move forward
- `S` - move backward
- `A` - rotate left
- `D` - rotate right
- `Space` - shoot
- Close the game window to quit

## Gameplay

The player ship appears in the center of the screen. Asteroids spawn over time, and the game ends if an asteroid collides with the ship. Shooting an asteroid splits it into smaller pieces until it is destroyed.

## Project Files

- `main.py` - game loop and collision handling
- `player.py` - player movement and shooting
- `asteroids.py` - asteroid behavior and splitting
- `shot.py` - bullet behavior
- `asteroidfield.py` - asteroid spawning logic
- `logger.py` - writes game state and event logs

## Logging

Each run updates `game_state.jsonl` and `game_events.jsonl` in the project root.

