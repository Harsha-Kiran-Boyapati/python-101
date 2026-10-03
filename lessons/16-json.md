# Lesson 16: JSON

## The idea

A file holds text, so to save a dictionary or a list, you first turn it into text. **JSON** is the usual way. It is a text format built from a few pieces. Here are the pieces on their own, as they would appear in a `.json` file.

A string, in double quotes:

```json
"Harsha"
```

A number:

```json
72
```

`true`, `false` and `null`, in lower case:

```json
true
```

```json
null
```

An **array**, a list of values in square brackets:

```json
[72, 85, 90]
```

An **object**, pairs of a key and a value in curly brackets:

```json
{"name": "Harsha", "age": 15}
```

Arrays and objects can hold other arrays and objects, so JSON nests:

```json
{
  "name": "Harsha",
  "marks": [72, 85, 90],
  "address": {"town": "Anantapur", "pin": "515001"},
  "scholarship": null
}
```

The rules:

- A key is always a string in double quotes. `{"name": "Harsha"}` is valid. `{name: "Harsha"}` is not.
- A value can be a string, a number, `true`, `false`, `null`, an array or an object.
- Strings use double quotes only. Single quotes are not valid JSON.
- There is no comma after the last item, and no comments.

Python turns each piece into a value you already know:

| JSON | Python |
|---|---|
| object | dictionary |
| array | list |
| string | string |
| number | `int` |
| `true`, `false` | `True`, `False` |
| `null` | `None` |

`json` is a module with four functions:

- `json.dumps(data)` turns data into a JSON string.
- `json.loads(text)` turns a JSON string back into data.
- `json.dump(data, file)` writes data into a file as JSON.
- `json.load(file)` reads JSON from a file and gives back the data.

The `s` in `dumps` and `loads` stands for "string".

## Try it

In the `src` folder, start a notebook called `16_json_data`.

Turn a dictionary into JSON text and back:

```python
import json

student = {"name": "Harsha", "town": "Anantapur", "marks": [72, 85, 90]}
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

You see `Harsha` and `<class 'dict'>`.

See how Python values change:

```python
print(json.dumps({"done": True, "owner": None}))
print(json.loads('{"done": true, "owner": null}'))
```

You see `{"done": true, "owner": null}`, then `{'done': True, 'owner': None}`.

JSON keys are always strings. If you use a number as a key, `dumps` turns it into a string:

```python
print(json.dumps({1: "one"}))
print(json.loads('{"1": "one"}'))
```

You see `{"1": "one"}`, then `{'1': 'one'}`. Both times the key is the string `"1"`, not the number `1`.

An object inside an object comes back as a dictionary inside a dictionary. Use one key after another to reach into it:

```python
data = json.loads('{"name": "Harsha", "address": {"town": "Anantapur"}}')
print(data["address"]["town"])
```

You see `Anantapur`.

`indent` makes the text easier to read:

```python
print(json.dumps(student, indent=2))
```

You see the same data spread over several lines.

Lists and dictionaries nest. This is a list of dictionaries:

```python
students = [
    {"name": "Harsha", "marks": [72, 85]},
    {"name": "Ravi", "marks": [60, 90]},
]
print(json.dumps(students))
```

Save to a file and load it back:

```python
with open("../data/student.json", "w") as file:
    json.dump(student, file)

with open("../data/student.json") as file:
    loaded = json.load(file)
print(loaded["marks"])
```

You see `[72, 85, 90]`. A new file called `student.json` appears in your `data` folder.

## Build it

In the `src` folder, create a new file called `16_contacts.py` and type:

```python
import json

try:
    with open("../data/contacts.json") as file:
        contacts = json.load(file)
except FileNotFoundError:
    contacts = []

name = input("Name: ")
town = input("Town: ")
contacts.append({"name": name, "town": town})

with open("../data/contacts.json", "w") as file:
    json.dump(contacts, file)

print(f"{len(contacts)} contacts saved:")
for contact in contacts:
    print(contact["name"], "from", contact["town"])
```

Run it from a terminal in your `src` folder:

```bash
uv run 16_contacts.py
```

Answer `Harsha` and `Anantapur`. You see `1 contacts saved:` and `Harsha from Anantapur`. Run it again with `Ravi` and `Kadapa`, and you see both contacts.

Now open `contacts.json` from your `data` folder in VS Code. It holds your list of dictionaries as JSON text:

```
[{"name": "Harsha", "town": "Anantapur"}, {"name": "Ravi", "town": "Kadapa"}]
```

The first time, there is no file, so the `except` starts with an empty list. Each run loads the list, adds a dictionary, and saves the list again.

## Exercise

1. Save a list of three names with `json.dump`, then load it and print each name.
2. Use `json.dumps` with `indent=2` on a dictionary of your own.
3. Run `json.loads('{"x": 1, "y": [2, 3]}')` and print the second value of `y`.
4. Delete `contacts.json` from your `data` folder and run `16_contacts.py` again. What does it print, and why?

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

Next: [Lesson 17: Classes and instances](17-classes-and-instances.md)
