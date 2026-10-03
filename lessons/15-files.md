# Lesson 15: Files

## The idea

When a program stops, its variables disappear. A **file** keeps text on your disk, so a program can remember things between runs.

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

A file name on its own, like `"notes.txt"`, means a file in the folder the program runs from.

## Try it

In the `scripts` folder, start a notebook called `15_files`.

Write two lines into a file:

```python
with open("notes.txt", "w") as file:
    file.write("Hello from a file\n")
    file.write("Second line\n")
print("saved")
```

You see `saved`. A new file called `notes.txt` appears in your `scripts` folder. Open it in VS Code to see what's inside.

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

Reading a file that doesn't exist is an error you can catch, as in Lesson 9:

```python
try:
    with open("missing.txt") as file:
        print(file.read())
except FileNotFoundError:
    print("No such file yet")
```

You see `No such file yet`.

## Build it

In the `scripts` folder, create a new file called `15_notes.py` and type:

```python
note = input("Write a note: ")
with open("my_notes.txt", "a") as file:
    file.write(note + "\n")

print("All notes:")
with open("my_notes.txt") as file:
    for line in file:
        print(line.strip())
```

Run it from a terminal in your `scripts` folder:

```bash
uv run 15_notes.py
```

Type a note. You see `All notes:` and your note. Run it again with another note, and you see both. The notes stay in `my_notes.txt` between runs.

## Exercise

1. Write three lines of your own into a file, then read them back with a loop.
2. Change `15_notes.py` so it numbers each note when it prints them.
3. Delete `my_notes.txt` and run `15_notes.py` again. What happens, and why?
4. Open a file that doesn't exist without `try`, and read the error.

## Left out on purpose

We didn't cover reading a file into a list, files that aren't text, spreadsheets, or files in other folders. Those come when a project needs them.

## Stuck?

**`FileNotFoundError: No such file or directory`**
The file isn't in the folder the program runs from. A notebook runs from the folder it is saved in, and `uv run` runs from the terminal's folder. Check the file's name and where it is.

**My file lost its old contents.**
Mode `"w"` replaces the whole file. Use `"a"` to add to the end.

**Every line prints with a blank line after it.**
Each line already ends with a newline. Use `line.strip()`.

---

Next: [Lesson 16: JSON](16-json.md)
