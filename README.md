# 🧱 Python Tetris (Pygame)

A clean, lightweight implementation of the classic **Tetris** puzzle game built with Python and **Pygame**. It features a crisp white-grid aesthetic, custom piece shapes (including a Mini-L and a single-block Dot!), wall-kick rotation handling, and instant restarts.

## 📝 GitHub Repository Description

> Classic Tetris game built with Python and Pygame, featuring 9 custom block shapes, wall-kick rotations, line-clearing scoring, and quick game-over restarts.

---

## ✨ Features

* **Classic 10×20 Grid:** Standard playfield dimensions (`ROWS = 20`, `COLS = 10`) running smoothly at **60 FPS**.
* **9 Custom Block Shapes:** Includes classic tetrominoes alongside fun custom variations:
  * **T** (Blue)
  * **J** (Yellow)
  * **L** (Red)
  * **2×2 Block / O** (Green)
  * **S** (Blue)
  * **Mini L** (Purple)
  * **3-Block I** (Dark Plum)
  * **Horizontal Line / 4-Block I** (Light Green)
  * **Dot** (Light Blue)
* **Smart Wall-Kick Rotation:** Automatically shifts pieces horizontally (`[0, 1, 2, -1, -2]`) when rotating near walls or other locked blocks so rotations feel responsive.
* **Soft Drop & Scoring:** Speed up drops by holding the Down arrow key and earn **`+10` points** for every full row cleared.
* **Instant Restart:** Clean Game Over overlay allowing you to start a fresh round instantly with `SPACE`.

---

## 🕹️ Controls

| Key | Action |
| :--- | :--- |
| **`←` (Left Arrow)** | Move piece left |
| **`→` (Right Arrow)** | Move piece right |
| **`↑` (Up Arrow)** | Rotate piece clockwise |
| **`↓` (Down Arrow)** | Soft drop (hold to fall faster) |
| **`SPACE`** | Restart game (on the Game Over screen) |

---

## 🛠️ Installation & Setup

### Prerequisites

* **Python 3.x**
* **Pygame** library

### How to Run

1. **Clone the repository:**

   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
   ```

2. **Install Pygame:**

   ```bash
   pip install pygame
   ```

3. **Launch the game:**

   ```bash
   python main.py
   ```

---

## 📁 Project Structure

```text
├── main.py      # Complete game logic, Piece & Tetris classes, rendering, and main loop
└── README.md    # Project documentation
```

---

## ⚙️ Configuration

You can easily tweak the game settings at the top of `main.py`:

* `WIDTH`, `HEIGHT`: Window dimensions (default `400×500`)
* `ROWS`, `COLS`: Grid size (default `20×10`)
* `BLOCK_SIZE`: Pixel size of each block (default `22`)
* `FPS`: Frame rate cap (default `60`)
* `DROP_SPEED`: Frames between automatic downward drops (default `25` — lower values make the game faster!)