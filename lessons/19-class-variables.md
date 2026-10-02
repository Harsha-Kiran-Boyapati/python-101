# Lesson 19: Class variables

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

## Try it

Start a notebook called `classvariables`.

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

A class variable can count instances. Name the class when you change it:

```python
class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count = Student.count + 1

first = Student("Asha")
second = Student("Ravi")
print(Student.count)
```

You see `2`. Each time an instance is created, `__init__` adds one to the class variable.

## Exercise

1. Add a class variable `school` to `Student`, set to the name of your school. Print it through two different instances.
2. Make `Dice` count how many instances have been created, and print the count after creating three.
3. After `red.sides = 20`, set `Dice.sides = 10`. Which of `red.sides` and `blue.sides` change? Work it out first, then run it.
4. Add a method to `Student` that returns the class variable `school`.

## Left out on purpose

We didn't cover methods that belong to the class instead of an instance, or class variables that hold a list or dictionary, which are shared by every instance. Those come when a project needs them.

## Stuck?

**Changing one instance changed all of them.**
You changed the class variable. Assign through an instance to give that instance its own instance variable.

**Changing the class variable didn't change one instance.**
That instance has its own instance variable with the same name, which hides the class variable.

**`AttributeError: type object 'Student' has no attribute 'count'`**
The class has no class variable with that name. Check the spelling, and check that it is written in the class, outside any method.

**`NameError: name 'count' is not defined`**
Inside a method, a class variable needs the class name in front of it: `Student.count`.

---

Next: Lesson 20
