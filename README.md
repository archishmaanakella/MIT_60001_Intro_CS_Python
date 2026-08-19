# MIT 6.0001 Introduction to Computer Science and Programming in Python

This repository contains Python practice programs and assignment work from
MIT 6.0001. The programs use the command line for input and output and are
intended to be run with Python 3.

## Requirements

- Python 3.8 or newer
- A terminal opened in the repository directory

Check that Python is available:

```bash
python3 --version
```

## Assignments

### Assignment 1: Saving for a Dream Home

File: `assignment1.py`

This program estimates how long it will take to save enough money for a
down payment. It models monthly savings, a 4% annual investment return, and a
salary increase every six months.

#### Scenario

You are planning to buy a home and want to know how many months are needed to
save 25% of its cost. The program asks for your annual salary, the decimal
fraction of your salary saved each year, the home price, and the expected
semiannual raise. It then prints the number of months required to reach the
down-payment target.

#### Run it

```bash
python3 assignment1.py
```

Example input values:

```text
Enter your annual salary: 120000
Enter the percent of your salary to save, as a decimal: 0.10
Enter the cost of your dream home: 1000000
Enter the semiannual raise, as a decimal: 0.07
```

### Assignment 2: Bisection Search for a Savings Rate

File: `assignment2.py`

This program uses bisection search to find the savings rate needed to save
for a $250,000 down payment in 36 months. It includes monthly investment
returns and a 7% salary raise every six months.

#### Scenario

You have a fixed three-year deadline for buying a home. Rather than trying
every possible savings rate, the program repeatedly tests the midpoint of a
possible range. If the result is too high, it lowers the upper bound; if the
result is too low, it raises the lower bound. The program reports the best
savings rate and the number of search steps, or reports that the target is
not possible.

#### Run it

```bash
python3 assignment2.py
```

The program asks for your annual salary and prints the tested rates while the
bisection search runs.

### Assignment 3: Hangman Game

File: `assignment3_hangman_game.py`

This is an interactive Hangman game that chooses a word from `words.txt`.
The player starts with six guesses and receives warnings for invalid or
repeated input. Incorrect vowels use two guesses, while other incorrect
letters use one guess.

#### Scenario

The computer selects a hidden word and displays its length. Each turn, you
enter one lowercase letter. Correct letters are revealed, and incorrect
letters reduce the remaining guesses. The hint-enabled version also accepts
`*` to print words that match the currently revealed pattern.

#### Run it

Run the command from the repository root so the program can find `words.txt`:

```bash
python3 assignment3_hangman_game.py
```

When prompted, enter a lowercase letter, or enter `*` to request possible
matches. At the end of the game, enter `yes` when asked whether to play again.

## Other Files

- `words.txt`: dictionary used by the Hangman game.
- `test.py`: small Python testing and experimentation file.

## General Usage

Clone or download the repository, change into its directory, and run any
assignment with Python 3:

```bash
cd MIT_course_60001
python3 assignment1.py
python3 assignment2.py
python3 assignment3_hangman_game.py
```

To check a file for syntax errors without running its interactive prompts:

```bash
python3 -m py_compile assignment1.py assignment2.py assignment3_hangman_game.py
```
