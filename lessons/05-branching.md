# Lesson 5: Branching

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

Only the first branch whose condition is true runs. Python uses **indentation**, the spaces at the start of a line, to know which lines belong to a branch. Each `if`, `elif` and `else` line ends with a colon, and the lines indented under it, by four spaces, are the ones that belong to it. A line that is not indented runs whatever the condition says. Without the indentation, Python gives an error.

In a notebook, pressing Enter after the colon indents the next line for you. Press **Tab** to indent a line yourself.

You can combine conditions:

- `a and b` is true when both are true.
- `a or b` is true when at least one is true.
- `not a` is true when `a` is false.

An `if` can also sit inside another `if`. Indent the inner one a further four spaces.

## Try it

In the `scripts` folder, start a notebook called `05_branching`.

In the first cell, type:

```python
print(5 > 3)
print(5 == 3)
print(type(5 > 3))
```

Run the cell. You see `True`, `False` and `<class 'bool'>`.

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

Combine conditions with `and`, `or` and `not`:

```python
age = 15
if age >= 13 and age < 20:
    print("teenager")

marks = 120
if marks < 0 or marks > 100:
    print("marks must be from 0 to 100")

raining = False
if not raining:
    print("no umbrella needed")
```

You see `teenager`, `marks must be from 0 to 100` and `no umbrella needed`.

An `if` inside an `if`:

```python
age = 15
has_ticket = True
if age >= 13:
    if has_ticket:
        print("come in")
    else:
        print("no ticket")
```

You see `come in`. The inner `if` only runs when the outer condition is true.

## Exercise

1. Ask for a number and print whether it is even or odd. Use `%` from Lesson 3.
2. Ask for an age. Print `child` under 13, `teenager` under 20, and `adult` otherwise.
3. In the `elif` example, put the `marks >= 40` check first and set `marks = 90`. Run it, read the result, and work out why it happened.
4. Use `=` instead of `==` in an `if` condition and run it. Read the error.
5. Ask for marks. Print `invalid` if they are below `0` or above `100`, and the grade otherwise.

## Left out on purpose

We didn't cover what happens when `and` and `or` are mixed in one condition without brackets. Use brackets to be clear.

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

Next: [Lesson 6: Loops](06-loops.md)
