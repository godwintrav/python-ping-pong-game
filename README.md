# Pong Game 🏓

A classic two-player Pong game built in Python using the built-in [`turtle`](https://docs.python.org/3/library/turtle.html) graphics module. Two players control paddles on opposite sides of the screen and try to keep the ball in play — each time an opponent misses, you score a point.

## Demo

🎥 **[Watch the demo video](https://drive.google.com/file/d/18xOBQQrgJntYuxvKFxT7up9HWkBJ8mK4/view?usp=sharing)**

## Features

- Two-player local gameplay
- Live scoreboard for both players
- Ball speeds up after every paddle hit, increasing difficulty as the rally continues
- Wall bouncing and paddle collision detection
- Ball resets to the center after a point is scored

## Requirements

- Python 3 (developed with Python 3.11)
- The `turtle` module, which ships with the Python standard library (no extra installation needed)

> **Note:** `turtle` relies on Tkinter. On most systems this is included with Python, but on some Linux distributions you may need to install it separately (e.g. `sudo apt install python3-tk`).

## How to Run

From the project directory, run:

```bash
python main.py
```

A game window titled **"Pong"** will open.

## Controls

| Action       | Left Player | Right Player |
|--------------|-------------|--------------|
| Move paddle up   | `W`     | `↑` (Up arrow)   |
| Move paddle down | `S`     | `↓` (Down arrow) |

Click anywhere on the screen to close the game window.

## How to Play

- The ball bounces off the top and bottom walls.
- Hit the ball with your paddle to send it back — each successful hit makes the ball move a little faster.
- If a player fails to return the ball and it goes past their paddle, the opposing player scores a point.
- After each point, the ball resets to the center and play resumes.

## Project Structure

| File             | Description                                                        |
|------------------|--------------------------------------------------------------------|
| `main.py`        | Entry point — sets up the screen, game loop, and collision logic.  |
| `ball.py`        | `Ball` class — movement, bouncing, speed, and reset behavior.      |
| `paddle.py`      | `Paddle` class — paddle creation and up/down movement.             |
| `scoreboard.py`  | `Scoreboard` class — tracks and displays both players' scores.     |

## How It Works

- **`main.py`** creates the game screen (800×600), instantiates the two paddles, the ball, and the scoreboard, then runs the main game loop. Each loop iteration moves the ball, redraws the screen, and checks for collisions with the walls and paddles, as well as for missed shots.
- **`ball.py`** handles the ball's diagonal movement. `bounce_y()` and `bounce_x()` reverse direction on collisions, and the move speed decreases (faster updates) on each paddle hit. `reset_ball()` recenters the ball after a point.
- **`paddle.py`** defines a paddle as a stretched square turtle that moves vertically in steps of 20 pixels.
- **`scoreboard.py`** subclasses `Turtle` to render each player's score at the top of the screen and updates it whenever a point is scored.
