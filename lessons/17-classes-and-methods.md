# Lesson 17: Classes and methods

## The idea

You have used methods without being told. `.upper()` works on a string, `.append()` on a list, and `.get()` on a dictionary. A **method** is a function that belongs to a value, and you call it with a dot after the value.

A **class** is the pattern that makes such values. In Lesson 3 you saw that a type is the set of all possible values of one kind. A class is a type, and `str`, `list` and `dict` are classes. A value made from a class is called an **object**.

You can write a class of your own:

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False

    def finish(self):
        self.done = True
```

- `class Todo:` names a new type. By convention, class names start with a capital letter. Python doesn't require it, but programmers follow it so that code is easy to read.
- `__init__` runs when you make a new `Todo`. `self` is the object being made. `self.title = title` stores a value on the object, called an **attribute**.
- `finish` is a method. The first parameter of a method is always `self`.

To make an object, call the class like a function: `todo = Todo("Buy milk")`. Read an attribute with a dot, `todo.title`, and call a method with a dot and brackets, `todo.finish()`. You don't write `self` when you call a method. Python supplies it.

A dictionary like `{"title": "Buy milk", "done": False}` holds the same data. A class holds the data and the methods that work on it together, and every object made from it has the same shape.

## Try it

Start a notebook called `classes`.

You have been using classes all along. `type` shows them:

```python
print(type("Asha"))
print(type([1, 2]))
print(type({"a": 1}))
```

You see `<class 'str'>`, `<class 'list'>` and `<class 'dict'>`.

Methods you already know:

```python
name = "Asha"
print(name.upper())

marks = [72, 85]
marks.append(90)
print(marks)
```

You see `ASHA` and `[72, 85, 90]`. `upper` belongs to strings, and `append` belongs to lists.

Now your own class:

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False

    def finish(self):
        self.done = True

todo = Todo("Buy milk")
print(todo.title)
print(todo.done)
```

You see `Buy milk` and `False`.

Call the method, then look again:

```python
todo.finish()
print(todo.done)
```

You see `True`.

Each object has its own attributes:

```python
a = Todo("Buy milk")
b = Todo("Call Ravi")
a.finish()
print(a.done)
print(b.done)
```

You see `True` and `False`. Finishing `a` did not change `b`.

Objects fit in lists:

```python
todos = [Todo("Buy milk"), Todo("Call Ravi"), Todo("Pay fees")]
todos[1].finish()

for todo in todos:
    if todo.done:
        mark = "x"
    else:
        mark = " "
    print(f"[{mark}] {todo.title}")
```

You see `[ ] Buy milk`, `[x] Call Ravi` and `[ ] Pay fees`.

A method can use attributes and return a value, like any function:

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def total(self):
        return sum(self.marks)

student = Student("Asha", [72, 85, 90])
print(student.name)
print(student.total())
```

You see `Asha` and `247`.

## Exercise

1. Add a method `rename(self, new_title)` to `Todo` that changes the title. Make a `Todo`, rename it, and print the title.
2. Add a method `highest(self)` to `Student` that returns the highest mark.
3. Write a class `Dice` with an attribute `sides` and a method `roll` that returns a random number from `1` to `sides`. Use `import random`.
4. Run `print(type(todo))` and read the output.

## Left out on purpose

We didn't cover classes built on other classes, special methods other than `__init__`, or hiding attributes. Those come when a project needs them.

## Stuck?

**`TypeError: Todo.__init__() missing 1 required positional argument: 'title'`**
You made a `Todo` without giving a title. Write `Todo("Buy milk")`.

**`TypeError: ... takes 0 positional arguments but 1 was given`**
A method is missing `self` as its first parameter. Write `def finish(self):`.

**`NameError: name 'title' is not defined`**
Inside a method, an attribute needs `self.` in front of it: `self.title`.

**`AttributeError: 'Todo' object has no attribute 'finished'`**
The attribute's name is spelled differently. Check `self.done`.

**I changed the class, but my old objects didn't change.**
Objects made before the change keep the old class. Run the cell that makes them again.

---

Next: Lesson 18
