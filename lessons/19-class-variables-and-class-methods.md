# Lesson 19: Class variables and class methods

## The idea

An **instance variable** belongs to one instance. You create it inside a method with `self.`, and each instance has its own.

A **class variable** belongs to the class itself. You create it in the class, outside any method, and every instance of the class shares the same one:

```python
class Dice:
    sides = 6

    def __init__(self, name):
        self.name = name
```

Here `sides` is a class variable and `name` is an instance variable. You can read a class variable through the class, `Dice.sides`, or through any instance, `red.sides`.

Use a class variable for something that is the same for every instance, such as a fixed value, or a count of how many instances have been created.

A method you have written so far is an **instance method**: it works on one instance, and its first parameter is `self`. A **class method** works on the class instead, and its first parameter is `cls`, which is the class itself. You mark it with `@classmethod` on the line above:

```python
class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count = Student.count + 1

    @classmethod
    def how_many(cls):
        return cls.count
```

The `@classmethod` line is a **decorator**. For now, read it as a label that changes how the method under it works. You call a class method through the class: `Student.how_many()`.

Class methods are useful for working with class variables, and for creating instances in a different way, because `cls` can be called to create an instance, just like the class name.

## Try it

In the `src` folder, start a notebook called `19_class_level`.

Class variables first:

```python
class Dice:
    sides = 6

    def __init__(self, name):
        self.name = name

red = Dice("red")
blue = Dice("blue")
print(Dice.sides)
print(red.sides)
print(blue.sides)
```

You see `6` three times. The instances share the class variable, so neither one stores its own.

Change the class variable through the class:

```python
Dice.sides = 8
print(red.sides)
print(blue.sides)
```

You see `8` twice. Every instance sees the change.

Now assign to it through one instance:

```python
red.sides = 20
print(red.sides)
print(blue.sides)
print(Dice.sides)
```

You see `20`, `8` and `8`. Assigning through `red` did not change the class variable. It created a new instance variable called `sides` on `red`, which hides the class variable for that one instance.

A class variable can count instances, and a class method can report the count:

```python
class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count = Student.count + 1

    @classmethod
    def how_many(cls):
        return cls.count

first = Student("Harsha")
second = Student("Ravi")
print(Student.count)
print(Student.how_many())
```

You see `2` twice. `__init__` adds one to the class variable each time an instance is created, and `how_many` reads it through `cls`.

A class method can also create instances for you. Here `standard` makes a six-sided die:

```python
class Die:
    def __init__(self, sides):
        self.sides = sides

    @classmethod
    def standard(cls):
        return cls(6)

d = Die.standard()
print(d.sides)
print(isinstance(d, Die))
```

You see `6` and `True`. Inside a class method, `cls(6)` creates an instance of the class, exactly as `Die(6)` would.

## Exercise

1. Add a class variable `school` to `Student`, set to the name of your school. Print it through two different instances.
2. Make `Dice` count how many instances have been created, and add a class method that returns the count. Create three instances and print it.
3. After `red.sides = 20`, set `Dice.sides = 10`. Which of `red.sides` and `blue.sides` change? Work it out first, then run it.
4. Add a class method `d20` to `Die` that returns a die with `20` sides.
5. Add a class method `reset_count` to `Student` that sets `count` back to `0`.

## Left out on purpose

We didn't cover methods that need neither an instance nor the class, called static methods, or class variables that hold a list or dictionary, which are shared by every instance. Those come when a project needs them.

## Stuck?

**Changing one instance changed all of them.**
You changed the class variable. Assign through an instance to give that instance its own instance variable.

**Changing the class variable didn't change one instance.**
That instance has its own instance variable with the same name, which hides the class variable.

**`AttributeError: type object 'Student' has no attribute 'count'`**
The class has no class variable with that name. Check the spelling, and check that it is written in the class, outside any method.

**`NameError: name 'count' is not defined`**
Inside a method, a class variable needs the class name or `cls` in front of it: `Student.count` or `cls.count`.

**`TypeError: Student.how_many() missing 1 required positional argument: 'cls'`**
The `@classmethod` line above the method is missing.

---

Next: [Lesson 20: Type hints](20-type-hints.md)
