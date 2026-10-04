# Lesson 8: Number guesser

## The idea

The computer picks a secret number. The player keeps guessing, and after each wrong guess the program says `Higher` or `Lower`, until the guess is right.

The secret number is random. Python keeps ready-made functions in files called **modules**, and `import` brings one into your program. `random` is a module, and `random.randint(1, 100)` gives a random whole number from 1 to 100. Unlike `range`, `randint` includes both ends.

A program you want to run again belongs in a `.py` file, not a notebook. You run a file from the terminal with `uv run`, followed by the file's path.

## Try it

In the `src` folder, start a notebook called `08_randomness`.

In the first cell, type:

```python
import random
print(random.randint(1, 6))
```

Run the cell. You see a number from 1 to 6. Run it again and you usually see a different one.

Roll five times with a loop:

```python
for i in range(5):
    print(random.randint(1, 6))
```

## Build it

Open your `python-101` folder in VS Code, as you did in Lesson 0. In the file list on the left, right-click the `src` folder, choose **New File**, and name the file `08_guess.py`. Type:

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

Save with **Ctrl + S** (**Cmd + S** on a Mac). Jupyter Notebook is using your first terminal, so leave it alone and open a new one: in VS Code's menu, choose **Terminal → New Terminal**. It opens in your project folder. Run the program from there:

```bash
uv run src/08_guess.py
```

`src/08_guess.py` is the path to the file: the `src` folder, then the file name. Run every command in this course from your project folder.

Play it. A game might look like this:

```
Guess a number from 1 to 100: 50
Higher
Guess a number from 1 to 100: 75
Lower
Guess a number from 1 to 100: 63
Correct!
```

Now finish the game with three changes:

- **Count the guesses.** Start `count` at `0` and add `1` every time round the loop. Print it at the end with an f-string.
- **Wrap the game in a function.** Put everything from `secret = ...` to the final `print` inside `def play():`, indented by four spaces. The whole game is now one thing you can call.
- **Play again.** Below the function, a `while` loop calls `play()`, then asks whether to go again. It stops when the answer isn't `y`.

The finished `08_guess.py`:

```python
import random

def play():
    secret = random.randint(1, 100)
    guess = 0
    count = 0
    while guess != secret:
        guess = int(input("Guess a number from 1 to 100: "))
        count = count + 1
        if guess < secret:
            print("Higher")
        elif guess > secret:
            print("Lower")
    print(f"Correct! You took {count} guesses.")

again = "y"
while again == "y":
    play()
    again = input("Play again? (y/n) ")
```

Save and run it again with `uv run src/08_guess.py`. The game now counts your guesses and offers another round.

## Exercise

1. Change the range to 1 to 10, and change the prompt to match.
2. Type a word instead of a number when it asks for a guess. Read the error.
3. Make the game say `Well done!` when it takes five guesses or fewer.

## Left out on purpose

We didn't cover handling a guess that isn't a number, which Lesson 9 does, or limiting the number of guesses.

## Stuck?

**`can't open file ... No such file or directory`**
The terminal is in the wrong folder, or the file name is different. Run `uv run src/08_guess.py` from your `python-101` folder, and check the file is saved in `src` as `08_guess.py`.

**`AttributeError: partially initialized module 'random'`**
You named a file `random.py`. Python then imports your file instead of its own `random` module. Never name a file after a Python module.

**`ValueError: invalid literal for int()`**
What was typed can't become a whole number. Type digits only.

**The game never starts.**
Defining `play()` does not run it. The `while` loop at the bottom has to call it, and it must not be indented under the function.

**The program keeps asking and never ends.**
Press **Ctrl + C** in the terminal to stop a running program.

---

Next: [Lesson 9: Errors](09-errors.md)
