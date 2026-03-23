# 🎮 Breakout Game (Python Turtle)

This project is a simple implementation of the classic **Breakout (Brick Breaker)** game using Python's Turtle graphics module. The player controls a paddle to bounce the ball and break all the bricks to score points.

---

## 🚀 Features

* 🧱 Brick-breaking gameplay
* 🎯 Paddle control using keyboard
* ⚽ Ball movement with collision detection
* 📊 Live score tracking
* 🔄 Brick wall regeneration after clearing
* 💥 Game over screen with final score

---

## 🛠️ Technologies Used

* Python 🐍
* Turtle Graphics 🐢

---

## 📂 Project Structure

```id="b7k2xz"
project-folder/
│
├── main.py
├── bricks.py
└── README.md
```

---

## ⚙️ How It Works

* The game window is created using Turtle

* A paddle is controlled using keyboard inputs

* A ball moves continuously and:

  * Bounces off walls
  * Bounces off the paddle
  * Breaks bricks on collision

* When a brick is hit:

  * It disappears
  * Score increases

* When all bricks are cleared:

  * New bricks are generated

* If the ball falls below the paddle:

  * Game ends
  * Final score is displayed

---

## 🎮 Controls

| Key | Action     |
| --- | ---------- |
| →   | Move Right |
| ←   | Move Left  |

---

## ▶️ How to Run

### 1. Clone the repository

```bash id="k8z3lm"
git clone https://github.com/your-username/breakout-game.git
cd breakout-game
```

### 2. Run the game

```bash id="v3m9xp"
python main.py
```

---

## 🧠 Game Logic Highlights

* Ball movement controlled using `x_move` and `y_move`
* Collision detection using distance checks
* Dynamic brick creation using loops
* Real-time screen updates using `screen.tracer(0)`

---

## ⚠️ Notes

* Make sure `bricks.py` file is present
* Game speed can be adjusted using:

```python id="q1k8ds"
time.sleep(0.08)
```

---

## 🚀 Future Improvements

* Add multiple levels 🎯
* Increase difficulty over time
* Add sound effects 🔊
* Add lives system ❤️
* Add pause/resume feature

---

## 👨‍💻 Author

Karthikeyan

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
