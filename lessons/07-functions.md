# Lesson 7: Functions

## The idea

You have already used functions: `print`, `input`, `int`, `len` and `type`. A **function** is a named piece of code that you run by writing its name followed by brackets. You can also write your own.

`def` defines a function:

```python
def greet(name):
    print(f"Hello, {name}!")
```

- `greet` is the function's name.
- `name` is a **parameter**: a variable that gets its value each time the function runs.
- The line ends with a colon, and the lines inside the function are indented, as with `if` and loops.

Defining a function does not run it. To run it, **call** it: `greet("Asha")`. The value you give, `"Asha"`, is the **argument**.

`return` sends a value back to the place that called the function, so you can store it or use it:

```python
def double(n):
    return n * 2
```

`result = double(5)` stores `10` in `result`. `print` only shows something on the screen. `return` hands a value back.

A function needs at least one line inside it. To write a function you will fill in later, use `pass`, which does nothing:

```python
def todo():
    pass
```

`pass` works anywhere Python expects indented lines, including under `if`, `else` and loops.

## Try it

Start a notebook called `functions`.

In the first cell, type:

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Asha")
greet("Ravi")
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). You see `Hello, Asha!` and `Hello, Ravi!`. You wrote the function once and called it twice.

A function can take more than one parameter and return a result:

```python
def add(a, b):
    return a + b

total = add(3, 4)
print(total)
print(add(10, 20))
```

You see `7` and `30`.

Here is the grade program from Lesson 5 as a function:

```python
def grade(marks):
    if marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"

print(grade(65))
print(grade(90))
print(grade(20))
```

You see `B`, `A` and `Fail`. `return` ends the function straight away, with that value.

Now use the function in a loop:

```python
for marks in range(10, 100, 30):
    print(marks, grade(marks))
```

You see `10 Fail`, `40 C` and `70 B`. The function holds the rules, and the loop supplies the values.

## Exercise

1. Write `square(n)` that returns `n` times `n`.
2. Write `is_even(n)` that returns `True` when `n` is even and `False` otherwise.
3. Write `table(n)` that prints the multiplication table of `n` with a loop. Call it for three different numbers.
4. Call `greet()` with no argument and read the error.

## Left out on purpose

We didn't cover default values for parameters, returning more than one value, or the rules for where a variable can be seen. Those come when a project needs them.

## Stuck?

**`SyntaxError` on the `def` line**
Check that the line ends with a colon.

**`IndentationError: expected an indented block`**
The lines inside the function need to be indented by four spaces, and there must be at least one. Use `pass` for an empty body.

**`TypeError: greet() missing 1 required positional argument: 'name'`**
You called the function with too few arguments. Give a value for every parameter.

**Nothing happens when I run the cell.**
Defining a function does not run it. Call it on a line after the definition.

**My variable shows `None`.**
Your function has no `return`, so it hands back nothing. Use `return` when you want to use the result.

**`NameError` for a variable I made inside a function.**
A variable made inside a function exists only inside it. Return the value to use it outside.

---

Next: [Lesson 8: Number guesser](08-number-guesser.md)
