# Lesson 0: Set up your laptop

Install the tools you need for this course. You only do this once. No code yet; that starts in the next lesson.

If something goes wrong, see [Stuck?](#stuck).

## The idea

You need four tools:

| Tool | What it is |
|---|---|
| **Python** | The language you'll learn |
| **VS Code** | Where you keep your files and write your programs |
| **uv** | A small helper that installs Python for you and keeps each project tidy |
| **Jupyter Notebook** | A notebook that opens in your web browser, where you try a little code and see the answer straight away |

You'll type instructions into a **terminal**. A terminal is just a plain window where you type a command and the computer answers. You can't break anything by typing the commands on this page.

## Step 1: Install VS Code

1. Go to [code.visualstudio.com](https://code.visualstudio.com).
2. Download the version for your laptop (Windows, Mac or Linux) and install it. The default options are fine.
3. Open it once to check that it starts, then close it.

## Step 2: Open a terminal

- **Windows:** press the Start key, type `PowerShell`, and press Enter. Use *PowerShell*, not Command Prompt.
- **Mac:** press Cmd + Space, type `Terminal`, and press Enter.
- **Linux:** open your terminal app.

## Step 3: Install uv

Copy the command for your laptop, paste it into the terminal, and press Enter.

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Mac or Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Wait until it finishes. Then **close the terminal and open a new one.** The old window doesn't know about uv yet.

Check that it worked:

```bash
uv --version
```

You should see something like `uv 0.12.21`. The number may be different, and that's fine. If you see "not found" instead, go to [Stuck?](#stuck).

## Step 4: Make your project folder

In the terminal, type these lines one at a time, pressing Enter after each:

```bash
uv init --bare python-101
cd python-101
code .
```

What each line does:

- `uv init --bare python-101` makes a new folder called `python-101` for your work.
- `cd python-101` moves you into that folder.
- `code .` opens the folder in VS Code.

If `code .` says it isn't found, open VS Code yourself, choose **File → Open Folder**, and pick the `python-101` folder.

Now make two folders inside it. In VS Code's file list on the left, click the **New Folder** button and name the first one `syntax`. Make another one called `apps`.

- `syntax` is for notebooks where you *try things*.
- `apps` is for programs you'll *run again*.

## Step 5: Check that Jupyter Notebook opens

1. In VS Code's menu, choose **Terminal → New Terminal**. A terminal opens at the bottom, already inside your `python-101` folder.
2. Type:

   ```bash
   uv run --with notebook jupyter notebook
   ```

3. The first time takes a while, because uv downloads Jupyter Notebook. After that, your web browser opens with Jupyter Notebook. If it doesn't, the terminal prints a link that starts with `http://localhost`. Copy it into your browser.
4. The page that opens lists your files. You should see your `syntax` and `apps` folders. That's all you need to check.
5. To stop Jupyter Notebook, click in the terminal and press **Ctrl + C**. It may ask whether to shut down; type `y` and press Enter. Closing the browser tab on its own doesn't stop it.

## Step 6: One check for later

You'll use a tool called `curl` later in the course. Check that you have it. In the terminal:

**Windows (PowerShell):**

```powershell
curl.exe --version
```

**Mac or Linux:**

```bash
curl --version
```

Any version number is fine. On Windows, always type `curl.exe` with the `.exe`, because plain `curl` in PowerShell can behave differently.

## Left out on purpose

We didn't explain what a *virtual environment* is, what the `pyproject.toml` file does, or how uv works inside. You don't need any of it yet. We'll come back to it when it's useful.

## Stuck?

**"uv" is not found.**
Close the terminal, open a new one, and type `uv --version` again. This fixes it most of the time.

**The install command is blocked on Windows.**
Check that you opened *PowerShell*, not the older Command Prompt, and that you pasted the whole line.

**`code .` is not found.**
Open VS Code yourself and use **File → Open Folder**.

**The browser didn't open.**
Copy the link that starts with `http://localhost` from the terminal into your browser.

**The notebook page stopped working.**
The terminal running Jupyter Notebook was closed. Open a new terminal in the `python-101` folder and run `uv run --with notebook jupyter notebook` again.

**Red text in the terminal.**
Read the last line, then copy it into a search engine, or send a screenshot to the address in the video description.

---

Next: [Lesson 1: Hello world](01-hello-world.md)
