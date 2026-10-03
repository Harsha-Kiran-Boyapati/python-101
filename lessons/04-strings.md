# Lesson 4: Strings

## The idea

A **string** is text: a value written inside quotes. Single or double quotes both work, as long as the closing quote matches the opening one: `'Harsha'` or `"Harsha"`.

Four things you can do with strings:

- Join two strings with `+`.
- Count the characters with `len`.
- Change the case with `.upper()` and `.lower()`. These are functions that belong to a string, and you call them with a dot after the string.
- Put variables inside text with an **f-string**: write an `f` before the opening quote, and put each variable inside curly brackets `{}`.

## Try it

In the `src` folder, start a notebook called `04_strings`.

In the first cell, type:

```python
print("Hello")
print('Hello')
```

Run the cell. Both lines print `Hello`.

Joining strings:

```python
first = "Harsha"
last = "Kiran"
print(first + last)
print(first + " " + last)
```

You see `HarshaKiran`, then `Harsha Kiran`. `+` joins exactly what you give it, so the space has to be a string of its own.

Length and case:

```python
name = "Harsha"
print(len(name))
print(name.upper())
print(name.lower())
```

You see `6`, `HARSHA` and `harsha`.

An f-string:

```python
name = "Harsha"
town = "Anantapur"
print(f"Hello, {name} from {town}!")
```

You see `Hello, Harsha from Anantapur!`. Python replaces `{name}` and `{town}` with their values.

An f-string also works with numbers, which `+` does not:

```python
age = 15
print(f"{name} is {age} years old")
```

You see `Harsha is 15 years old`. `name + age` would give a `TypeError`, because `+` only joins text to text.

## Build it

In a new cell:

```python
name = input("What is your name? ")
town = input("Which town are you from? ")
print(f"Hello, {name.upper()}!")
print(f"{name} has {len(name)} letters and lives in {town}.")
```

Answer `Harsha` and `Anantapur`. You see:

```
Hello, HARSHA!
Harsha has 6 letters and lives in Anantapur.
```

## Exercise

1. Ask for a first name and a last name, and print the full name in capital letters using an f-string.
2. Ask for a word and print how many characters it has.
3. Run `print(len(5))` and read the error.

## Left out on purpose

We didn't cover picking out single characters, other string functions, or text that spans several lines. Those come when a project needs them.

## Stuck?

**The output shows `{name}` instead of the name.**
You forgot the `f` before the opening quote.

**`NameError: name 'town' is not defined`**
A name inside the curly brackets doesn't match a variable you created. Check the spelling, and run the cell that creates it.

**`TypeError: can only concatenate str (not "int") to str`**
You used `+` between text and a number. Use an f-string instead.

**`SyntaxError`**
Check that every opening quote has a matching closing quote.

---

Next: [Lesson 5: Branching](05-branching.md)
