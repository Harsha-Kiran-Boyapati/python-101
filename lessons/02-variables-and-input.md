# Lesson 2: Variables and input

Write a program that asks for your name and greets you.

## The idea

A **variable** is a name that holds a value. This stores the text `Asha` under the name `name`:

```python
name = "Asha"
```

Here `=` does not mean "equals". It means "store this value in that name". After that, you can use `name` anywhere you would use the value.

`input` is a function that asks the person using the program to type something. It gives back what they typed, and you store that in a variable.

## Start a notebook

If Jupyter Notebook isn't running, start it the way you did in Lesson 1. Click **New**, then **Notebook**, and rename it to `variables`.

## Try it

In the first cell, type:

```python
name = "Asha"
print(name)
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). Below it you see `Asha`. Change `Asha` to another name and run it again.

Now replace both lines with:

```python
name = input("What is your name? ")
print("Hello,", name)
```

Run the cell. The question appears below it, with a box to type in. Click in the box, type your name, and press Enter. Below it you see `Hello,` followed by your name.

`print` with a comma between two things prints both, with a space between them.

## Build it

In a new cell, ask for two things and use both:

```python
name = input("What is your name? ")
town = input("Which town are you from? ")
print("Hello,", name)
print("Nice to meet someone from", town)
```

Run it and answer both questions. Each answer goes into its own variable.

## Exercise

1. Ask for your favourite food and print a sentence that uses it.
2. Spell a variable name wrong when you print it, for example `print(nmae)`. Run it and read the error. Fix the spelling and run it again.

## Left out on purpose

We didn't cover the rules for naming variables beyond "no spaces", or what kinds of values a variable can hold. `input` always gives back text. That matters in the next lesson, when we use numbers.

## Stuck?

**The cell shows `*` and nothing else.**
It is waiting for you to type in the box below it. Click in the box, type, and press Enter.

**`NameError: name 'nmae' is not defined`**
The name you used doesn't match one you created. Check the spelling, and check that the cell that creates the variable has been run.

**A variable has an old value, or isn't defined after a restart.**
A notebook remembers variables only for cells that have been run. After **Kernel → Restart**, run the earlier cells again from the top.

---

Next: [Lesson 3: Numbers](03-numbers.md)
