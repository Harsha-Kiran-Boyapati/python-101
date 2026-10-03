# Lesson 13: Dice roller

## The idea

Write a program that rolls any number of dice, with any number of sides, and reports what came up. It uses what you've learned:

- A function, `roll`, rolls one die.
- A list, `rolls`, holds every roll.
- A dictionary, `counts`, records how many times each face came up.
- A set, `set(rolls)`, finds the different faces.

## Build it

Open your `python-101` folder in VS Code. In the `scripts` folder, create a new file called `13_dice.py` and type:

```python
import random

def roll(sides):
    return random.randint(1, sides)

sides = int(input("How many sides? "))
count = int(input("How many dice? "))

rolls = []
for i in range(count):
    rolls.append(roll(sides))

counts = {}
for r in rolls:
    counts[r] = counts.get(r, 0) + 1

print("Rolls:", rolls)
print("Total:", sum(rolls))
print("Different faces:", len(set(rolls)))
for face in range(1, sides + 1):
    print(face, "came up", counts.get(face, 0), "times")
```

Save it, open a terminal in your `scripts` folder, and run it:

```bash
uv run 13_dice.py
```

Answer `6` sides and `10` dice. You see something like this, but your rolls will differ:

```
How many sides? 6
How many dice? 10
Rolls: [4, 1, 6, 6, 3, 2, 6, 5, 4, 1]
Total: 38
Different faces: 6
1 came up 2 times
2 came up 1 times
3 came up 1 times
4 came up 2 times
5 came up 1 times
6 came up 3 times
```

The line `counts[r] = counts.get(r, 0) + 1` does the counting. `counts.get(r, 0)` is how many times `r` has come up so far, or `0` if it hasn't yet, and the line stores that number plus one.

## Exercise

1. Print the highest and lowest roll, using `max` and `min`.
2. Roll one die over and over until a six comes up, and print how many rolls it took.
3. Roll `600` dice with `6` sides. Are the counts close to `100` each?

## Left out on purpose

We didn't cover checking that the answers are sensible, or drawing a chart of the counts. Those come when a project needs them.

## Stuck?

**`can't open file ... No such file or directory`**
The terminal is in the wrong folder, or the file name is different. Run `uv run 13_dice.py` from the `scripts` folder.

**`KeyError`**
You used `counts[face]` for a face that never came up. Use `counts.get(face, 0)`.

**`ValueError: invalid literal for int()`**
What was typed can't become a whole number. Type digits only.

**`AttributeError: partially initialized module 'random'`**
You named a file `random.py`. Rename it.

---

Next: [Lesson 14: Modules and packages](14-modules-and-packages.md)
