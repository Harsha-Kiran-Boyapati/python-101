# Lesson 10: Lists

## The idea

A **list** holds many values in order. You write it in square brackets, with commas between the values:

```python
marks = [72, 85, 90]
```

Each value has a position number, called its **index**, and the first index is `0`, not `1`. `marks[0]` is `72`, and `marks[2]` is `90`. A negative index counts from the end: `marks[-1]` is the last value.

A list can change: you can add values, replace them, remove them, and loop over them. Its type is `list`.

## Try it

In the `src` folder, start a notebook called `10_lists`.

In the first cell, type:

```python
marks = [72, 85, 90]
print(marks)
print(type(marks))
```

Run the cell. You see `[72, 85, 90]` and `<class 'list'>`.

Positions:

```python
print(marks[0])
print(marks[2])
print(marks[-1])
```

You see `72`, `90` and `90`.

`len` counts the values:

```python
print(len(marks))
```

You see `3`.

Loop over a list:

```python
for m in marks:
    print(m)
```

You see `72`, `85` and `90`. The loop variable takes each value in turn, as it did with `range` and with the letters of a string.

Add a value and replace a value:

```python
marks.append(60)
print(marks)
marks[1] = 88
print(marks)
```

You see `[72, 85, 90, 60]`, then `[72, 88, 90, 60]`. `append` adds to the end. `marks[1] = 88` replaces the value at index `1`.

Check whether a value is in a list:

```python
print(88 in marks)
print(50 in marks)
```

You see `True`, then `False`.

Three built-in functions work on a list of numbers:

```python
print(sum(marks))
print(max(marks))
print(min(marks))
```

You see `310`, `90` and `60`.

A list can hold text too:

```python
names = ["Harsha", "Ravi", "Meena"]
for name in names:
    print(f"Hello, {name}!")
```

Take values out of a list. `remove` takes out the first value equal to the one you give. `pop` takes out the value at a position and gives it back to you. `pop()` takes the last value, and `pop(0)` takes the first:

```python
tasks = ["buy milk", "call Ravi", "study"]
tasks.remove("call Ravi")
print(tasks)
last = tasks.pop()
print(last)
print(tasks)
first = tasks.pop(0)
print(first)
print(tasks)
```

You see `['buy milk', 'study']`, `study`, `['buy milk']`, `buy milk` and `[]`.

## Exercise

1. Make a list of five names and print each name with its length.
2. Start with an empty list, `[]`, append three numbers to it, and print their total.
3. Run `print(marks[10])` and read the error.
4. Start with `["a", "b", "c", "d"]`. Remove `"b"`, pop the last value, then print the list and the value you popped.

## Left out on purpose

We didn't cover cutting out part of a list, sorting, or lists inside lists. Those come when a project needs them.

## Stuck?

**`IndexError: list index out of range`**
The index is too big. A list of three values has indexes `0`, `1` and `2`.

**My first value is missing, or I'm one off.**
Indexes start at `0`. The first value is `marks[0]`.

**`TypeError: list indices must be integers or slices, not str`**
You used text where a number belongs. Use a whole number for the index.

**`ValueError: list.remove(x): x not in list`**
The value you asked `remove` to take out isn't in the list. Check the spelling, or test with `in` first.

**`IndexError: pop from empty list`**
There is nothing left to pop. Check `len` first.

**`NameError`**
The cell that creates the list hasn't been run. Run it first.

---

Next: [Lesson 11: Sets](11-sets.md)
