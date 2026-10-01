# Lesson 3: Numbers

Write a program that turns a number of seconds into minutes and seconds.

## The idea

Python does arithmetic with `+`, `-`, `*` (times) and `/` (divide). It works with whole numbers like `7` and decimal numbers like `3.5`.

Two more operators matter for this lesson:

- `//` divides and keeps only the whole part. `7 // 2` is `3`.
- `%` gives what is left over. `7 % 2` is `1`.

A number and text that looks like a number are different things. `5` is a number. `"5"` is text. Lesson 2 showed that `input` always gives back text, so to use what someone typed as a number you wrap it in `int(...)`, which turns text into a whole number.

### Types of numbers

Python has three types of number. Each one sits inside the next, like sets:

| Type | What it holds | Example |
|---|---|---|
| `int` | Whole numbers | `7`, `-2`, `0` |
| `float` | Real numbers, written with a decimal point | `3.5`, `-0.25` |
| `complex` | A real part plus an imaginary part | `2 + 3j` |

Every whole number is also a real number, and every real number is also a complex number whose imaginary part is zero. So `int` fits inside `float`, and `float` fits inside `complex`. We won't use complex numbers in this course.

Older versions of Python had a fourth type, `long`, for very big whole numbers. Python 3 merged it into `int`, so an `int` can be as large as your computer's memory allows.

When you mix types, the answer takes the bigger type. A whole number plus a float is a float.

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

To see what type a value is, use the `type` function:

```python
print(type(7))
print(type(3.5))
print(type(2 + 3j))
print(type("5"))
```

You see `<class 'int'>`, `<class 'float'>`, `<class 'complex'>` and `<class 'str'>`. `str` is text, which is why `"5"` is not a number.

Mixing types gives the bigger one:

```python
print(7 + 3.5)
print(type(7 + 3.5))
print(type(6 / 3))
```

You see `10.5`, `<class 'float'>`, and `<class 'float'>` again. Dividing with `/` always gives a float, even when the answer is a whole number.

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
4. Use `type` to find the type of `10 // 3`, `10 / 5`, and `"10"`.

## Left out on purpose

We didn't use complex numbers, and we didn't cover rounding, powers, or why some decimal results look slightly off. Those come when a project needs them.

## Stuck?

**`TypeError: can only concatenate str (not "int") to str`**
You added a number to text. Wrap the `input` in `int(...)`.

**`ValueError: invalid literal for int()`**
What was typed can't become a whole number. Letters, an empty answer, and decimals like `3.5` all cause this. Type digits only.

**`6 / 3` shows `2.0`, not `2`.**
`/` always gives a decimal number. Use `//` when you want a whole number.

---

Next: Lesson 4
