# Lesson 20: Type hints

## The idea

In Lesson 3 you saw that a type is the set of all possible values of one kind. A **type hint** says which type a variable, a parameter, or a return value is meant to have. You write it after a colon, or after `->` for a return value.

```python
name: str = "Harsha"

def add(a: int, b: int) -> int:
    return a + b
```

- `name: str` says `name` should hold text.
- `a: int` and `b: int` say the parameters should be whole numbers.
- `-> int` says the function returns a whole number. A function that returns nothing is written `-> None`.

Python does **not** enforce type hints. It records them, and your program runs the same with or without them. They are for people reading your code, and for tools that check it before you run it. FastAPI, which you meet in Lesson 23, uses them to read and check the values that arrive in a request.

Hints for collections name what is inside them: `list[int]` is a list of whole numbers, `set[str]` is a set of text, and `dict[str, int]` is a dictionary with text keys and whole-number values. A value that may be a type or `None` is written with `|`, as in `int | None`.

## Try it

Start a notebook called `20_type_hints` in the `src` folder.

Hints on variables:

```python
name: str = "Harsha"
age: int = 15
marks: list[int] = [72, 85, 90]
print(name, age, marks)
```

You see `Harsha 15 [72, 85, 90]`.

Hints on a function:

```python
def add(a: int, b: int) -> int:
    return a + b

print(add(2, 3))
```

You see `5`.

Python doesn't enforce them. This breaks the hints and still runs:

```python
print(add("a", "b"))
```

You see `ab`. The hint said whole numbers, and nothing stopped you.

Python does keep a record of the hints:

```python
print(add.__annotations__)
```

You see `{'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}`.

A function that returns nothing:

```python
def show(name: str) -> None:
    print(f"Hello, {name}!")

show("Harsha")
```

You see `Hello, Harsha!`.

A function that returns a number or `None`, like `ask_number` in Lesson 9:

```python
def to_number(text: str) -> int | None:
    try:
        return int(text)
    except ValueError:
        return None

print(to_number("12"))
print(to_number("abc"))
```

You see `12` and `None`.

Hints in a class:

```python
class Todo:
    count: int = 0

    def __init__(self, title: str) -> None:
        self.title: str = title
        self.done: bool = False

    def finish(self) -> None:
        self.done = True

    def __str__(self) -> str:
        if self.done:
            mark = "x"
        else:
            mark = " "
        return f"[{mark}] {self.title}"

todo = Todo("Buy milk")
todo.finish()
print(todo)
```

You see `[x] Buy milk`. The hint `count: int = 0` is a class variable, and `self.title: str` and `self.done: bool` are instance variables.

## Build it

In the `src` folder, create a new file called `20_hints.py` and type:

```python
def double(n: int) -> int:
    return n * 2

print(double(21))
print(double("21"))
```

Run it from a terminal in your `src` folder:

```bash
uv run 20_hints.py
```

You see `42`, then `2121`. The second call breaks the hint, and Python doesn't mind: `"21" * 2` repeats the text.

A tool called **mypy** reads the hints and finds this mistake without running the program. Run it:

```bash
uv run --with mypy mypy 20_hints.py
```

The first time, uv downloads mypy. You see a line like:

```
20_hints.py:5: error: Argument 1 to "double" has incompatible type "str"; expected "int"
```

It names the file, the line, and what is wrong. Delete the last line of the program and run mypy again. This time you see `Success: no issues found in 1 source file`.

## Exercise

1. Add type hints to the `grade` function from Lesson 7. Its parameter is a whole number and it returns text.
2. Write `average(marks: list[int]) -> int` that returns the average of the marks, using `//`.
3. Change one hint in `20_hints.py` to the wrong type, and run mypy to see the message.
4. Add hints to the `Student` class from Lesson 18.
5. Print `__annotations__` for one of your own functions.

## Left out on purpose

We didn't cover hints for functions passed as values, older ways of writing `int | None`, or settings for mypy. Those come when a project needs them.

## Stuck?

**My program ran even though the hint was wrong.**
That is expected. Python ignores type hints when it runs. Use mypy to check them.

**`mypy: command not found`**
Run it through uv: `uv run --with mypy mypy 20_hints.py`.

**`error: Missing return statement`**
The function says it returns a value but some path doesn't. Add a `return`, or change the hint to `-> None`.

**`error: Incompatible types in assignment`**
You gave a variable a value of a different type from its hint. Change the value or the hint.

---

Next: [Lesson 21: HTTP](21-http.md)
