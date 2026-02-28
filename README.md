# Asteroids

A small, educational Asteroids-style game implemented with Pygame.

**Overview**
- **Description**: Player controls a ship (triangle) that can rotate, thrust forward, and shoot asteroids. Asteroids split into smaller pieces when shot.
- **Language**: Python

**Requirements**
- Python 3.10+ (or compatible)
- Pygame

Install dependencies (recommended in a virtual environment):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pygame
```

**Run**

```bash
python3 main.py
```

**Controls**
- **A / D**: Rotate ship left / right
- **W / S**: Thrust forward / backward
- **Space**: Fire (rate-limited to one shot every 0.3s)

**Gameplay details**
- Shots travel in the direction the ship is facing.
- Asteroids split into two smaller asteroids when shot (unless already at minimum size).
- The project logs events (see `game_events.jsonl`) for actions like asteroid splits and player hits.

**Key files**
- `main.py`: Game entry point and main loop
- `player.py`: Player logic, movement, and shooting
- `shot.py`: Shot sprite and movement
- `asteroid.py`: Asteroid behavior and splitting
- `astroidField.py`: Spawning and managing asteroids
- `constants.py`: Configuration constants

**Notes for developers**
- Sprite groups are used for drawing/updating; classes add themselves to groups by setting `.containers`.
- To change the shoot cooldown adjust `PLAYER_SHOT_COOLDOWN_SECONDS` in `constants.py`.
- If you want to tweak split behavior, see `Asteroid.split()` in `asteroid.py`.

Enjoy! Pull requests and improvements welcome.
