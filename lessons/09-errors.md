# Lesson 9: Errors

## The idea

When something goes wrong, Python stops and prints an **error**. Read it from the bottom. The last line names the kind of error and says what went wrong. Above it, Python shows the line that failed.

You have already met several kinds:

- `SyntaxError`: the code isn't written correctly.
- `IndentationError`: a line isn't indented as it should be.
- `NameError`: a name that doesn't exist.
- `TypeError`: the wrong kind of value, such as adding a number to text.
- `ValueError`: the right kind of value, but one that can't be used, such as `int("abc")`.
- `ZeroDivisionError`: dividing by zero.

You can **catch** an error and decide what to do, instead of letting the program stop. `try` runs code that might fail. `except`, followed by a kind of error, runs only if that kind of error happens, and then the program carries on.

Always name the kind after `except`. Catching every error would hide mistakes in your own code.

## Try it

Start a notebook called `errors`.

In the first cell, type:

```python
number = int("abc")
```

Run the cell. You see an error. Read its last line: `ValueError: invalid literal for int() with base 10: 'abc'`. It names the kind, `ValueError`, and says what went wrong.

Now catch it:

```python
try:
    number = int("abc")
    print("You typed", number)
except ValueError:
    print("That was not a number")
```

You see `That was not a number`. The code in `try` stops at the first error, so the `print` after it never runs.

Different kinds of error can have different responses:

```python
try:
    a = int(input("First number: "))
    b = int(input("Second number: "))
    print(a // b)
except ValueError:
    print("That was not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
```

Run it three times: with `10` and `2`, with `abc`, and with `10` and `0`.

Here is a function that keeps asking until it gets a number:

```python
def ask_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("That was not a number, try again")

number = ask_number("Type a number: ")
print(f"You typed {number}")
```

`while True` repeats forever, because `True` is always true. The `return` is what ends it: it leaves the function with a number. If `int` fails, the `except` prints a message and the loop asks again.

## Build it

Create a new file called `safe_guess.py`. It is the game from Lesson 8 with `ask_number` added above `play`, and used in place of `int(input(...))`:

```python
import random

def ask_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("That was not a number, try again")

def play():
    secret = random.randint(1, 100)
    guess = 0
    count = 0
    while guess != secret:
        guess = ask_number("Guess a number from 1 to 100: ")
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

Run it with `uv run safe_guess.py` and type letters when it asks for a guess. The game asks again instead of crashing, and only real guesses are counted.

## Exercise

1. Use `ask_number` to ask for your age, and print it.
2. Change `ask_number` so it only accepts a number from `1` to `100`, and asks again otherwise.
3. Ask for a number and divide `100` by it, handling both kinds of error.

## Left out on purpose

We didn't cover the `else` and `finally` parts of `try`, raising your own errors, or catching several kinds of error in one line. Those come when a project needs them.

## Stuck?

**My `except` doesn't catch the error.**
The kind after `except` must match the kind on the last line of the error.

**`IndentationError: expected an indented block`**
The lines under `try` and `except` need to be indented by four spaces.

**The cell never finishes.**
A `while True` loop only ends when something returns from it. Choose **Kernel → Interrupt**, then check that the `return` is inside the loop.

**`NameError: name 'ask_number' is not defined`**
Run the cell that defines `ask_number` first.

---

Next: [Lesson 10: Lists](10-lists.md)
