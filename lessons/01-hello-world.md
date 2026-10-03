# Lesson 1: Hello world

## The idea

A **notebook** is a page made of **cells**. You type code into a cell, press **Ctrl + Enter** (**Cmd + Enter** on a Mac) to run it, and the answer appears right below.

## Start Jupyter Notebook

1. Open a terminal, as you did in Lesson 0.
2. Move into your project folder and start Jupyter Notebook:

   ```bash
   cd python-101
   uv run jupyter notebook
   ```

3. Your web browser opens with a list of the files in your `scripts` folder. If it doesn't open, copy the link that starts with `http://localhost` from the terminal into your browser.

**Keep that terminal open.** It is what's running Jupyter Notebook. If you close it, the notebook stops.

## Make your first notebook

1. In the browser, double-click the `scripts` folder to open it. Then click **New**, then **Notebook**. If it asks which kernel to use, choose **Python 3 (ipykernel)**. (A *kernel* is the engine that runs your code.)
2. Click the name **Untitled** at the top, change it to `01_hello`, and confirm. The notebook is now saved as `01_hello.ipynb` in your `scripts` folder.

## Try it

Click in the first cell and type:

```python
print("Hello, world")
```

Press **Ctrl + Enter** (**Cmd + Enter** on a Mac). Below the cell you see `Hello, world`.

`print` is a function. It shows what you put inside the brackets. Text goes inside quotes.

## Build it

Change the text inside the quotes to anything you like, and run the cell again. Now add a second line in the same cell:

```python
print("Hello, world")
print("My name is ...")
```

Put your own name in place of the dots, and run the cell. Each `print` makes one new line.

Save with **Ctrl + S** (**Cmd + S** on a Mac).

## Notebook basics

- **Ctrl + Enter** (**Cmd + Enter** on a Mac) runs the cell and keeps it selected, so you can change it and run it again. **Shift + Enter** runs the cell and moves to the next one.
- The **+** button in the toolbar adds a new cell below.
- A `*` beside a cell means it is still running, or waiting for you to type an answer.
- **Kernel → Interrupt** stops a cell that runs for too long. **Kernel → Restart** clears everything the notebook remembers, so run the cells again from the top afterwards.
- **Ctrl + S** (**Cmd + S** on a Mac) saves the notebook.

## Exercise

1. Make your notebook print three lines: your name, the town you live in, and one thing you want to build.
2. Take away one of the closing quotes on purpose and run the cell. Read the error. Put the quote back and run it again.

## Left out on purpose

We didn't explain how `print` works inside, or what kinds of things you can put in the brackets besides text. That comes when you need it.

## Stuck?

**Nothing appears below the cell.**
Look at the left of the cell. A `*` in the square brackets means it is still running. Wait a moment. If it stays, choose **Kernel → Restart** and run the cell again.

**`SyntaxError`**
Something is missing or extra. Check that every opening quote and bracket has a closing one.

**`NameError: name 'Print' is not defined`**
Python cares about capital letters. It must be `print`, all lowercase.

**The page stopped working.**
The terminal running Jupyter Notebook was closed. Open a new terminal, run the two commands above again, then open your `scripts` folder and click `01_hello.ipynb`.

**To stop Jupyter Notebook:** click in the terminal and press **Ctrl + C**. It may ask whether to shut down; type `y` and press Enter.

---

Next: [Lesson 2: Variables and input](02-variables-and-input.md)
