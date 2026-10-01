# Lesson 5: Loops

Write a program that prints the multiplication table of a number you choose.

## The idea

A **loop** repeats code. A `for` loop repeats it once for each value in a sequence.

`range` makes a sequence of numbers:

- `range(5)` gives `0, 1, 2, 3, 4`. It starts at 0 and stops *before* 5.
- `range(1, 6)` gives `1, 2, 3, 4, 5`. The first number is where it starts, and the second is where it stops, not included.
- `range(5, 0, -1)` gives `5, 4, 3, 2, 1`. The third number is the step.

The lines that repeat go under the `for` line, **indented** by four spaces. The `for` line ends with a colon.

## Start a notebook

If Jupyter Notebook isn't running, start it the way you did in Lesson 1. Click **New**, then **Notebook**, and rename it to `loops`.

## Try it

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

## Build it

In a new cell:

```python
n = int(input("Which table? "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
```

Answer `7`. You see the 7 times table, from `7 x 1 = 7` to `7 x 10 = 70`.

## Exercise

1. Print the numbers from 10 down to 1.
2. Ask for a number and print the total of the numbers from 1 up to it.
3. Remove the indent from the `print` line in a `for` loop and run it. Read the error.

## Left out on purpose

We didn't cover loops inside loops, stopping a loop early, or `while` loops. `while` comes in the next lesson.

## Stuck?

**`IndentationError: expected an indented block`**
The lines under the `for` line need to be indented by four spaces.

**`SyntaxError`**
Check that the `for` line ends with a colon.

**My loop stops one short.**
`range` does not include its stop number. To get `1` to `10`, use `range(1, 11)`.

---

Next: Lesson 6
