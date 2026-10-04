# Lesson 25: To-do API

## The idea

The practice API in Lesson 22 did four things with to-do items: it created them, read them, updated them and deleted them. Programmers call this **CRUD**. Now you build it yourself.

| Operation | Method and path | What it does |
|---|---|---|
| Create | `POST /todos` | adds a to-do |
| Read | `GET /todos` | lists all the to-dos |
| Read | `GET /todos/{todo_id}` | gives one to-do |
| Update | `PUT /todos/{todo_id}` | replaces its title and done flag |
| Delete | `DELETE /todos/{todo_id}` | removes it |

The server keeps its to-dos in a list. Each to-do is a dictionary with an `id`, a `title` and a `done` flag. The `id` identifies one to-do, so an address can name it.

## Build it

You build one file, in four steps. Test each step before the next one.

### Create and list

In the `src` folder, create a new file called `25_todo_api.py` and type:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
todos = []

class Todo(BaseModel):
    title: str
    done: bool = False

@app.get("/todos")
def list_todos():
    return todos

@app.post("/todos", status_code=201)
def create_todo(body: Todo):
    new_id = 1
    for todo in todos:
        if todo["id"] >= new_id:
            new_id = todo["id"] + 1
    todo = body.model_dump()
    todo["id"] = new_id
    todos.append(todo)
    return todo
```

- `Todo` is a model, as in Lesson 24. `done: bool = False` is a field with a default value: if a request leaves `done` out, it is `False`. Like `title: str`, it is a field and not a class variable.
- `todos` is the list that holds everything. It is created once, when the server starts.
- `create_todo` finds the highest `id` in the list and adds one, so no two to-dos share an `id`. `body.model_dump()` turns the model into a dictionary, and the function adds the `id` and appends it.
- `status_code=201` makes the response say `201`, Created, as in Lesson 21.

Start the server from your project folder:

```bash
uv run fastapi dev src/25_todo_api.py
```

Open `http://127.0.0.1:8000/docs`. Click `POST /todos`, choose **Try it out**, and send `{"title": "Buy milk"}`. You see `201` and `{"title":"Buy milk","done":false,"id":1}`. Send `{"title": "Study Python", "done": true}` and you get `id` `2`. Now ask for the list:

```bash
curl http://127.0.0.1:8000/todos
```

You see both to-dos in a list.

### Read one

Change the first line of the file so it also imports `HTTPException`:

```python
from fastapi import FastAPI, HTTPException
```

Add `find_todo` below the `Todo` class, and a new endpoint at the bottom of the file:

```python
def find_todo(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")
```

```python
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    return find_todo(todo_id)
```

`find_todo` loops through the list and returns the to-do with that `id`. If the loop ends without finding one, it raises an error, as in Lesson 9. `HTTPException` is an error that FastAPI turns into a response with the status code and message you give it.

Save the file. The server restarts, and the list is empty again, so add a to-do in `/docs` first. Then:

```bash
curl http://127.0.0.1:8000/todos/1
curl -i http://127.0.0.1:8000/todos/9
```

The first shows the to-do. The second shows `404 Not Found` and `{"detail":"Todo not found"}`.

### Update

Add this at the bottom of the file:

```python
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, body: Todo):
    todo = find_todo(todo_id)
    todo["title"] = body.title
    todo["done"] = body.done
    return todo
```

The function takes two things. FastAPI reads `todo_id` from the address, because the path has `{todo_id}`, and `body` from the body of the request, because its type is a model. `find_todo` returns the dictionary that is in the list itself, so changing it changes the list.

Save the file, add a to-do again, then in `/docs` open `PUT /todos/{todo_id}`, choose **Try it out**, enter `1` for `todo_id`, and send `{"title": "Buy milk and eggs", "done": true}`. You see `200` and the changed to-do.

### Delete

Add this at the bottom of the file:

```python
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    todo = find_todo(todo_id)
    todos.remove(todo)
    return todo
```

`todos.remove(todo)` takes it out of the list, as in Lesson 10. Save the file, add a to-do, and delete it:

```bash
curl -X DELETE http://127.0.0.1:8000/todos/1
curl http://127.0.0.1:8000/todos
```

The first shows the to-do that was removed. The second shows the list without it. Ask for the deleted one with `curl -i http://127.0.0.1:8000/todos/1` and you see `404`.

Your to-do API has all four operations. Save the file once more and request `/todos`. The list is empty. The to-dos lived in the server's memory, and every restart clears it.

## Exercise

1. Write a script called `25_try_it.py` that uses `requests` to add two to-dos, mark one as done, delete the other, and print the list.
2. Send a `POST` with no `title`. Read the response.
3. Delete a to-do that doesn't exist. Read the response.
4. Add a field `priority: int = 1` to `Todo`. Make `update_todo` update it too, and `create_todo` store it.

## Left out on purpose

We didn't cover keeping the to-dos after the server stops, searching the list, or checking who is calling.

## Stuck?

**`NameError: name 'HTTPException' is not defined`**
Add `HTTPException` to the `from fastapi import` line at the top.

**`404` and `{"detail":"Todo not found"}`**
There is no to-do with that `id`. Request `/todos` to see the ones that exist. Remember that saving the file empties the list.

**`405 Method Not Allowed`**
The address exists, but not for that method. Check whether you used `GET`, `POST`, `PUT` or `DELETE` as intended.

**`422`**
Read `loc` and `msg` in the response. A common cause is leaving out `title`, or a `todo_id` that isn't a whole number.

**The to-do list is empty after I save.**
That is expected. Saving restarts the server, and the list lives in memory.

---

Next: [Lesson 26: Saving to a file](26-saving-to-a-file.md)
