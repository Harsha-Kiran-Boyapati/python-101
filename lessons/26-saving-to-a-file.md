# Lesson 26: Saving to a file

## The idea

A list in memory lasts only as long as the server runs. A file lasts. You already wrote JSON to a file and read it back in Lesson 16, so the server can do the same: save the list to a file after every change, and load it when the server starts.

Two functions do the work. `save_todos` writes the list to `data/todos.json`. `load_todos` reads it back, and if the file doesn't exist yet, as on the first run, it starts with an empty list, as in Lesson 16. The path is `data/todos.json` because you start the server from your project folder, and the `data` folder is the one you made in Lesson 15.

## Build it

You change the same file, `25_todo_api.py`. At the top, add `import json`:

```python
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
```

Replace the line `todos = []` with these two functions and a new line:

```python
def load_todos():
    try:
        with open("data/todos.json") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_todos():
    with open("data/todos.json", "w") as file:
        json.dump(todos, file, indent=2)

todos = load_todos()
```

`todos = load_todos()` has to come after the two functions, because Python reads the file from the top. `indent=2` makes the file easy to read.

Now call `save_todos()` after each change. Add it before `return todo` in `create_todo`, `update_todo` and `delete_todo`:

```python
    todos.append(todo)
    save_todos()
    return todo
```

```python
    todo["done"] = body.done
    save_todos()
    return todo
```

```python
    todos.remove(todo)
    save_todos()
    return todo
```

Save the file, and start the server if it isn't running:

```bash
uv run fastapi dev src/25_todo_api.py
```

In `/docs`, add two to-dos: `{"title": "Buy milk"}` and `{"title": "Study Python"}`. Now open `data/todos.json` in VS Code:

```
[
  {
    "title": "Buy milk",
    "done": false,
    "id": 1
  },
  {
    "title": "Study Python",
    "done": false,
    "id": 2
  }
]
```

Your list is on disk. Stop the server with **Ctrl + C** and start it again. Request the list:

```bash
curl http://127.0.0.1:8000/todos
```

Both to-dos are still there. Update one and delete the other, and the file changes with them. Save the Python file, so the server restarts, and the list is still there too.

## Exercise

1. Stop the server, delete `data/todos.json`, start the server and request `/todos`. What do you see, and which line of code made it work?
2. With the server stopped, add a to-do dictionary to `data/todos.json` by hand, then start the server and request `/todos`.
3. Change the file name to `my_todos.json` in both functions. Where does the new file appear?
4. Add two to-dos, delete the one with the highest `id`, then add another. What `id` does the new one get, and why?

## Left out on purpose

We didn't cover two requests that arrive at the same moment, large amounts of data, or databases.

## Stuck?

**`FileNotFoundError` when I add a to-do**
The `data` folder doesn't exist. Make a folder called `data` in your project folder, next to `src`.

**`JSONDecodeError` when the server starts**
`data/todos.json` is empty or damaged. Delete it and start the server again.

**My to-dos disappear when I restart.**
Check that `save_todos()` is called in all three functions, and that the file is saved before you restart.

**There is a second `todos.json` in `src`.**
You started the server from inside `src`. Start it from your project folder, as shown above.
