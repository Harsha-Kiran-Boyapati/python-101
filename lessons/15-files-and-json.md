# Lesson 15: Files and JSON

## The idea

When a program stops, its variables disappear. A **file** keeps data on your disk, so a program can remember things between runs.

`open` opens a file. It takes the file's name and a mode:

- `"w"` writes. It creates the file, or replaces it if it already exists.
- `"a"` appends. It adds to the end without erasing.
- `"r"` reads. This is the default.

Write `open` inside a `with` block. The `with` line ends with a colon, and the file closes by itself when the indented lines end:

```python
with open("notes.txt", "w") as file:
    file.write("Hello from a file\n")
```

`file.write` puts text into the file, and `\n` starts a new line. `file.read()` gives back all the text in the file.

A file holds text, so to save a dictionary or a list, you turn it into **JSON**: a text format that looks like Python dictionaries and lists. `json` is a module. `json.dump(data, file)` writes data to a file as JSON, and `json.load(file)` reads it back as a dictionary or list.

A file name on its own, like `"notes.txt"`, means a file in the folder the program runs from.

## Try it

Start a notebook called `files`.

Write two lines into a file:

```python
with open("notes.txt", "w") as file:
    file.write("Hello from a file\n")
    file.write("Second line\n")
print("saved")
```

You see `saved`. A new file called `notes.txt` appears in your project folder. Open it in VS Code to see what's inside.

Read it back:

```python
with open("notes.txt", "r") as file:
    text = file.read()
print(text)
```

You see both lines.

Loop over the lines. `.strip()` removes the newline at the end of each line, which `print` would otherwise double:

```python
with open("notes.txt") as file:
    for line in file:
        print(line.strip())
```

You see `Hello from a file` and `Second line`.

Add a line without erasing the others:

```python
with open("notes.txt", "a") as file:
    file.write("Third line\n")

with open("notes.txt") as file:
    print(file.read())
```

You see all three lines. Using `"w"` here instead would have erased the first two.

Save a dictionary as JSON:

```python
import json

student = {"name": "Asha", "town": "Anantapur", "marks": [72, 85, 90]}
with open("student.json", "w") as file:
    json.dump(student, file)

with open("student.json") as file:
    print(file.read())
```

You see `{"name": "Asha", "town": "Anantapur", "marks": [72, 85, 90]}`. That is the dictionary written as text.

Load it back:

```python
with open("student.json") as file:
    loaded = json.load(file)
print(loaded["name"])
print(loaded["marks"])
print(type(loaded))
```

You see `Asha`, `[72, 85, 90]` and `<class 'dict'>`. The dictionary came back.

A file that doesn't exist gives an error you can catch, as in Lesson 9:

```python
try:
    with open("missing.json") as file:
        data = json.load(file)
except FileNotFoundError:
    print("No saved file yet")
```

You see `No saved file yet`.

## Build it

Create a new file called `visits.py` and type:

```python
import json

try:
    with open("visits.json") as file:
        visits = json.load(file)
except FileNotFoundError:
    visits = 0

visits = visits + 1
print(f"This program has run {visits} times")

with open("visits.json", "w") as file:
    json.dump(visits, file)
```

Run it from a terminal in your project folder:

```bash
uv run visits.py
```

You see `This program has run 1 times`. Run it again, and again. It says `2`, then `3`. The count survives because it is saved in `visits.json`.

## Exercise

1. Write three lines of your own into a file, then read them back with a loop.
2. Save a list of three names with `json.dump`, then load it and print each name.
3. Delete `visits.json` and run `visits.py` again. What does it print, and why?
4. Open a file that doesn't exist without `try`, and read the error.

## Left out on purpose

We didn't cover reading a file line by line into a list, files that aren't text, spreadsheets, or files in other folders. Those come when a project needs them.

## Stuck?

**`FileNotFoundError: No such file or directory`**
The file isn't in the folder the program runs from. A notebook runs from the folder it is saved in, and `uv run` runs from the terminal's folder. Check the file's name and where it is.

**`JSONDecodeError`**
The file is empty or isn't valid JSON. This can happen if a program stopped before it finished writing. Delete the file and run the program again.

**`TypeError: Object of type set is not JSON serializable`**
JSON can't store a set. Turn it into a list first, with `list(my_set)`.

**My file lost its old contents.**
Mode `"w"` replaces the whole file. Use `"a"` to add to the end.

**Every line prints with a blank line after it.**
Each line already ends with a newline. Use `line.strip()`.

---

Next: Lesson 16
