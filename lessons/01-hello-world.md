# Lesson 1: Hello world

Run your first code in a notebook and make the computer print a message you wrote.

## The idea

A **notebook** is a page made of **cells**. You type code into a cell, press **Ctrl + Enter** (**Cmd + Enter** on a Mac) to run it, and the answer appears right below.

`print` is a **function**: a named piece of code that does one job. This one shows something on the screen. The thing you want shown goes inside the brackets. Text goes inside quotes, so Python knows it is text and not code.

## Start Jupyter Notebook

1. Open a terminal, as you did in Lesson 0.
2. Move into your project folder and start Jupyter Notebook:

   ```bash
   cd python-101
   uv run --with notebook jupyter notebook
   ```

3. Your web browser opens with a list of the files in your `python-101` folder. If it doesn't open, copy the link that starts with `http://localhost` from the terminal into your browser.

**Keep that terminal open.** It is what's running Jupyter Notebook. If you close it, the notebook stops.

## Make your first notebook

1. In the browser, click **New**, then **Notebook**. If it asks which kernel to use, choose **Python 3 (ipykernel)**. (A *kernel* is the engine that runs your code.)
2. Click the name **Untitled** at the top, change it to `basics`, and confirm. The notebook is now saved as `basics.ipynb` in your `python-101` folder.

## Try it

Click in the first cell and type:

```python
2 + 2
```

Press **Ctrl + Enter** (**Cmd + Enter** on a Mac). Below the cell you see `4`.

Click the **+** button in the toolbar to add a new cell below, click in it, and type:

```python
print("Hello, world")
```

Press **Ctrl + Enter** (**Cmd + Enter** on a Mac). Below the cell you see `Hello, world`.

## Build it

Change the text inside the quotes to anything you like, and run the cell again. Now add a second line in the same cell:

```python
print("Hello, world")
print("My name is ...")
```

Put your own name in place of the dots, and run the cell. Each `print` makes one new line.

Save with **Ctrl + S** (**Cmd + S** on a Mac).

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
The terminal running Jupyter Notebook was closed. Open a new terminal, run the two commands above again, and click your `basics.ipynb` in the file list.

**To stop Jupyter Notebook:** click in the terminal and press **Ctrl + C**. It may ask whether to shut down; type `y` and press Enter.

---

Next: Lesson 2
