# Lesson 4: Strings

## The idea

A **string** is text: a value written inside quotes. Single or double quotes both work, as long as the closing quote matches the opening one: `'Harsha'` or `"Harsha"`.

Things you can do with strings:

- Join two strings with `+`.
- Count the characters with `len`.
- Change the case with `.upper()` and `.lower()`. These are functions that belong to a string, and you call them with a dot after the string.
- Put variables inside text with an **f-string**: write an `f` before the opening quote, and put each variable inside curly brackets `{}`.
- Turn a number into text with `str()`.
- Pick out one character by its position, or a part of the string with a **slice**. Positions start at 0, as in `range`, and negative positions count from the end: `-1` is the last character. `name[0:3]` takes the characters from position 0 up to, but not including, position 3. Leave out a number to go to the start or the end: `name[:3]` and `name[3:]`.
- Tidy and cut text with `.strip()`, `.split()`, `.replace()` and `.startswith()`, and put pieces back together with `.join()`.

## Try it

In the `src` folder, start a notebook called `04_strings`.

In the first cell, type:

```python
print("Hello")
print('Hello')
```

Run the cell. Both lines print `Hello`.

Joining strings:

```python
first = "Harsha"
last = "Kiran"
print(first + last)
print(first + " " + last)
```

You see `HarshaKiran`, then `Harsha Kiran`. `+` joins exactly what you give it, so the space has to be a string of its own.

Length and case:

```python
name = "Harsha"
print(len(name))
print(name.upper())
print(name.lower())
```

You see `6`, `HARSHA` and `harsha`.

An f-string:

```python
name = "Harsha"
town = "Anantapur"
print(f"Hello, {name} from {town}!")
```

You see `Hello, Harsha from Anantapur!`. Python replaces `{name}` and `{town}` with their values.

An f-string also works with numbers, which `+` does not:

```python
age = 15
print(f"{name} is {age} years old")
```

You see `Harsha is 15 years old`. `name + age` would give a `TypeError`, because `+` only joins text to text.

`str()` turns a number into text, so that `+` can join it:

```python
print("Age: " + str(age))
```

You see `Age: 15`. An f-string does the same job with less to type, so you will use `str()` mostly when a function wants text and you have a number.

Pick out characters by position:

```python
name = "Harsha"
print(name[0])
print(name[1])
print(name[-1])
```

You see `H`, `a` and `a`. Position 0 is the first character, and `-1` is the last. Now take a part of the string, a slice:

```python
print(name[0:3])
print(name[3:])
print(name[:3])
```

You see `Har`, `sha` and `Har`. `name[0:3]` stops before position 3, just as `range(0, 3)` stops before 3. A position past the end is an error:

```python
print(name[10])
```

You see `IndexError: string index out of range`.

Real text is often untidy: spaces around it, or several values packed into one line. These functions clean it up and cut it apart:

```python
line = "  Harsha,Anantapur,15  "
print(line.strip())
parts = line.strip().split(",")
print(parts)
print(parts[1])
```

You see `Harsha,Anantapur,15`, then `['Harsha', 'Anantapur', '15']`, then `Anantapur`. `.strip()` removes the spaces at both ends. `.split(",")` cuts the string at every comma and gives back a list of the pieces. A list holds several values in order, and you pick one out with its position, as with a string. Lesson 10 covers lists.

`.join()` does the opposite: it puts a list of strings together with a string between them. The string you call it on goes between the pieces:

```python
print("-".join(parts))
```

You see `Harsha-Anantapur-15`.

Two more:

```python
print("Hello Harsha".replace("Harsha", "Ravi"))
print("data: hello".startswith("data: "))
```

You see `Hello Ravi` and `True`. `.replace(old, new)` swaps every `old` for `new`. `.startswith()` answers `True` or `False`, the kind of value an `if` uses (Lesson 5).

`.split()` can also stop after a number of cuts. `"a:b:c".split(":", 1)` cuts only at the first colon and gives `['a', 'b:c']`.

None of these change the string they are called on. Each gives back a new string, so keep the result in a variable if you need it.

## Build it

In a new cell:

```python
name = input("What is your name? ")
town = input("Which town are you from? ")
print(f"Hello, {name.upper()}!")
print(f"{name} has {len(name)} letters and lives in {town}.")
```

Answer `Harsha` and `Anantapur`. You see:

```
Hello, HARSHA!
Harsha has 6 letters and lives in Anantapur.
```

Now take apart a line of data. In a new cell:

```python
line = input("Name,town,age: ")
parts = line.strip().split(",")
name = parts[0]
town = parts[1]
age = parts[2]
print(f"{name} ({age}) lives in {town}.")
```

Answer `Harsha,Anantapur,15`. You see:

```
Harsha (15) lives in Anantapur.
```

## Exercise

1. Ask for a first name and a last name, and print the full name in capital letters using an f-string.
2. Ask for a word and print how many characters it has.
3. Run `print(len(5))` and read the error.
4. Ask for a word and print its first and last letters.
5. Take the line `"10,20,30"`, split it on commas, and print the total of the three numbers. You will need `int()` from Lesson 3.
6. Use `.replace()` to change every `a` in `"banana"` to `o`.

## Left out on purpose

We didn't cover the other string functions, or text that spans several lines. Those come when a project needs them.

## Stuck?

**The output shows `{name}` instead of the name.**
You forgot the `f` before the opening quote.

**`NameError: name 'town' is not defined`**
A name inside the curly brackets doesn't match a variable you created. Check the spelling, and run the cell that creates it.

**`TypeError: can only concatenate str (not "int") to str`**
You used `+` between text and a number. Use an f-string instead.

**`IndexError: string index out of range`**
The position is past the end of the string. A string of 6 characters has positions 0 to 5, and `-1` to `-6`.

**My slice is one character short.**
A slice stops before its second number. To take positions 0, 1 and 2, write `[0:3]`.

**`SyntaxError`**
Check that every opening quote has a matching closing quote.

---

Next: [Lesson 5: Branching](05-branching.md)
