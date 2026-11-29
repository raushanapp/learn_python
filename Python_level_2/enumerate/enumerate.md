# `enumerate()` in Python

`enumerate()` loops over an iterable and gives you the **index and the value together**, so you don't need to manage a counter yourself.

## Syntax

```
enumerate(iterable, start=0)
```

- `iterable` – a list, tuple, string, set, dict, file, etc.
- `start` – the number the counter begins at (default `0`).
- Returns a lazy `enumerate` object that yields `(index, value)` tuples.

```python
fruits = ["apple", "banana", "cherry"]

print(enumerate(fruits))        # <enumerate object at 0x...>
print(list(enumerate(fruits)))  # [(0, 'apple'), (1, 'banana'), (2, 'cherry')]
```

## Basic usage

```python
for index, fruit in enumerate(fruits):
    print(index, fruit)
# 0 apple
# 1 banana
# 2 cherry
```

## Custom start

`start` only changes the counter; it does **not** skip items.

```python
for number, fruit in enumerate(fruits, start=1):
    print(f"{number}. {fruit}")
# 1. apple
# 2. banana
# 3. cherry
```

## Why not `range(len())`?

```python
# Clumsy
for i in range(len(fruits)):
    print(i, fruits[i])

# Pythonic
for i, fruit in enumerate(fruits):
    print(i, fruit)
```

`enumerate` is shorter, more readable, and works on any iterable (even ones without `len()` or indexing, like generators).

## Real-life examples

### 1. Numbered menu / to-do list

```python
tasks = ["Buy milk", "Pay bills", "Call mom"]

print("Your tasks:")
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")

choice = int(input("Mark which task done? "))
print(f"Done: {tasks[choice - 1]}")
```

### 2. Reporting the line number of an issue in a file

```python
with open("data.csv") as file:
    for line_no, line in enumerate(file, start=1):
        if not line.strip():
            print(f"Warning: empty line at line {line_no}")
```

### 3. Leaderboard / ranking

```python
scores = {"Asha": 95, "Ravi": 88, "Meera": 76}

for rank, (name, score) in enumerate(scores.items(), start=1):
    print(f"#{rank} {name} - {score}")
# #1 Asha - 95
# #2 Ravi - 88
# #3 Meera - 76
```

Note the parentheses: `(name, score)` unpacks the inner tuple.

### 4. Finding positions of matching items

```python
prices = [120, 450, 80, 999, 450]

positions = [i for i, p in enumerate(prices) if p == 450]
print(positions)  # [1, 4]
```

### 5. Modifying a list by index while looping

```python
names = ["  alice ", "BOB", " carol"]

for i, name in enumerate(names):
    names[i] = name.strip().title()

print(names)  # ['Alice', 'Bob', 'Carol']
```

Reassigning the loop variable (`name = ...`) would not change the list; assigning via `names[i]` does.

### 6. Comparing two lists with `zip`

```python
expected = [1, 2, 3]
actual   = [1, 5, 3]

for i, (e, a) in enumerate(zip(expected, actual)):
    if e != a:
        print(f"Mismatch at index {i}: expected {e}, got {a}")
# Mismatch at index 1: expected 2, got 5
```

## Key points

- Yields `(index, value)` tuples; unpack them in the `for` line.
- Default start is `0`; use `start=1` for human-friendly numbering.
- Lazy: it doesn't copy the data, so it is memory efficient.
- An enumerate object is exhausted after one pass; wrap in `list()` to reuse it.
- Prefer it over `range(len(x))` and manual `i += 1` counters.
