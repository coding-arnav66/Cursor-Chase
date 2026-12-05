<div align="center">

# Cursor Chase

### A Cursor Survival Game Where Your Own Movement History Becomes the Enemy

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Pygame-2D_Game-success?style=for-the-badge">
  <img src="https://img.shields.io/badge/Genre-Survival-red?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge">
</p>

</div>

---

## Overview

Cursor Chase is a survival game built with Python and Pygame in which the player's mouse cursor becomes the character.

Every movement is recorded. A cursor clone follows the exact path previously taken by the player and gradually becomes faster as the game progresses. Players must survive while collecting coins, avoiding hazards, and navigating through obstacle-filled arenas.

The longer you survive, the closer your own history comes to catching you.

---

## Gameplay

The game begins with a short countdown.

Once the round starts:

- A delayed cursor clone begins following your previous path.
- Coins appear throughout the arena and increase your score.
- Irritation zones spawn periodically and become dangerous obstacles.
- Procedurally generated walls create movement constraints.

The game ends immediately if the player:

- Touches the cursor clone
- Touches an irritation zone
- Touches a wall

---

## Core Mechanics

### Cursor Clone

The clone mirrors your historic movement.

As time passes, the delay between the player and clone becomes smaller, increasing the difficulty and forcing more strategic movement decisions.

### Irritation Zones

Hazards appear regularly around recent player locations.

Once active, touching an irritation zone immediately ends the game.

### Coin Collection

Coins spawn in safe locations around the arena.

Each collected coin awards:

+10 Points

After collection, a new coin is generated elsewhere on the map.

### Procedural Obstacles

The arena contains automatically generated wall structures that create unique paths and limitations during gameplay.

---

## Scoring

Final score is calculated using:

Score = Survival Time + Coin Bonuses

Players can increase their score by surviving longer and collecting additional coins.

---

## Features

- Fullscreen gameplay
- Progressive difficulty scaling
- Cursor-based control scheme
- Delayed clone pursuit system
- Procedural obstacle generation
- Coin collection mechanics
- Hazard spawning system
- Real-time score tracking
- Built entirely with Python and Pygame

---

## Installation

Clone the repository:

git clone https://github.com/coding-arnav66/Cursor-Chase.git

Install dependencies:

pip install pygame

Run the game:

python cursor_chase.py

---

## Project Structure

Cursor-Chase
│
├── cursor_chase.py
├── cursor.png
├── coin.png
├── irritation.png
├── README.md
└── LICENSE

---

## Screenshots

Replace the placeholder below with gameplay screenshots or a GIF.

<p align="center">
    <img src="screenshots/gameplay.png" width="900">
</p>

---

## Design Philosophy

Most survival games challenge players to avoid external enemies.

Cursor Chase introduces a different concept:

The player's own actions create future threats.

Every movement made in the present contributes to the challenge that must be faced later, creating a gameplay loop built around foresight, planning, and spatial awareness.

---

## Built With

Python

Pygame

---

## License

Distributed under the MIT License.

See LICENSE for more information.
