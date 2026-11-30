# `while` loop in Python

A `while` loop repeats a block of code **as long as a condition is `True`**. Use it when you don't know in advance how many times you need to loop.

## Syntax

```
while condition:
    # body
```

```python
i = 0
while i < 5:
    print(i)
    i += 1
# 0 1 2 3 4
```

Three things are needed:
1. A starting value (`i = 0`).
2. A condition (`i < 5`).
3. An update inside the loop (`i += 1`). If you forget it, the loop is **infinite**.

## `while ... else`

The `else` block runs when the condition becomes `False`. It is **skipped if the loop ends with `break`**.

```python
i = 0
while i < 3:
    print(i)
    i += 1
else:
    print("End of loop")   # runs

i = 0
while i < 3:
    print(i)
    i += 1
    break
else:
    print("End of loop")   # does NOT run, break was used
```

A loop ends in one of two ways: the condition turns `False`, or `break` is executed.

## `while` vs `for`

| Use `for` when... | Use `while` when... |
|---|---|
| You loop over a known sequence (list, string, range) | The number of repetitions is unknown |
| You need each item | You wait for a condition/event (user input, retry, etc.) |

```python
my_list = [1, 2, 3, 4]

for item in my_list:            # simpler
    print(item)

i = 0
while i < len(my_list):         # same result, more code
    print(my_list[i])
    i += 1
```

## Infinite loop with `while True`

Used with `break` to stop at the right moment.

```python
while True:
    response = input("say something: ")
    if response == "bye":
        break
```

## `break`, `continue`, `pass`

All three also work in `for` loops.

### `break` – exit the loop immediately

```python
n = 0
while n < 10:
    if n == 4:
        break
    print(n)
    n += 1
# 0 1 2 3
```

### `continue` – skip the rest of this iteration, go to the next check

```python
n = 0
while n < 6:
    n += 1              # update BEFORE continue, or you get an infinite loop
    if n % 2 == 0:
        continue
    print(n)
# 1 3 5
```

### `pass` – do nothing (a placeholder)

Python needs at least one statement in a block. `pass` fills the gap, e.g. for code you'll write later.

```python
n = 0
while n < 3:
    n += 1
    pass                # TODO: add logic later
```

Unlike `break`/`continue`, `pass` does not change the flow of the loop.

| Keyword | Effect |
|---|---|
| `break` | Stops the loop completely (skips `else`) |
| `continue` | Jumps to the next iteration |
| `pass` | Does nothing; placeholder |

> Note: if a counter such as `j` already reached `len(list)` in an earlier loop, a second `while j < len(list)` will not run at all. Reset it (`j = 0`) first.

## Real-life use cases

### 1. Input validation (keep asking until valid)

```python
while True:
    age = input("Enter your age: ")
    if not age.isdigit():
        print("Please enter a number.")
        continue
    age = int(age)
    if age < 18:
        print("Must be 18 or older.")
        continue
    break
print(f"Welcome, you are {age}.")
```

### 2. Login with limited attempts

```python
PASSWORD = "secret123"
attempts = 0

while attempts < 3:
    if input("Password: ") == PASSWORD:
        print("Access granted")
        break
    attempts += 1
    print(f"Wrong password. {3 - attempts} attempts left.")
else:
    print("Account locked")   # only if the user never got it right
```

### 3. Menu-driven program

```python
while True:
    print("\n1. Add  2. View  3. Quit")
    choice = input("Choose: ")
    if choice == "1":
        print("Adding item...")
    elif choice == "2":
        print("Viewing items...")
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Invalid choice")
```

### 4. Retry on failure (e.g. network call)

```python
import random

attempt = 0
while attempt < 5:
    attempt += 1
    success = random.random() > 0.6      # simulate a request
    if success:
        print(f"Connected on attempt {attempt}")
        break
    print(f"Attempt {attempt} failed, retrying...")
else:
    print("Could not connect")
```

### 5. Processing a queue until it is empty

```python
tasks = ["email", "backup", "report"]

while tasks:                 # empty list is falsy, so loop stops
    task = tasks.pop(0)
    print(f"Processing {task}")
```

### 6. Guessing game

```python
import random

secret = random.randint(1, 10)
while True:
    guess = int(input("Guess (1-10): "))
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print("Correct!")
        break
```

## Key points

- Always make sure the condition can become `False` (or that a `break` is reachable).
- `else` on a loop runs only when the loop was **not** ended by `break`.
- Use `while True` + `break` when the exit check is in the middle of the loop.
- Use `continue` to skip invalid cases; update counters before it.
- Prefer `for` when iterating over a known sequence.
