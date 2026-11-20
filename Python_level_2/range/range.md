# `range()` in Python

`range()` produces a sequence of **integers**. It is mostly used to repeat code a set number of times in a `for` loop.

```python
print(range(100))      # range(0, 100)
print(range(0, 100))   # range(0, 100)
```

Printing a range shows the range object, not the numbers. It is **lazy**: numbers are created only when needed, so `range(1_000_000)` uses almost no memory. Use `list()` to see the values.

```python
print(list(range(5)))   # [0, 1, 2, 3, 4]
```

## Syntax

```
range(stop)
range(start, stop)
range(start, stop, step)
```

| Argument | Meaning | Default |
|----------|---------|---------|
| `start` | first number (included) | `0` |
| `stop` | where to stop (**excluded**) | required |
| `step` | amount to add each time | `1` |

`range(0, 10)` gives `0` to `9`, never `10`.

```python
print(list(range(5)))          # [0, 1, 2, 3, 4]
print(list(range(2, 6)))       # [2, 3, 4, 5]
print(list(range(0, 10, 2)))   # [0, 2, 4, 6, 8]
```

## Looping with `range()`

```python
for number in range(0, 10):
    print(number, "email email list")   # prints 0 to 9
```

`range(10)` is the same as `range(0, 10)`.

### Using `_` when the number isn't needed

If you only need to repeat something, name the variable `_` by convention. It tells readers "this value is unused".

```python
for _ in range(10):
    print("email email list")   # repeats 10 times
```

In your file the counter is printed, so it is a real variable there. Use a name like `i` or `number` when you use the value.

```python
for _ in range(2):
    print(list(range(10)))      # [0, 1, ..., 9] printed twice
```

### Step: skip numbers

```python
for _ in range(0, 10, 2):
    print(_, "email email list")   # 0 2 4 6 8
```

## Counting backwards

Use a **negative step**, and make `start` bigger than `stop`.

```python
print(list(range(10, 0, -1)))   # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(list(range(10, 0, -3)))   # [10, 7, 4, 1]
```

`stop` is still excluded, so `0` is not included above. To include `0`, use `range(10, -1, -1)`.

The note in your file says `range(0, 10, -1)` also works, but it does not: with a negative step and `start < stop`, the result is **empty**.

```python
print(list(range(0, 10, -1)))   # []   (wrong direction)
```

Another way to go backwards is `reversed()`:

```python
print(list(reversed(range(5))))   # [4, 3, 2, 1, 0]
```

## Useful operations

```python
r = range(10)

print(len(r))       # 10
print(r[0])         # 0
print(r[-1])        # 9
print(r[2:5])       # range(2, 5)  slicing gives another range
print(5 in r)       # True
print(sum(range(1, 101)))   # 5050   sum of 1 to 100
```

## Making a list from a range

```python
print(list(range(1, 101)))   # [1, 2, 3, ..., 100]
```

Remember: `stop` is excluded, so use `101` to include `100`.

## Limitations and errors

```python
range(1.5)          # TypeError: only integers allowed (no floats)
range(0, 10, 0)     # ValueError: step must not be zero
```

For decimal steps, use a list comprehension: `[i * 0.5 for i in range(5)]`.

## Use cases

### 1. Repeat an action N times

```python
for _ in range(3):
    print("Sending email...")
```

### 2. Looping through list indexes

```python
fruits = ["apple", "banana", "cherry"]

for i in range(len(fruits)):
    print(i, fruits[i])
```

Often `enumerate()` is cleaner:

```python
for i, fruit in enumerate(fruits):
    print(i, fruit)
```

### 3. Every nth item (pagination, sampling)

```python
for page in range(0, 100, 10):   # 0, 10, 20 ... 90
    print("load items from", page)
```

### 4. Countdown timer

```python
for second in range(5, 0, -1):
    print(second)
print("Go!")
```

### 5. Generating numbers or tables

```python
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

squares = [i * i for i in range(5)]   # [0, 1, 4, 9, 16]
evens = list(range(0, 21, 2))
```

### 6. Building rows (matrix)

```python
matrix = [[row * col for col in range(1, 4)] for row in range(1, 4)]
print(matrix)   # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

## Summary

- `range(start, stop, step)` creates integers; `start` defaults to `0`, `step` to `1`.
- `stop` is **excluded**.
- It's lazy and memory efficient; wrap in `list()` to see values.
- Use `_` for a loop counter you don't use.
- Counting down needs a negative step and `start > stop`: `range(10, 0, -1)`.
- Only integers are allowed; the step can't be `0`.
- Common uses: repeat N times, loop over indexes, skip steps, countdowns, generate numbers.
