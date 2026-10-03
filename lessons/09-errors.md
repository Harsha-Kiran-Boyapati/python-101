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

You can also **raise** an error yourself, with `raise`, when a function is given something it can't use. The message you give says what went wrong.

## Try it

In the `scripts` folder, start a notebook called `09_errors`.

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

A function can raise an error of its own:

```python
def check_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age

print(check_age(15))
check_age(-5)
```

You see `15`, then an error whose last line is `ValueError: age cannot be negative`. The message is the text you gave `raise`.

You can catch your own errors like any other. `as error` stores the error in a variable so you can use its message:

```python
try:
    check_age(-5)
except ValueError as error:
    print(error)
```

You see `age cannot be negative`.

Here is a function that asks for a number. If the answer isn't one, it prints a message and returns `None`, Python's value for "nothing":

```python
def ask_number(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("That was not a number")
        return None

number = ask_number("Type a number: ")
print(number)
```

Run it twice: once with `abc`, and once with `12`. With `abc` you see the message, then `None`. With `12` you see `12`. To test for `None`, use `is None`, or `is not None` for the opposite.

## Build it

In the `scripts` folder, create a new file called `09_safe_guess.py`. It is the game from Lesson 8 with `ask_number` added above `play`, and a check for `None` inside the loop:

```python
import random

def ask_number(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("That was not a number")
        return None

def play():
    secret = random.randint(1, 100)
    guess = 0
    count = 0
    while guess != secret:
        guess = ask_number("Guess a number from 1 to 100: ")
        if guess is not None:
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

When the guess is `None`, the loop's condition `guess != secret` is still true, so the game asks again. The checks inside `if guess is not None:` are skipped, so a bad entry is not counted as a guess.

Run it with `uv run 09_safe_guess.py` and type letters when it asks for a guess. The game says so and asks again, instead of crashing.

## Exercise

1. Use `ask_number` to ask for your age, and print it only if it is not `None`.
2. Change `ask_number` so it also prints a message and returns `None` for a number below `1` or above `100`.
3. Ask for a number and divide `100` by it, handling both kinds of error.
4. Write `check_marks(marks)` that raises a `ValueError` if the marks are below `0` or above `100`. Call it inside `try` and `except`, and print the message.

## Left out on purpose

We didn't cover the `else` and `finally` parts of `try`, or catching several kinds of error in one line. Those come when a project needs them.

## Stuck?

**My `except` doesn't catch the error.**
The kind after `except` must match the kind on the last line of the error.

**`IndentationError: expected an indented block`**
The lines under `try` and `except` need to be indented by four spaces.

**`TypeError: '<' not supported between instances of 'NoneType' and 'int'`**
You compared the result of `ask_number` without checking for `None` first.

**My raised error doesn't stop the program.**
It only stops it if nothing catches it. A `try` and `except` around the call catches it.

**`NameError: name 'ask_number' is not defined`**
Run the cell that defines `ask_number` first.

---

Next: [Lesson 10: Lists](10-lists.md)
