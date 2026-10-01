# Lesson 6: Branching

## The idea

A condition, like `5 > 3`, gives one of two values: `True` or `False`. These belong to the type `bool`, whose set of all possible values has exactly two members.

You compare two things with these operators:

| Operator | Meaning |
|---|---|
| `==` | equal to |
| `!=` | not equal to |
| `<` | less than |
| `>` | greater than |
| `<=` | less than or equal to |
| `>=` | greater than or equal to |

`=` stores a value in a variable. `==` asks whether two values are equal. They are different things.

Branching means running different code depending on a condition:

- `if` runs its lines only when its condition is true.
- `elif` (short for "else if") checks another condition, but only if the ones before it were false.
- `else` runs when none of the conditions was true.

Only the first branch whose condition is true runs. Indentation works as it did in loops: each `if`, `elif` and `else` line ends with a colon, and the lines indented under it are the ones that belong to that branch.

## Try it

Start a notebook called `branching`.

In the first cell, type:

```python
print(5 > 3)
print(5 == 3)
print(type(5 > 3))
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). You see `True`, `False` and `<class 'bool'>`.

An `if` with an `else`:

```python
age = 15
if age >= 18:
    print("adult")
else:
    print("minor")
```

You see `minor`. Change `age` to `20` and run it again.

With `elif`, you can check several conditions in order:

```python
marks = 65
if marks >= 75:
    print("A")
elif marks >= 60:
    print("B")
elif marks >= 40:
    print("C")
else:
    print("Fail")
```

You see `B`. `65` is also at least `40`, but only the first true branch runs.

Strings can be compared with `==` too:

```python
password = "python"
if password == "python":
    print("Welcome")
else:
    print("Wrong")
```

You see `Welcome`.

## Build it

In a new cell:

```python
marks = int(input("Marks out of 100: "))
if marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 40:
    grade = "C"
else:
    grade = "Fail"
print(f"Grade: {grade}")
```

Answer `65`. You see `Grade: B`. Try `90`, `45` and `20`.

## Exercise

1. Ask for a number and print whether it is even or odd. Use `%` from Lesson 3.
2. Ask for an age. Print `child` under 13, `teenager` under 20, and `adult` otherwise.
3. In the grade program, put the `marks >= 40` check first and run it with `90`. Read the result and work out why it happened.
4. Use `=` instead of `==` in an `if` condition and run it. Read the error.

## Left out on purpose

We didn't cover combining conditions with `and` and `or`, or putting an `if` inside another `if`. Those come when a project needs them.

## Stuck?

**`SyntaxError`**
Check that every `if`, `elif` and `else` line ends with a colon, and that you used `==`, not `=`, to compare.

**`IndentationError: expected an indented block`**
The lines under `if`, `elif` and `else` need to be indented by four spaces.

**The wrong branch runs.**
Python runs the first branch whose condition is true. Check the order, and put the narrower conditions first.

**`TypeError: '>=' not supported between instances of 'str' and 'int'`**
You compared text to a number. `input` gives text, so wrap it in `int(...)`.

---

Next: Lesson 7
