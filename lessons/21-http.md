# Lesson 21: HTTP

## The idea

**HTTP** is the set of rules computers follow to talk to each other on the web. One computer, the **client**, sends a **request**. Another, the **server**, sends back a **response**. Your browser is a client, and every website is a server. `curl` is a client too, one you use from the terminal.

A request says where to go with a **URL**. Take `https://jsonplaceholder.typicode.com/todos/1`:

- `https` is the scheme. It is HTTP with the conversation kept private.
- `jsonplaceholder.typicode.com` is the host, the computer to talk to.
- `/todos/1` is the path, which thing on that computer you want.

A request also has a **method**, which says what you want done. The four main methods:

| Method | Means | On a to-do list |
|---|---|---|
| `GET` | give me this | read the items |
| `POST` | here is something new | add an item |
| `PUT` | replace this with what I send | change an item |
| `DELETE` | remove this | remove an item |

`POST` and `PUT` send data along with the request, in its **body**. Typing an address into a browser always sends `GET`. So does `curl`, unless you tell it otherwise.

A response has three parts: a **status code**, a number saying how it went; **headers**, extra information about the response; and the **body**, the data itself. The header to know is `content-type`. It names the kind of data in the body, such as `application/json` for JSON or `text/html` for a web page, so the client knows how to read it. The first digit of a status code tells you the kind of outcome:

- `2xx`: it worked. `200` is OK, and `201` is Created.
- `4xx`: the request was wrong. `404` is Not Found.
- `5xx`: the server failed.

Many servers send data meant for programs instead of pages meant for people. Such a server is called an **API**, short for application programming interface. Its data is usually JSON, which you used in Lesson 16.

## Try it

Open a terminal. On Windows, type `curl.exe` wherever these commands say `curl`.

First, a web page:

```bash
curl https://example.com
```

You see HTML, the language web pages are written in. A browser turns it into the page you see on screen:

```
<!doctype html><html lang=en><head>...<title>Example Domain</title>...
```

Now data from an API. `jsonplaceholder.typicode.com` is a free practice server that returns made-up to-do items:

```bash
curl https://jsonplaceholder.typicode.com/todos/1
```

You see JSON:

```
{
  "userId": 1,
  "id": 1,
  "title": "delectus aut autem",
  "completed": false
}
```

It is the same kind of request with a different kind of response. Add `-i` to see the whole response, not just the body:

```bash
curl -i https://jsonplaceholder.typicode.com/todos/1
```

The top of the output looks like this:

```
HTTP/2 200
date: ...
content-type: application/json; charset=utf-8
...

{
  "userId": 1,
  ...
```

The first line is the status line: the HTTP version, then the status code. It may say `HTTP/1.1`, which is the same idea. Each line below it is a header, written `name: value`. There are many, and you can ignore all but `content-type`. Here it says `application/json`, so the body is JSON. (`charset=utf-8` says how the text is encoded. Ignore it.) A blank line comes next, then the body. Run the same command on `https://example.com` and `content-type` says `text/html`, so that body is a web page.

Ask for something that doesn't exist:

```bash
curl -i https://jsonplaceholder.typicode.com/todos/99999
```

The status line says `HTTP/2 404`. A `4xx` means the request asked for something the server doesn't have.

`-X` chooses the method. Without it, `curl` sends `GET`. Add a new item with `POST`:

```bash
curl -i -X POST https://jsonplaceholder.typicode.com/todos
```

The status line says `HTTP/2 201`, Created, and the body is `{"id": 201}`, the id of the new item. Now change and remove an item:

```bash
curl -i -X PUT https://jsonplaceholder.typicode.com/todos/1
curl -i -X DELETE https://jsonplaceholder.typicode.com/todos/1
```

Each answers `200`. This practice server only pretends. Nothing is saved or removed, so a `GET` of `/todos/1` afterwards still returns the same item.

## Exercise

1. Run `curl -i` on `https://jsonplaceholder.typicode.com/users/1`. Write down the status code and the `content-type`.
2. Send a `DELETE` to `https://jsonplaceholder.typicode.com/todos/5`. What status code comes back?
3. Request `https://jsonplaceholder.typicode.com/nothing`. What is the status code, and which range is it in?
4. Which method would you use to add an item to a to-do list? Which to remove one?

## Left out on purpose

We didn't cover how to send data with a request, headers other than `content-type`, the other methods and status codes, or how `https` keeps a conversation private. Those come when a project needs them.

## Stuck?

**`curl: (6) Could not resolve host`**
Your laptop can't reach the server. Check your internet connection and the spelling of the URL.

**On Windows, the output shows `StatusCode` and `RawContent` instead of the response.**
PowerShell ran its own command called `curl`. Type `curl.exe`.

**No status line or headers appear.**
Use a lowercase `-i`. A capital `-I` sends a different kind of request and shows only the headers.

**The headers scroll off the screen.**
Scroll up in the terminal. The status line is at the top.

---

Next: [Lesson 22: Requests](22-requests.md)
