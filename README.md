# Snake, Water, Gun Game

A classic **Snake, Water, Gun** game built with **Python**—a fun twist on Rock, Paper, Scissors. Play directly in the terminal against the computer, which picks a random move each round.

## Game Rules

| Matchup | Winner | Reason |
| :--- | :--- | :--- |
| Snake vs Water | **Snake** | Snake drinks the water |
| Water vs Gun | **Water** | Water sinks/douses the gun |
| Gun vs Snake | **Gun** | Gun shoots the snake |
| Same Choice | **Draw** | Both players picked the same option |

## Features
- **Interactive Input:** Enter your choice (`Snake`, `Water`, or `Gun`) directly from the terminal.
- **Random Computer Opponent:** Generates unpredictable moves using Python's built-in `random` module.
- **Rule-Based Comparison:** Automatically checks both choices against the game rules and displays Win, Lose, or Draw.
- **Instant Results:** Prints both the player's and computer's choices along with the outcome.

## Tech Stack
- **Python 3** — Core game logic and terminal I/O
- **`random` module** — Computer move selection

## How to Run
1. Clone or download this repository to your computer.
2. Open the project folder in VS Code (or any terminal).
3. Run your Python script (for example, `python main.py`) and follow the prompts on screen.

## Key Concepts Practiced
- Using Python's `random` module for computer choices
- Writing conditional logic (`if` / `elif` / `else`)
- Handling user input and displaying formatted output
- Mapping choices and outcomes cleanly
