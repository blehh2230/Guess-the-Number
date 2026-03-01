# 🎮 Number Guessing Game (Python)

A simple command-line number guessing game built using Python.

This project contains two game modes:
1. User guesses the computer's number
2. Computer guesses the user's number

---

## 🚀 Features

- Random number generation using Python's `random` module
- Two interactive game modes
- Adjustable range for guessing
- Continuous gameplay until user exits
- Beginner-friendly CLI interface

---

## 🛠 Technologies Used

- Python 3
- Built-in `random` module

---

## 📌 How The Game Works

### 🔹 Mode 1: User Guesses
- User selects the maximum range.
- Computer generates a random number between 1 and the selected range.
- User keeps guessing until the correct number is found.
- Hints are given:  
  - "Too high"  
  - "Too low"

### 🔹 Mode 2: Computer Guesses
- User thinks of a number within a chosen range.
- Computer randomly guesses within the range.
- User provides feedback:
  - `L` → Guess is too low
  - `H` → Guess is too high
  - `C` → Guess is correct
- The computer adjusts its range based on feedback.

---

## 📷 Sample Gameplay

```
If you want to guess the number enter '1'
If you want the computer to guess the number enter '2'
If you want to stop the game enter '3'

enter the end point of the range: 100
enter your guess: 50
oops! too small, try again.
enter your guess: 75
oops! too large, try again.
enter your guess: 63
Yayy! you guessed it correctly, the number is 63
```

---

## 🎯 Learning Outcomes

Through this project, I practiced:

- Functions
- While loops
- Conditional statements
- User input handling
- Basic game logic
- Working with random numbers

---

## 👩‍💻 Author

**Risha Deepak B**  
Engineering Student | Python Learner

---

## ⭐ Future Improvements

- Add input validation
- Add attempt counter
- Implement difficulty levels
- Improve computer guessing using binary search
- Convert to GUI version (Tkinter / PyGame)

---

If you like this project, feel free to ⭐ the repository!