# Lesson 21: HTTP and requests

## The idea

When a program talks to a website, it sends a **request** to a **server**, and the server sends back a **response**. A **URL** says where to send it.

Many servers return data instead of web pages. That data is usually **JSON**: text that looks like a Python dictionary or list. A response also has a **status code**, a number saying how it went. `200` means OK, and `404` means not found.

`curl` sends a request from the terminal. `requests` sends one from Python. This lesson uses a free practice server, `jsonplaceholder.typicode.com`, which returns made-up to-do items.

## Try it

First, in a terminal, send a request with `curl`. On Windows, type `curl.exe`:

```bash
curl https://jsonplaceholder.typicode.com/todos/1
```

You see a JSON response:

```
{
  "userId": 1,
  "id": 1,
  "title": "delectus aut autem",
  "completed": false
}
```

Now the same request from Python. In the `scripts` folder, start a notebook called `21_web`. In the first cell, type:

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

## Build it

In VS Code, create a new file in the `scripts` folder called `21_todos.py` and type:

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

Save it and run it from a terminal in your `scripts` folder:

```bash
uv run 21_todos.py
```

Answer `3`. You see `fugiat veniam minus`. Run it again with `99999` and you see `Not found`.

## Exercise

1. Request `https://jsonplaceholder.typicode.com/users/1` and print the `name` and `email`.
2. Count how many of the `200` to-do items have `userId` equal to `1`.
3. Request a to-do number that doesn't exist, and print its status code.

## Left out on purpose

We didn't cover sending data to a server, extra information a request can carry, or handling a lost internet connection. Those come when a project needs them.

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

Next: [Lesson 22: A first server](22-a-first-server.md)
