# Snakes and Ladders Game 

A Python implementation of the classic board game with pathfinding algorithms, built as part of a Introduction to Computer Science in Python course at Ben-Gurion University.

## Overview

This project implements the traditional Snakes and Ladders game with custom-built linked list data structures. Players roll dice to advance across the board, climbing ladders to jump ahead and sliding down snakes. The game also includes a recursive algorithm to find the shortest path to victory.

## Features

### Game Mechanics
-  **Dice rolling** — random 1-6 roll each turn
-  **Ladders** — jump forward to a higher cell
-  **Snakes** — slide backward to a lower cell
-  **Multiplayer** — supports 2+ players
-  **Win condition** — first player to reach the final cell wins
-  **Collision handling** — if two players land on same cell, older player moves back to start

### Advanced Features
-  **Shortest path solver** — recursive algorithm finds optimal route
-  **Custom board generation** — configurable width, height, snakes, and ladders
-  **Input validation** — ensures valid board configurations

## Data Structures Implemented

### Linked List Board (`Cell`)
- Each cell is a **node** in a singly linked list
- **Attributes:**
  - `position` — cell number (1 to board size)
  - `cell_type` — "R" (regular), "L" (ladder), or "S" (snake)
  - `next` — pointer to adjacent cell
  - `leap` — pointer to destination cell (for ladders/snakes)

### Board Structure
- **Grid layout:** `width × height` cells
- **Validation:** width ≥ 5, height ≥ width
- **Snakes and ladders:** no duplicates, no overlapping destinations

## Shortest Path Algorithm

The game includes a **recursive backtracking** algorithm to find the shortest path from start to finish:

```python
def shortest_path_rec(cur_cell, path, visited, goal):
    if cur_cell.position == goal:
        return path + [cur_cell.position]
    
    visited.append(cur_cell)
    path.append(cur_cell.position)
    
    shortest_path = None
    
    # Try moving without using ladder/snake
    path_without_leap = shortest_path_rec(next_cell, path[:], visited[:], goal)
    
    # Try using ladder/snake if available
    if next_cell.leap:
        path_with_leap = shortest_path_rec(leap_cell, path[:], visited[:], goal)
        # Choose shorter path
        if path_with_leap and (not shortest_path or len(path_with_leap) < len(shortest_path)):
            shortest_path = path_with_leap
    
    return shortest_path
```

**Key concepts:**
- Explores all possible routes (with/without using ladders or snakes)
- Uses backtracking to avoid revisiting cells
- Returns the path with minimum steps

## Project Structure

```
├── Game.py             # Main game loop and pathfinding
├── Board.py            # Board initialization and linked list creation
├── Cell.py             # Cell node with leap functionality
├── Player.py           # Player movement logic
├── Dice.py             # Random dice roller
└── CellUpdateError.py  # Custom exception for invalid cell updates
```

## How to Run

**Requirements:** Python 3.7+

### Play a Game
```python
from Game import Game

# Create game: width=5, height=5, 2 snakes & 3 ladders
game = Game(
    board_width=5,
    board_height=5,
    snakes_ladders={
        'L': {3: 9, 5: 11, 6: 24},  # Ladders: start -> end
        'S': {20: 4, 16: 2, 18: 10}  # Snakes: start -> end
    },
    game_players=["Alice", "Bob"]
)

# Run the game
winner, turns = game.run_game()
print(f"{winner.name} won in {turns} turns!")
```

### Find Shortest Path
```python
path = game.solve()
print(f"Shortest path: {path}")
# Example output: [1, 2, 3, 9, 10, 11, ..., 25]
```

## Example Gameplay

```
Game Board:
[21][22][23][24][25]
[20][19][18][17][16]
[S20->04][L06->24]
[11][12][13][14][15]
[10][09][08][07][06]
[L05->11][L03->09]
[01][02][03][04][05]

Starting the game!
Alice rolled a 4.
Player(name=Alice, position=4:R->)
Bob rolled a 6.
Player(name=Bob, position=L06->24)  # Bob lands on ladder and jumps to 24!
...
Bob reached the end and wins!
```

## Input Validation

### Board Constraints
-  Width must be ≥ 5
-  Height must be ≥ width
-  Snakes must go down (start > end)
-  Ladders must go up (start < end)
-  No duplicate start or end positions
-  No ladder/snake ending where another starts

### Error Handling
```python
raise TypeError("board_width must be an integer")
raise ValueError("Width must be at least 5")
raise CellUpdateError("Cannot update leap for regular cell")
```

## Algorithms Demonstrated

### Recursive Backtracking (Pathfinding)
- Explores all possible paths
- Prunes visited nodes to avoid cycles
- Returns globally optimal solution

### Linked List Traversal
- Sequential cell advancement
- Leap pointer following for snakes/ladders

### Greedy Movement (Game Play)
- Players always move forward by dice roll
- Automatically use ladders/snakes when landing on them

## OOP Concepts

- **Encapsulation** — Board manages internal linked list
- **Composition** — Game contains Board, Players, Dice
- **Iterator Protocol** — Board implements `__iter__` and `__next__`
- **Custom Exceptions** — `CellUpdateError` for domain-specific errors
- **Validation** — comprehensive input checking in constructors

## Technologies

- Python 3
- Object-Oriented Programming
- Linked Lists (custom implementation)
- Recursive algorithms (backtracking)

## Course

Introduction to Computer Science in Python — Ben-Gurion University of the Negev
