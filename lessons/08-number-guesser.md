# Lesson 8: Number guesser

## The idea

The computer picks a secret number. The player keeps guessing, and after each wrong guess the program says `Higher` or `Lower`, until the guess is right.

The secret number is random. Python keeps ready-made functions in files called **modules**, and `import` brings one into your program. `random` is a module, and `random.randint(1, 100)` gives a random whole number from 1 to 100. Unlike `range`, `randint` includes both ends.

A program you want to run again belongs in a `.py` file, not a notebook. You run a file from the terminal with `uv run`, followed by the file's name.

## Try it

Start a notebook called `randomness`.

In the first cell, type:

```python
import random
print(random.randint(1, 6))
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). You see a number from 1 to 6. Run it again and you usually see a different one.

Roll five times with a loop:

```python
for i in range(5):
    print(random.randint(1, 6))
```

## Build it

Open your `python-101` folder in VS Code, as you did in Lesson 0. In the file list on the left, click the **New File** button and name the file `guess.py`. Type:

```python
import random

secret = random.randint(1, 100)
guess = 0

while guess != secret:
    guess = int(input("Guess a number from 1 to 100: "))
    if guess < secret:
        print("Higher")
    elif guess > secret:
        print("Lower")

print("Correct!")
```

`guess` starts at `0` so the loop begins, because `0` is never the secret. Each time round, the program asks for a guess and tells the player which way to go. When the guess equals the secret, the condition `guess != secret` becomes false and the loop ends.

Save with **Ctrl + S** (**Cmd + S** on a Mac). Jupyter Notebook is using your first terminal, so leave it alone and open a new one: in VS Code's menu, choose **Terminal → New Terminal**. It opens inside your project folder. Run the program:

```bash
uv run guess.py
```

Play it. A game might look like this:

```
Guess a number from 1 to 100: 50
Higher
Guess a number from 1 to 100: 75
Lower
Guess a number from 1 to 100: 63
Correct!
```

## Exercise

1. Count the guesses, and print how many it took when the guess is right, using an f-string.
2. Change the range to 1 to 10, and change the prompt to match.
3. Type a word instead of a number when it asks for a guess. Read the error.

## Left out on purpose

We didn't cover handling a guess that isn't a number, limiting the number of guesses, or playing again. Those come when a project needs them.

## Stuck?

**`can't open file ... No such file or directory`**
The terminal is in the wrong folder, or the file name is different. Run `uv run guess.py` from the `python-101` folder, and check the file is saved there as `guess.py`.

**`AttributeError: partially initialized module 'random'`**
You named a file `random.py`. Python then imports your file instead of its own `random` module. Never name a file after a Python module.

**`ValueError: invalid literal for int()`**
What was typed can't become a whole number. Type digits only.

**The program keeps asking and never ends.**
Press **Ctrl + C** in the terminal to stop a running program.

---

Next: Lesson 9
