# Lesson 16: JSON

## The idea

A file holds text, so to save a dictionary or a list, you first turn it into text. **JSON** is the usual way. It is a text format that looks like Python dictionaries and lists:

```
{"name": "Asha", "town": "Anantapur", "marks": [72, 85, 90]}
```

A few details differ from Python. JSON writes `true`, `false` and `null` in lower case, where Python writes `True`, `False` and `None`. JSON text always uses double quotes.

`json` is a module with four functions:

- `json.dumps(data)` turns data into a JSON string.
- `json.loads(text)` turns a JSON string back into data.
- `json.dump(data, file)` writes data into a file as JSON.
- `json.load(file)` reads JSON from a file and gives back the data.

The `s` in `dumps` and `loads` stands for "string".

## Try it

Start a notebook called `jsondata`.

Turn a dictionary into JSON text and back:

```python
import json

student = {"name": "Asha", "town": "Anantapur", "marks": [72, 85, 90]}
text = json.dumps(student)
print(text)
print(type(text))
```

You see the JSON text, then `<class 'str'>`. It is a string now, not a dictionary.

```python
data = json.loads(text)
print(data["name"])
print(type(data))
```

You see `Asha` and `<class 'dict'>`.

See how Python values change:

```python
print(json.dumps({"done": True, "owner": None}))
print(json.loads('{"done": true, "owner": null}'))
```

You see `{"done": true, "owner": null}`, then `{'done': True, 'owner': None}`.

`indent` makes the text easier to read:

```python
print(json.dumps(student, indent=2))
```

You see the same data spread over several lines.

Lists and dictionaries nest. This is a list of dictionaries:

```python
students = [
    {"name": "Asha", "marks": [72, 85]},
    {"name": "Ravi", "marks": [60, 90]},
]
print(json.dumps(students))
```

Save to a file and load it back:

```python
with open("student.json", "w") as file:
    json.dump(student, file)

with open("student.json") as file:
    loaded = json.load(file)
print(loaded["marks"])
```

You see `[72, 85, 90]`. A new file called `student.json` appears in your project folder.

## Build it

Create a new file called `contacts.py` and type:

```python
import json

try:
    with open("contacts.json") as file:
        contacts = json.load(file)
except FileNotFoundError:
    contacts = []

name = input("Name: ")
town = input("Town: ")
contacts.append({"name": name, "town": town})

with open("contacts.json", "w") as file:
    json.dump(contacts, file)

print(f"{len(contacts)} contacts saved:")
for contact in contacts:
    print(contact["name"], "from", contact["town"])
```

Run it from a terminal in your project folder:

```bash
uv run contacts.py
```

Answer `Asha` and `Anantapur`. You see `1 contacts saved:` and `Asha from Anantapur`. Run it again with `Ravi` and `Kadapa`, and you see both contacts.

Now open `contacts.json` in VS Code. It holds your list of dictionaries as JSON text:

```
[{"name": "Asha", "town": "Anantapur"}, {"name": "Ravi", "town": "Kadapa"}]
```

The first time, there is no file, so the `except` starts with an empty list. Each run loads the list, adds a dictionary, and saves the list again.

## Exercise

1. Save a list of three names with `json.dump`, then load it and print each name.
2. Use `json.dumps` with `indent=2` on a dictionary of your own.
3. Run `json.loads('{"x": 1, "y": [2, 3]}')` and print the second value of `y`.
4. Delete `contacts.json` and run `contacts.py` again. What does it print, and why?

## Left out on purpose

We didn't cover changing the details of how JSON is written, or reading JSON from the web. The next lessons come back to that.

## Stuck?

**`JSONDecodeError`**
The text isn't valid JSON. Check for single quotes, a comma after the last item, or `True` where JSON wants `true`. If you read it from a file, the file may be empty. Delete it and run the program again.

**`TypeError: Object of type set is not JSON serializable`**
JSON can't store a set. Turn it into a list first, with `list(my_set)`.

**`AttributeError: 'str' object has no attribute 'read'`**
You gave `json.load` a string. Use `json.loads` for a string, and `json.load` for a file.

---

Next: Lesson 17
