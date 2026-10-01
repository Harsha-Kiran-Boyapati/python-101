# Lesson 3: Numbers

Write a program that turns a number of seconds into minutes and seconds.

## The idea

Python does arithmetic with `+`, `-`, `*` (times) and `/` (divide). It works with whole numbers like `7` and decimal numbers like `3.5`.

Two more operators matter for this lesson:

- `//` divides and keeps only the whole part. `7 // 2` is `3`.
- `%` gives what is left over. `7 % 2` is `1`.

A number and text that looks like a number are different things. `5` is a number. `"5"` is text. Lesson 2 showed that `input` always gives back text, so to use what someone typed as a number you wrap it in `int(...)`, which turns text into a whole number.

## Start a notebook

If Jupyter Notebook isn't running, start it the way you did in Lesson 1. Click **New**, then **Notebook**, and rename it to `numbers`.

## Try it

In the first cell, type:

```python
print(7 + 3)
print(7 - 3)
print(7 * 3)
print(7 / 2)
print(7 // 2)
print(7 % 2)
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). You see `10`, `4`, `21`, `3.5`, `3` and `1`, one per line.

Python follows the usual order: times and divide before plus and minus. Brackets change the order. In a new cell:

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
```

You see `14`, then `20`.

Variables can hold numbers too:

```python
price = 40
quantity = 3
print(price * quantity)
```

You see `120`.

Now see what happens with `input`. In a new cell:

```python
age = input("How old are you? ")
print(age + 1)
```

Answer with a number. You get a `TypeError`, because `age` is text and `1` is a number. Fix it by wrapping `input` in `int`:

```python
age = int(input("How old are you? "))
print(age + 1)
```

Run it again. Now it works.

## Build it

In a new cell, turn seconds into minutes and seconds:

```python
seconds = int(input("How many seconds? "))
minutes = seconds // 60
left = seconds % 60
print(minutes, "minutes and", left, "seconds")
```

Answer `135`. You see `2 minutes and 15 seconds`. `//` gives the whole minutes, and `%` gives the seconds left over.

## Exercise

1. Ask for a price and a quantity, and print the total.
2. Ask for a number of minutes, and print how many hours and minutes that is.
3. Run `print(7 / 0)` and read the error.

## Left out on purpose

We didn't cover rounding, powers, or why some decimal results look slightly off. Those come when a project needs them.

## Stuck?

**`TypeError: can only concatenate str (not "int") to str`**
You added a number to text. Wrap the `input` in `int(...)`.

**`ValueError: invalid literal for int()`**
What was typed can't become a whole number. Letters, an empty answer, and decimals like `3.5` all cause this. Type digits only.

**`6 / 3` shows `2.0`, not `2`.**
`/` always gives a decimal number. Use `//` when you want a whole number.

---

Next: Lesson 4
