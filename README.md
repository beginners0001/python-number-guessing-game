# 🎲 Python Number Guessing Game

A classic number guessing game with difficulty levels, score tracking, and smart hints. Built with Python 3 — no external dependencies.

## ✨ Features

- 3 difficulty levels: Easy (1-50), Medium (1-100), Hard (1-200)
- Smart hints: "Way too high/low" when far off, "Too high/low" when close
- Score system: fewer attempts = higher score
- High score tracking across rounds
- Win/loss statistics with win rate
- Play multiple rounds without restarting

## 🚀 How to Run

```bash
# Make sure Python 3.8+ is installed
python --version

# Clone this repository
git clone https://github.com/YOUR-USERNAME/python-number-guessing-game.git
cd python-number-guessing-game

# Run the game
python number_guessing_game.py
```

## 📸 Sample Output

```
==================================================
  🎲 NUMBER GUESSING GAME
  Beginnersly.com — Python Projects
==================================================

🎮 Choose Difficulty:
  1. Easy   (1-50,  10 attempts)
  2. Medium (1-100,  7 attempts)
  3. Hard   (1-200,  5 attempts)

Enter choice (1-3): 2

🎯 I'm thinking of a number between 1 and 100.
📊 Difficulty: Medium | Attempts: 7
----------------------------------------

[7 left] Your guess: 50
📈 Too low. Go higher!

[6 left] Your guess: 75
📉 Too high. Go lower!

[5 left] Your guess: 63
🎉 CORRECT! The number was 63!
✅ You got it in 3 attempt(s)!
🏆 Score: 50 points
🌟 NEW HIGH SCORE: 50!
```

## 🧠 Concepts Used

- `random.randint()` — random number generation
- `while` loops — game loop and input validation
- `if/elif/else` — branching logic for hints
- `try/except` — handling invalid input
- f-strings — formatted output
- Functions — clean code organization

## 📁 Project Structure

```
python-number-guessing-game/
├── number_guessing_game.py   # Main source code
├── README.md                 # This file
├── .gitignore                # Git ignore rules
└── LICENSE                   # MIT License
```

## 💡 Ideas to Extend

- [ ] Save high scores to JSON file (persistence)
- [ ] Add multiplayer mode (2 players)
- [ ] Add hot/cold hints with colors
- [ ] Build Tkinter GUI version
- [ ] Add reverse mode (computer guesses YOUR number)

## 📚 Tutorial

Full tutorial with explanation: [Beginnersly.com — Number Guessing Game](https://www.beginnersly.com/python/number-guessing-game)

## 📄 License

MIT License — free to use, modify, and share.
