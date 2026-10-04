import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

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

class Todo(BaseModel):
    title: str
    done: bool = False

def find_todo(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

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
    save_todos()
    return todo

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    return find_todo(todo_id)

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, body: Todo):
    todo = find_todo(todo_id)
    todo["title"] = body.title
    todo["done"] = body.done
    save_todos()
    return todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    todo = find_todo(todo_id)
    todos.remove(todo)
    save_todos()
    return todo
