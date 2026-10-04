# Lesson 24: Models

## The idea

In Lesson 22 you sent a dictionary to a server with `requests.post`. To receive data like that in your own server, you describe what you expect with a **model**: a class that lists the fields and their types. FastAPI uses a package called **Pydantic** for models. It was installed along with FastAPI. A model class gets its checking from Pydantic's `BaseModel`:

```python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    marks: int
```

Read `class Student(BaseModel)` as a pattern: the brackets say that `Student` gets its checking from `BaseModel`. Each line inside the class declares a **field**, with its name and its type.

A field looks like a class variable from Lesson 19, but it isn't one. Every instance of the class has its own value for each field, as with instance variables. When you create an instance of a model, Pydantic checks the values against the types and raises an error if one is missing or of the wrong type.

## Try it

In the `src` folder, start a notebook called `24_models`. In the first cell, type:

```python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    marks: int

ravi = Student(name="Ravi", marks=72)
print(ravi)
print(ravi.name)
print(ravi.marks)
```

Run the cell. You see `name='Ravi' marks=72`, `Ravi` and `72`. `ravi` is an instance of `Student`, and you reach its fields the way you reach any instance's variables.

`.model_dump()` turns an instance into a dictionary:

```python
print(ravi.model_dump())
```

You see `{'name': 'Ravi', 'marks': 72}`.

Now give it a mark that isn't a number. The error is a `ValueError`, so you can catch it as in Lesson 9:

```python
try:
    Student(name="Ravi", marks="abc")
except ValueError as error:
    print(error)
```

You see a message that names the field and says what was wrong:

```
1 validation error for Student
marks
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='abc', input_type=str]
```

A missing field gives a similar message:

```python
try:
    Student(name="Ravi")
except ValueError as error:
    print(error)
```

You see `marks` and `Field required`.

## Build it

In the `src` folder, create a new file called `24_server.py` and type:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    marks: int

@app.post("/students")
def add_student(student: Student):
    return {"message": f"Welcome, {student.name}!", "marks": student.marks}
```

`@app.post("/students")` connects `POST` requests for `/students` to the function, as `@app.get` does for `GET`. The parameter `student: Student` tells FastAPI to read the body of the request as a `Student`. It checks the body, creates the instance, and passes it in.

Stop any server that is still running with **Ctrl + C**, then start this one:

```bash
uv run fastapi dev src/24_server.py
```

Open `http://127.0.0.1:8000/docs`. Click `POST /students`, then **Try it out**. The body box is already filled with an example built from your model. Change the values, for example `"name": "Ravi"` and `"marks": 72`, and click **Execute**. Under **Server response** you see `200` and `{"message":"Welcome, Ravi!","marks":72}`.

Now send it from Python. In the `src` folder, create a file called `24_send.py` and type:

```python
import requests

student = {"name": "Ravi", "marks": 72}
response = requests.post("http://127.0.0.1:8000/students", json=student)
print(response.status_code)
print(response.json())
```

With the server still running, run it from a second terminal:

```bash
uv run src/24_send.py
```

You see `200` and `{'message': 'Welcome, Ravi!', 'marks': 72}`. This is the `requests.post` from Lesson 22, sending to your own server.

Change `72` to `"abc"` in `24_send.py` and run it again. You see `422`, and `response.json()` shows the same kind of message as the notebook, with `["body", "marks"]` in `loc`. Your function never ran, because the body failed the check.

## Exercise

1. In `24_send.py`, leave out `"name"` and run it. Read the response.
2. Add a field `town: str` to `Student` in `24_server.py`. Send a student with and without a town.
3. Make `add_student` return `student.model_dump()` as well.
4. Request `/students` with `curl http://127.0.0.1:8000/students`. That is a `GET`, and the address only accepts `POST`. What status code comes back?

## Left out on purpose

We didn't use `curl` to send a body, because writing JSON in a terminal works differently on Windows and Mac. We also didn't cover fields with default values, or models inside models.

## Stuck?

**`ModuleNotFoundError: No module named 'pydantic'`**
Pydantic comes with FastAPI. Run `uv add "fastapi[standard]"` in your project folder.

**`422` and I don't know why.**
Read `loc` and `msg` in the response. `loc` is where the bad value was, and `msg` is what was wrong with it.

**`405 Method Not Allowed`**
The address exists, but not for that method. A `POST` endpoint can't be requested with `GET`.

**`ConnectionError` in `24_send.py`.**
The server isn't running. Start it in the first terminal and leave it open.

---

Next: [Lesson 25: To-do API](25-todo-api.md)
