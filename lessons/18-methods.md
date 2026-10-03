# Lesson 18: Methods

## The idea

A **method** is a function defined inside a class. You have used methods on built-in classes: `.upper()` on a string, `.append()` on a list, `.get()` on a dictionary.

Methods you write work on an instance. The first parameter of a method is always `self`, which is the instance the method was called on. You call a method with a dot after the instance, and Python passes the instance as `self` for you:

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False

    def finish(self):
        self.done = True
```

`todo.finish()` runs `finish` with `self` set to `todo`. You don't write `self` in the brackets when you call the method.

A method can read and change instance variables, take more parameters, and return a value, just like any function.

Python also has **special methods**, whose names start and end with two underscores, like `__init__`. Python calls them for you at particular moments. `__str__` is the one Python calls when you `print` an instance. It must return a string.

## Try it

In the `scripts` folder, start a notebook called `18_methods`.

A class with a method, and an instance that uses it:

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False

    def finish(self):
        self.done = True

todo = Todo("Buy milk")
print(todo.done)
todo.finish()
print(todo.done)
```

You see `False`, then `True`.

Calling a method on an instance is the same as calling it through the class and passing the instance yourself:

```python
other = Todo("Call Ravi")
Todo.finish(other)
print(other.done)
```

You see `True`. That is what `self` is: the instance given to the method.

Methods can take parameters and return values. Here is the class again with two more methods:

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False

    def finish(self):
        self.done = True

    def rename(self, new_title):
        self.title = new_title

    def describe(self):
        if self.done:
            mark = "x"
        else:
            mark = " "
        return f"[{mark}] {self.title}"

todo = Todo("Buy milk")
todo.rename("Buy bread")
print(todo.describe())
todo.finish()
print(todo.describe())
```

You see `[ ] Buy bread`, then `[x] Buy bread`.

Printing an instance on its own is not very helpful:

```python
print(todo)
```

You see something like `<__main__.Todo object at 0x1086a2d50>`. The part after `at` differs on every computer.

Add a `__str__` method to the class so that `print` shows something useful:

```python
class Todo:
    def __init__(self, title):
        self.title = title
        self.done = False

    def finish(self):
        self.done = True

    def __str__(self):
        if self.done:
            mark = "x"
        else:
            mark = " "
        return f"[{mark}] {self.title}"

todo = Todo("Buy milk")
print(todo)
todo.finish()
print(todo)
```

You see `[ ] Buy milk`, then `[x] Buy milk`.

Instances fit in lists, and each one keeps its own instance variables:

```python
todos = [Todo("Buy milk"), Todo("Call Ravi"), Todo("Pay fees")]
todos[1].finish()
for item in todos:
    print(item)
```

You see `[ ] Buy milk`, `[x] Call Ravi` and `[ ] Pay fees`.

A method can use instance variables to work something out and return it:

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def total(self):
        return sum(self.marks)

    def highest(self):
        return max(self.marks)

student = Student("Asha", [72, 85, 90])
print(student.total())
print(student.highest())
```

You see `247` and `90`.

## Exercise

1. Add a method `reset` to `Todo` that sets `done` back to `False`.
2. Add a method `passed` to `Student` that returns `True` when the highest mark is at least `40`.
3. Add a `__str__` method to `Student` that returns text like `Asha: 247`.
4. Write a class `Dice` with an instance variable `sides` and a method `roll` that returns a random number from `1` to `sides`. Create two instances with different numbers of sides, and roll each one.

## Left out on purpose

We didn't cover methods that belong to the class instead of an instance, or the other special methods. Those come when a project needs them.

## Stuck?

**`TypeError: ... takes 0 positional arguments but 1 was given`**
A method is missing `self` as its first parameter. Write `def finish(self):`.

**Nothing happens when I call the method.**
Check that you wrote the brackets: `todo.finish()`, not `todo.finish`.

**`NameError: name 'title' is not defined`**
Inside a method, an instance variable needs `self.` in front of it.

**`TypeError: __str__ returned non-string`**
`__str__` must `return` a string. Don't use `print` inside it.

**My new method isn't found.**
An instance created before you changed the class doesn't have the new method. Run the cell that creates the instance again.

---

Next: [Lesson 19: Class variables and class methods](19-class-variables-and-class-methods.md)
