# Lesson 11: Dictionaries

## The idea

A **dictionary** holds pairs: a **key** and its **value**. You look a value up by its key, not by its position. You write it in curly brackets, with a colon between each key and its value:

```python
student = {"name": "Asha", "town": "Anantapur", "age": 15}
```

`student["name"]` is `"Asha"`. Keys are usually text, and each key can appear only once. Its type is `dict`.

Dictionaries and lists combine. A list of dictionaries holds many records, and that is the shape most data from websites has.

## Try it

Start a notebook called `dictionaries`.

In the first cell, type:

```python
student = {"name": "Asha", "town": "Anantapur", "age": 15}
print(student)
print(type(student))
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). You see the dictionary, then `<class 'dict'>`.

Look up values by key:

```python
print(student["name"])
print(student["town"])
```

You see `Asha` and `Anantapur`.

Change a value and add a new pair:

```python
student["age"] = 16
student["marks"] = 85
print(student)
```

Setting an existing key replaces its value. Setting a new key adds a pair.

Check whether a key is there with `in`:

```python
print("town" in student)
print("phone" in student)
```

You see `True`, then `False`.

Looking up a key that isn't there is an error. `get` takes a fallback value instead:

```python
print(student.get("phone", "not given"))
print(student.get("name", "not given"))
```

You see `not given` and `Asha`.

Loop over every key and value with `.items()`:

```python
for key, value in student.items():
    print(key, ":", value)
```

You see each key and its value on its own line.

A list of dictionaries:

```python
students = [
    {"name": "Asha", "town": "Anantapur"},
    {"name": "Ravi", "town": "Kadapa"},
]
print(len(students))
for s in students:
    print(f"{s['name']} lives in {s['town']}")
```

You see `2`, then `Asha lives in Anantapur` and `Ravi lives in Kadapa`.

## Exercise

1. Make a dictionary about yourself with four keys, and print every key and value with a loop.
2. Add another key to it and print the dictionary again.
3. Make a list of three dictionaries, each with a `name` and `marks`. Print the names of those with marks of `60` or more.
4. Run `print(student["phone"])` and read the error. Then fix it with `get`.

## Left out on purpose

We didn't cover removing pairs, dictionaries inside dictionaries, or the other dictionary functions. Those come when a project needs them.

## Stuck?

**`KeyError: 'phone'`**
The key isn't in the dictionary. Check the spelling, check with `in`, or use `get` with a fallback.

**`NameError: name 'name' is not defined`**
You wrote `student[name]` without quotes. Text keys need quotes: `student["name"]`.

**`SyntaxError`**
Check that each key has a colon after it and that the pairs are separated by commas.

**`{}` is a dictionary, not a set.**
`{}` makes an empty dictionary. Use `set()` for an empty set.

---

Next: [Lesson 12: Dice roller](12-dice-roller.md)
