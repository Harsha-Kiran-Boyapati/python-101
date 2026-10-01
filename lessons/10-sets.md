# Lesson 10: Sets

## The idea

A **set** holds values with no duplicates and no order. You write it in curly brackets:

```python
nums = {1, 2, 2, 3}
```

A set keeps only one of each value, so `nums` is `{1, 2, 3}`. Because a set has no order, it has no index: you can't ask for "the first value". Its type is `set`.

Sets are good for three jobs:

- Removing duplicates.
- Asking whether a value is in the group.
- Combining groups, with the operators of set maths:
  - `a | b` is everything in either set (union).
  - `a & b` is only what is in both (intersection).
  - `a - b` is what is in `a` but not in `b` (difference).

## Try it

Start a notebook called `sets`.

In the first cell, type:

```python
nums = {1, 2, 2, 3, 3, 3}
print(nums)
print(type(nums))
print(len(nums))
```

Run the cell with **Ctrl + Enter** (**Cmd + Enter** on a Mac). You see `{1, 2, 3}`, `<class 'set'>` and `3`.

Turn a list into a set to remove its duplicates:

```python
rolls = [3, 5, 3, 1, 5, 5]
print(set(rolls))
print(len(set(rolls)))
```

You see `{1, 3, 5}` and `3`: three different values.

Check whether a value is in a set, and add a value:

```python
print(3 in nums)
print(7 in nums)
nums.add(7)
nums.add(2)
print(nums)
```

You see `True`, `False`, then `{1, 2, 3, 7}`. Adding `2` changed nothing, because it was already there.

Combine two sets:

```python
cricket = {"Asha", "Ravi", "Kiran"}
chess = {"Ravi", "Meena"}
print(cricket | chess)
print(cricket & chess)
print(cricket - chess)
```

You see everyone, then `Ravi` alone, then `Asha` and `Kiran`. A set has no order, so you may see the names in a different order from this.

## Exercise

1. A list holds `[4, 8, 4, 15, 16, 8, 23, 42]`. How many different values does it have?
2. Make two sets of numbers. Print the numbers in both, and the numbers only in the first.
3. Run `print(nums[0])` and read the error.

## Left out on purpose

We didn't cover removing values, checking whether one set sits inside another, or sets that can't change. Those come when a project needs them.

## Stuck?

**`TypeError: 'set' object is not subscriptable`**
You used an index on a set. Sets have no order, so they have no positions.

**My set shows its values in a different order.**
A set does not keep order. That is expected.

**`{}` is not an empty set.**
`{}` makes an empty dictionary, which comes in the next lesson. Use `set()` for an empty set.

**A value I added twice only appears once.**
That is what a set does.

---

Next: [Lesson 11: Dictionaries](11-dictionaries.md)
