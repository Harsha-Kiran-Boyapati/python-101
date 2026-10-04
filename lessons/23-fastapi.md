# Lesson 23: FastAPI

## The idea

In Lesson 22 you called a to-do API that runs on someone else's server. FastAPI is a package for writing a server like that yourself. In FastAPI, an **endpoint** is an address on your server that runs a function:

```python
@app.get("/")
def home():
    return {"message": "Hello from my server"}
```

The `@app.get("/")` line is a **decorator**, like the `@classmethod` line in Lesson 19. For now, read it as a label that connects an address to the function under it: when a `GET` request arrives at `/`, run `home`. Whatever the function returns is sent back as JSON, so returning a dictionary sends a JSON object.

Your server runs on your own computer. Its address is `127.0.0.1`, which means "this computer", followed by a port number, `8000`. `localhost` means the same thing.

## Build it

In a terminal inside your project folder, install FastAPI:

```bash
uv add "fastapi[standard]"
```

In the `src` folder, create a new file called `23_server.py` and type:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from my server"}
```

Run it from a terminal in your project folder:

```bash
uv run fastapi dev src/23_server.py
```

You see a line saying the server started at `http://127.0.0.1:8000`, and another giving the address of its documentation. **Keep this terminal open.** It is your server, and closing it stops it.

Open a second terminal and send your server a request. On Windows, type `curl.exe`:

```bash
curl http://127.0.0.1:8000/
```

You see `{"message":"Hello from my server"}`. Your own program just answered a request. Paste the same address into your browser and you see the same response.

Now open `http://127.0.0.1:8000/docs` in your browser. FastAPI builds this page for you. It lists every endpoint, and you can click one, choose **Try it out**, then **Execute** to send a request without typing anything.

Add a second endpoint to `23_server.py`, below the first:

```python
@app.get("/about")
def about():
    return {"name": "Harsha", "town": "Anantapur"}
```

Save the file. The server reloads by itself. Request it:

```bash
curl http://127.0.0.1:8000/about
```

You see `{"name":"Harsha","town":"Anantapur"}`.

An address can carry a value. Put a name in curly brackets in the path, and give the function a parameter with the same name. This is a **path parameter**:

```python
@app.get("/hello/{name}")
def hello(name):
    return {"message": f"Hello, {name}!"}
```

Save the file and request it:

```bash
curl http://127.0.0.1:8000/hello/Harsha
```

You see `{"message":"Hello, Harsha!"}`. Whatever you type where `{name}` is becomes the argument `name`.

Add a type hint and FastAPI checks the value too. Python ignores type hints, as Lesson 20 said, but FastAPI reads them:

```python
@app.get("/square/{number}")
def square(number: int):
    return {"number": number, "square": number * number}
```

```bash
curl http://127.0.0.1:8000/square/7
```

You see `{"number":7,"square":49}`. Now give it something that isn't a whole number:

```bash
curl http://127.0.0.1:8000/square/abc
```

You see a `422` response. The status means the request reached the server but the value wasn't acceptable. The body names the problem:

```
{"detail":[{"type":"int_parsing","loc":["path","number"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}
```

`loc` says where the bad value was, `["path","number"]`, and `msg` says what was wrong. Your function never ran.

Your server can be called from Python too. With the server still running, create a file in the `src` folder called `23_ask_server.py` and type:

```python
import requests

response = requests.get("http://127.0.0.1:8000/about")
print(response.json())
```

Run it from the second terminal:

```bash
uv run src/23_ask_server.py
```

You see `{'name': 'Harsha', 'town': 'Anantapur'}`. This is the same `requests` code as Lesson 22, now talking to your own server.

To stop the server, click in its terminal and press **Ctrl + C**.

## Exercise

1. Add a `/double/{number}` endpoint that returns the number doubled, and request it with `curl`.
2. Add a `/numbers` endpoint that returns `{"numbers": [1, 2, 3]}`, and request it with `curl`.
3. Request an address that doesn't exist, such as `/nothing`, and read the response.
4. Remove `: int` from `square` and request `/square/7`. Read the error in the server's terminal, then put it back.

## Left out on purpose

We didn't cover sending data to your server, values after a `?` in the address, or running a server for other people to use.

## Stuck?

**`Failed to spawn: fastapi`**
FastAPI was installed without its command-line tools. Run `uv add "fastapi[standard]"`, with the quotes.

**`curl: (7) Failed to connect`**
The server isn't running. Start it in its own terminal and leave it open.

**`address already in use`**
Another copy of the server is still running. Find its terminal and press **Ctrl + C**, then start it again.

**My change doesn't show up.**
Save the file, then look at the server's terminal for an error message.

**`{"detail":"Not Found"}`**
The address doesn't match any endpoint. Check the spelling of the path.

---

Next: [Lesson 24: Models](24-models.md)
