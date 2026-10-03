# Lesson 14: Modules and packages

## The idea

A **module** is a Python file full of functions and values that you can bring into your program with `import`. You have used one already: `random`. Python comes with many modules, such as `math`, `time` and `string`.

A module can hold more than functions. `math.factorial` is a function, and `math.pi` is a value. By convention, a value that never changes is written in capitals, like `PI`. Python doesn't enforce this, but programmers follow it, and it tells the reader not to change the value.

You can import a whole module, or just the names you need:

- `import math` and then `math.factorial(5)`. The module's name comes first.
- `from math import factorial` and then `factorial(5)`. No module name is needed.

Your own files are modules too. A file called `greetings.py` can be imported with `import greetings`.

A **package** is a folder of modules that is installed together. Packages that don't come with Python are written by other people, and you install them with `uv add`. `requests` is a package for talking to websites, and the next lesson uses it.

## Try it

In the `scripts` folder, start a notebook called `14_modules`.

In the first cell, type:

```python
import math
print(math.factorial(5))
print(math.gcd(12, 18))
```

Run the cell. You see `120` and `6`. `gcd` is the greatest common divisor.

Import just one name:

```python
from math import factorial
print(factorial(4))
```

You see `24`.

A module can hold values too. `string` holds ready-made pieces of text:

```python
import string
print(string.ascii_lowercase)
print(string.digits)
```

You see `abcdefghijklmnopqrstuvwxyz` and `0123456789`. These are values, not functions, so they have no brackets.

`time` has a function that waits:

```python
import time
print("one")
time.sleep(1)
print("two")
```

You see `one`, then a one-second pause, then `two`.

Now write a module of your own. In VS Code, create a new file in your `scripts` folder called `greetings.py`, and type:

```python
TITLE = "Welcome"

def greet(name):
    return f"Hello, {name}!"
```

Save it. Back in the notebook:

```python
import greetings
print(greetings.TITLE)
print(greetings.greet("Asha"))
```

You see `Welcome` and `Hello, Asha!`. Your module holds a value and a function. The notebook found `greetings.py` because it is in the same folder. If you change the file after importing it, choose **Kernel → Restart** and import it again.

Now a package. `requests` is not part of Python, so your project has to list it. Open a new terminal in VS Code (**Terminal → New Terminal**) and run:

```bash
uv add requests
```

Open `pyproject.toml` in VS Code. Under `dependencies` you now see `requests`. That list is how your project remembers which packages it uses. Then, in the notebook:

```python
import requests
print(requests.__version__)
```

You see a version number.

## Exercise

1. Use `math.gcd` to find the greatest common divisor of `48` and `36`.
2. Use `from random import randint` to print a roll of a six-sided die.
3. Write a module called `shapes.py` with a value `SIDES = 4` and a function `square(n)` that returns `n` times `n`. Import it and use both.
4. Run `import banana` and read the error.

## Left out on purpose

We didn't cover renaming an import with `as`, writing a module that runs code when it is imported, or making a package of your own. Those come when a project needs them.

## Stuck?

**`ModuleNotFoundError: No module named 'requests'`**
The package isn't installed. Run `uv add requests` in a terminal inside your project folder, then choose **Kernel → Restart** in the notebook and import it again.

**`ModuleNotFoundError` for my own file**
The file must be in the same folder as the notebook. Check its name, and leave out `.py` when you import it.

**`AttributeError: module 'greetings' has no attribute 'greet'`**
Check the spelling of the function name. If you changed the file after importing it, choose **Kernel → Restart** and import it again.

**`uv: command not found`**
Open a new terminal. If it still isn't found, redo Step 3 of Lesson 0.

**An import runs the wrong code.**
Don't name a file after a Python module, such as `math.py` or `random.py`. Python imports your file instead.

---

Next: [Lesson 15: Files](15-files.md)
