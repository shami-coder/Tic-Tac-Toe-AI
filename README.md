# Tic-Tac-Toe-AI
# 🎀 Tic-Tac-Toe AI

A Tic-Tac-Toe game where you play against an AI opponent. The computer uses the **Minimax algorithm** with **Alpha-Beta Pruning** to choose its moves.

> Artificial Intelligence, Semester Group Project

## ✨ Features

- Playable 3×3 board (you are **X**, the computer is **O**)
- AI opponent that plays optimally, so the best you can get is a draw
- Win, loss and draw detection
- Scoreboard for rounds, wins and draws
- Animated pastel interface
- Next round, Quit and Play again options

## 🛠️ Built With

- Python
- Streamlit

## 🚀 How to Run

1. Download or clone this repository.
2. Open the project folder in a terminal.
3. Install Streamlit:

   ```bash
   pip install streamlit
   ```

4. Start the game:

   ```bash
   python -m streamlit run app.py
   ```

## 📁 Project Files

| File | Purpose |
|---|---|
| `game.py` | Game rules, Minimax and Alpha-Beta Pruning |
| `app.py` | Game screen, animations and scoreboard |

## 🧠 How the AI Works

**Minimax** looks at all possible future moves and assumes both players play their best. Each finished game gets a score:

| Result | Score |
|---|---|
| Computer wins | 1 |
| Draw | 0 |
| Player wins | -1 |

The computer picks the move with the highest score.

**Alpha-Beta Pruning** skips branches that cannot change the final decision. The result stays the same, but the search is faster.

## 👥 Team

| Member | Work |
|---|---|
| Muhammad Bilal | Game board, player input and user interface |
| Hunzla Athar | Minimax algorithm and game-state evaluation |
| Muhammad Ehtesham | Alpha-Beta Pruning, testing and integration |
