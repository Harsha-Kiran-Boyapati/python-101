# Lesson 22: Requests

## The idea

`requests` is a package that sends HTTP requests from Python. `requests.get` sends a `GET`, and `requests.post`, `requests.put` and `requests.delete` send the other methods from Lesson 21. It gives you back the response, and you can ask it for the status code and the JSON. This lesson uses the practice server from Lesson 21, `jsonplaceholder.typicode.com`, which returns made-up to-do items.

## Try it

In the `src` folder, start a notebook called `22_requests`. In the first cell, type:

```python
import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
print(response.status_code)
```

Run the cell. You see `200`.

`.json()` turns the response into a Python dictionary:

```python
data = response.json()
print(data)
print(type(data))
print(data["title"])
```

You see the dictionary, `<class 'dict'>`, and `delectus aut autem`. JSON writes `false` where Python writes `False`, and `.json()` converts it for you.

Asking for the whole list gives a list of dictionaries:

```python
todos = requests.get("https://jsonplaceholder.typicode.com/todos").json()
print(len(todos))
print(todos[0]["title"])
```

You see `200` and `delectus aut autem`.

Use a loop and a condition to count the finished ones:

```python
done = 0
for todo in todos:
    if todo["completed"]:
        done = done + 1
print(done, "of", len(todos), "are done")
```

A request for something that doesn't exist gets a `404`:

```python
response = requests.get("https://jsonplaceholder.typicode.com/todos/99999")
print(response.status_code)
```

You see `404`.

Now send data. `requests.post` sends a `POST`. Its `json=` takes a dictionary, turns it into JSON and sends it as the body of the request. It also sets the `content-type` header to `application/json`, so the server knows how to read the body:

```python
new = {"title": "Buy milk", "completed": False, "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/todos", json=new)
print(response.status_code)
print(response.json())
```

You see `201`, then the dictionary you sent, with an `id` added: `{'title': 'Buy milk', 'completed': False, 'userId': 1, 'id': 201}`. The server answers with the item it created.

`requests.put` replaces an item, and `requests.delete` removes one:

```python
changed = {"id": 1, "title": "Buy milk", "completed": True, "userId": 1}
response = requests.put("https://jsonplaceholder.typicode.com/todos/1", json=changed)
print(response.status_code)
print(response.json())
```

You see `200`, then the item you sent.

```python
response = requests.delete("https://jsonplaceholder.typicode.com/todos/1")
print(response.status_code)
```

You see `200`. As in Lesson 21, this practice server only pretends, so nothing is really saved or removed.

## Build it

In VS Code, create a new file in the `src` folder called `22_todos.py` and type:

```python
import requests

number = input("Todo number: ")
response = requests.get(f"https://jsonplaceholder.typicode.com/todos/{number}")

if response.status_code == 200:
    todo = response.json()
    print(todo["title"])
else:
    print("Not found")
```

Save it and run it from a terminal in your `src` folder:

```bash
uv run 22_todos.py
```

Answer `3`. You see `fugiat veniam minus`. Run it again with `99999` and you see `Not found`.

## Exercise

1. Request `https://jsonplaceholder.typicode.com/users/1` and print the `name` and `email`.
2. Count how many of the `200` to-do items have `userId` equal to `1`.
3. Request a to-do number that doesn't exist, and print its status code.
4. Send a `POST` with a to-do of your own, and print the `id` the server gives it.

## Left out on purpose

We didn't cover extra information a request can carry, or handling a lost internet connection. Those come when a project needs them.

## Stuck?

**`ModuleNotFoundError: No module named 'requests'`**
Run `uv add requests` in a terminal inside your project folder. See Lesson 14.

**`ConnectionError`**
Your laptop can't reach the server. Check your internet connection and the spelling of the URL.

**`KeyError`**
The dictionary has no key with that name. Print the dictionary to see the keys.

**`JSONDecodeError`**
The response wasn't JSON. Print `response.status_code` and `response.text` to see what came back.

---

Next: [Lesson 23: FastAPI](23-fastapi.md)
