# Lesson 6: Loops

## The idea

A **loop** repeats code. Python has two kinds.

A `for` loop repeats code once for each value in a sequence. `range` makes a sequence of numbers:

- `range(5)` gives `0, 1, 2, 3, 4`. It starts at 0 and stops *before* 5.
- `range(1, 6)` gives `1, 2, 3, 4, 5`. The first number is where it starts, and the second is where it stops, not included.
- `range(5, 0, -1)` gives `5, 4, 3, 2, 1`. The third number is the step.

A `while` loop repeats code for as long as a condition is true. It uses the same kind of condition as `if` in Lesson 5, such as `count < 3` or `password != "python"`.

As with `if`, the first line of a loop ends with a colon, and the lines that repeat go under it, indented by four spaces. A line that is not indented is outside the loop and runs once, after it.

Inside either kind of loop, `break` ends the loop at once, and the program carries on with the first line after it. `continue` ends only the current pass: the loop skips the rest of its lines and goes on to the next pass.

`while True` is a loop whose condition is always true, so it never ends by itself. It ends only when a `break` inside it runs. You use it when you need to do something first, such as asking a question, before you can decide whether to stop.

## Try it

In the `src` folder, start a notebook called `06_loops`.

In the first cell, type:

```python
for i in range(5):
    print(i)
```

Run the cell. You see `0` to `4`, one per line. Each time round the loop, `i` holds the next value.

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
for letter in "Harsha":
    print(letter)
```

You see `H`, `a`, `r`, `s`, `h`, `a`, one per line.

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

Use `break` to stop a loop early. This prints the letters of a name, but stops at the space:

```python
for letter in "Harsha Kiran":
    if letter == " ":
        break
    print(letter)
```

You see `H`, `a`, `r`, `s`, `h`, `a`, one per line. When `letter` is a space, `break` ends the loop, so `Kiran` is never printed.

Use `continue` to skip one pass instead of stopping. This prints every letter except the space:

```python
for letter in "Harsha Kiran":
    if letter == " ":
        continue
    print(letter)
```

You see `H`, `a`, `r`, `s`, `h`, `a`, `K`, `i`, `r`, `a`, `n`, one per line. When `letter` is a space, `continue` jumps back to the top of the loop for the next letter, so `print` is skipped for that pass only.

The password check again, this time with `while True`:

```python
while True:
    password = input("Password? ")
    if password == "python":
        break
print("Welcome")
```

It behaves as before. The earlier version had to set `password` to an empty string before the loop, only so the condition had something to check the first time. Here the loop asks first, then decides, and `break` ends it. When the question has to be asked before the answer can be judged, this is the simpler shape.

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
5. Loop over `range(1, 100)` and print the first number that divides evenly by both 4 and 6. Then stop the loop with `break`.
6. Print the numbers from 1 to 10, skipping the multiples of 3, using `continue`.
7. Write a `while True` loop that asks for a number and prints its square, and stops when you type `0`.

## Left out on purpose

We didn't cover loops inside loops.

## Stuck?

**`IndentationError: expected an indented block`**
The lines under the first line of the loop need to be indented by four spaces.

**`SyntaxError`**
Check that the `for` or `while` line ends with a colon.

**`SyntaxError: 'break' outside loop` or `'continue' not properly in loop`**
`break` and `continue` only work inside a `for` or `while` loop. Check that they are indented under one.

**My `for` loop stops one short.**
`range` does not include its stop number. To get `1` to `10`, use `range(1, 11)`.

**The cell never finishes and keeps printing.**
The condition in your `while` loop never becomes false, usually because nothing inside the loop changes the variable. Choose **Kernel → Interrupt** to stop it, then fix the loop.

---

Next: [Lesson 7: Functions](07-functions.md)
