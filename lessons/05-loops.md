# Lesson 5: Loops

## The idea

A **loop** repeats code. Python has two kinds.

A `for` loop repeats code once for each value in a sequence. `range` makes a sequence of numbers:

- `range(5)` gives `0, 1, 2, 3, 4`. It starts at 0 and stops *before* 5.
- `range(1, 6)` gives `1, 2, 3, 4, 5`. The first number is where it starts, and the second is where it stops, not included.
- `range(5, 0, -1)` gives `5, 4, 3, 2, 1`. The third number is the step.

A `while` loop repeats code for as long as a **condition** is true. A condition compares two things and is either `True` or `False`:

- `count < 3` is true while `count` is less than 3.
- `count > 3` is true while `count` is greater than 3.
- `password != "python"` is true while `password` is not `"python"`.

Python uses **indentation**, the spaces at the start of a line, to know which lines belong inside the loop. The lines that repeat go under the first line, indented by four spaces, and the first line ends with a colon. A line that is not indented is outside the loop and runs once, after it. Without the indentation, Python gives an error.

In a notebook, pressing Enter after the colon indents the next line for you. Press **Tab** to indent a line yourself.

## Try it

Start a notebook called `loops`.

In the first cell, type:

```python
for i in range(5):
    print(i)
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). You see `0` to `4`, one per line. Each time round the loop, `i` holds the next value.

Change the range:

```python
for i in range(1, 6):
    print(i)
```

You see `1` to `5`. Now count down:

```python
for i in range(5, 0, -1):
    print(i)
```

You see `5, 4, 3, 2, 1`.

A string is a sequence of characters, so you can loop over one:

```python
for letter in "Asha":
    print(letter)
```

You see `A`, `s`, `h`, `a`, one per line.

A variable can change each time round. This adds up the numbers 1 to 5:

```python
total = 0
for i in range(1, 6):
    total = total + i
print(total)
```

You see `15`. The `print` is not indented, so it runs once, after the loop ends.

Now a `while` loop:

```python
count = 0
while count < 3:
    print("count is", count)
    count = count + 1
```

You see `count is 0`, `count is 1` and `count is 2`. Python checks the condition before each pass. Something inside the loop has to change `count`, or the condition never becomes false and the loop never ends.

A `while` loop is good for "keep asking until":

```python
password = ""
while password != "python":
    password = input("Password? ")
print("Welcome")
```

Type a wrong password a few times, then `python`. It asks again after every wrong answer, and prints `Welcome` once you get it right.

## Build it

In a new cell:

```python
n = int(input("Which table? "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
```

Answer `7`. You see the 7 times table, from `7 x 1 = 7` to `7 x 10 = 70`.

## Exercise

1. Print the numbers from 10 down to 1 with a `for` loop.
2. Ask for a number and print the total of the numbers from 1 up to it.
3. Print the numbers from 5 down to 1 with a `while` loop.
4. Remove the indent from the `print` line in a `for` loop and run it. Read the error.

## Left out on purpose

We didn't cover loops inside loops or stopping a loop early. Comparisons and decisions get their own lesson next.

## Stuck?

**`IndentationError: expected an indented block`**
The lines under the first line of the loop need to be indented by four spaces.

**`SyntaxError`**
Check that the `for` or `while` line ends with a colon.

**My `for` loop stops one short.**
`range` does not include its stop number. To get `1` to `10`, use `range(1, 11)`.

**The cell never finishes and keeps printing.**
The condition in your `while` loop never becomes false, usually because nothing inside the loop changes the variable. Choose **Kernel → Interrupt** to stop it, then fix the loop.

---

Next: [Lesson 6: Branching](06-branching.md)
