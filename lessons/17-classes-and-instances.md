# Lesson 17: Classes and instances

## The idea

In Lesson 3 you saw that a type is the set of all possible values of one kind. `int`, `str`, `list` and `dict` are types, and in Python a type is also called a **class**.

You can define a class of your own. A class defines a new type: what its values hold, and how they are made. By convention, class names start with a capital letter. Python doesn't require it, but programmers follow it so that code is easy to read.

A value of a class is called an **instance** of that class. `"Harsha"` is an instance of `str`, and `5` is an instance of `int`. To **create an instance** of a class you wrote yourself, call the class like a function.

An instance is also called an **object**, and you will meet both words. Python's error messages use "object", as in `'Todo' object has no attribute`. In this course we say instance. Working with classes and instances is at the heart of **object-oriented programming**, often shortened to OOP.

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False
```

- `class Todo:` defines a new class called `Todo`.
- `__init__` is the **initializer**. Python runs it automatically each time you create an instance of the class. It sets up the instance's data.
- `self` is the instance that is being created.
- `self.title = title` creates an **instance variable** called `title`. An instance variable belongs to one instance, and each instance has its own.

Create an instance with `Todo("Buy milk")`, and read an instance variable with a dot: `todo.title`.

A dictionary like `{"title": "Buy milk", "done": False}` holds the same data. A class makes every instance the same shape, and in the next lesson you will see that it can also hold the functions that work on that data.

## Try it

In the `src` folder, start a notebook called `17_classes`.

You have already worked with instances of built-in classes. `isinstance` asks whether a value is an instance of a class:

```python
print(isinstance("Harsha", str))
print(isinstance(5, str))
print(type("Harsha"))
```

You see `True`, `False` and `<class 'str'>`.

Define the `Todo` class and create an instance of it:

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False

todo = Todo("Buy milk")
print(todo.title)
print(todo.done)
print(type(todo))
```

You see `Buy milk`, `False` and `<class '__main__.Todo'>`. The `__main__` part names the place where the class was defined, which here is your notebook.

Instance variables can change:

```python
todo.done = True
print(todo.done)
```

You see `True`.

Each instance has its own instance variables:

```python
a = Todo("Buy milk")
b = Todo("Call Ravi")
a.done = True
print(a.done)
print(b.done)
```

You see `True` and `False`. Changing `a` did not change `b`.

Check which class an instance belongs to:

```python
print(isinstance(a, Todo))
print(isinstance(a, str))
```

You see `True` and `False`.

A class can have as many instance variables as you like:

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student = Student("Harsha", [72, 85, 90])
print(student.name)
print(student.marks)
```

You see `Harsha` and `[72, 85, 90]`.

## Exercise

1. Write a class `Book` with instance variables `title`, `author` and `pages`. Create two instances of it and print their titles.
2. Use `isinstance` to check that one of your books is an instance of `Book` and not of `str`.
3. Change an instance variable of one book, and check that the other book didn't change.
4. Create a `Todo` without a title, and read the error.

## Left out on purpose

We didn't cover functions inside a class, which come next, or variables shared by all instances. Those come in the next lessons.

## Stuck?

**`TypeError: Todo.__init__() missing 1 required positional argument: 'title'`**
You created an instance without giving a title. Write `Todo("Buy milk")`.

**`NameError: name 'title' is not defined`**
Inside `__init__`, an instance variable needs `self.` in front of it: `self.title`.

**`AttributeError: 'Todo' object has no attribute 'finished'`**
The instance has no instance variable with that name. Check the spelling.

**`IndentationError: expected an indented block`**
The lines inside the class, and inside `__init__`, need to be indented.

**I changed the class, but my old instances didn't change.**
Instances created before the change keep the old class. Run the cell that creates them again.

---

Next: [Lesson 18: Methods](18-methods.md)
