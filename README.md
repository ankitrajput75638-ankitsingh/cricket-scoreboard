# 🏏 Ankit's Cricket Management Engine (Resume Pro)

Welcome to **Ankit's Cricket Management Engine - Resume Pro**! This is a state-of-the-art Command Line Interface (CLI) cricket scoring application built with Python. It allows users to simulate, score, and track local cricket matches with rich stats, live run-rates, real-time targets, and automatic state-save/resume capabilities!

---

## ✨ Features

- **🎮 Toss Engine**: Simulates the toss and dynamically configures the batting order based on the decision (`Bat` or `Bowl`).
- **💾 State Persistence (Save & Resume)**: Auto-saves the state of the match after *every single delivery*. If the game gets interrupted or stopped, you can resume right where you left off when you restart the script!
- **📊 Real-time Stats & Cricket Rules**:
  - Automatically calculates **Run Rate** and **Required Run Rate** (in the second innings).
  - Keeps track of balls left in the innings dynamically.
  - Correctly handles cricket scoring rules (e.g., batsman credits on no-balls, team-extras on wide balls).
- **📋 Automated Scorecard**: Generates a detailed scorecard at the end of each innings showing runs, balls faced, boundaries (4s and 6s), and Strike Rate (SR).
- **⭐ Special Awards**: Automatically finds and displays the **Top Scorer** and **Man of the Match** based on a points system.

---

## 🚀 How to Run

1. Make sure you have **Python 3.x** installed.
2. Open your terminal or Command Prompt.
3. Run the following command:
   ```bash
   python cricket_scoreboard.py
   ```

---

## 🎯 Input System Guide

When scoring, use the following inputs for each ball:

| Input | Description | Example |
|---|---|---|
| **`0` to `6`** | Normal runs scored by the batsman on strike. | `4` (Scores a boundary) |
| **`w`** | Wicket! The batsman is out and you will be prompted to choose a new batsman. | `w` |
| **`wd`** | Wide ball. Adds 1 run as team extra (not counted as a ball in the over). | `wd` |
| **`wd+X`** | Wide ball + extra runs run by the team. | `wd+2` (Team gets 3 runs; ball not counted) |
| **`nb`** | No ball. Adds 1 run to team extras, and adds 1 ball faced to batsman stats. | `nb` |
| **`nb+X`** | No-ball + runs scored off the bat. Credited to the batsman. | `nb+4` (Team gets 5 runs, batsman gets 4; ball not counted in over) |
| **`p5`** | Penalty of 5 runs awarded to the batting team. | `p5` |
| **`end`** | Stop the innings manually. | `end` |

---

## 🛠️ Save & Resume Logic

- The application automatically writes a file called `match_history.json` to the directory on every delivery.
- If you close the terminal or stop the program, simply restart it. The script will detect the saved state and ask you:
  ```
  Resume previous match? (y/n):
  ```
  Type `y` to recover the players, striker, runs, wickets, and individual player stats.
- Once a match completes successfully, the history file is automatically cleaned up.

---

## 🏆 Project Details
- **Developer**: Ankit Singh
- **Contact**: ankitrajput75638@gmail.com
- **Language**: Python 3.x
