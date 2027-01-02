# `reduce()` in Python

`reduce()` combines the items of an iterable into one result by repeatedly
applying a function. Import it from `functools`:

```python
from functools import reduce
```

## Syntax

```python
reduce(function, iterable, initializer)
```

- `function` accepts two arguments: the current **accumulator** and the next
  item. Its return value becomes the new accumulator.
- `iterable` supplies the items, such as a list or generator.
- `initializer` is optional. When provided, it is the starting accumulator.

`reduce()` processes the iterable from left to right and returns the final
accumulator, which can be a number, string, or another type of value.

## Example from `reduce.py`

```python
from functools import reduce


def multiply(x, y):
    return x * y


numbers = [1, 2, 3, 4, 5]
print(reduce(multiply, numbers))  # 120
```

Without an initializer, the first item starts the accumulator:

| Accumulator | Next item | Result |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 3 | 6 |
| 6 | 4 | 24 |
| 24 | 5 | 120 |

The final result is `120`. The original list is not modified by this
`multiply` function.

## Starting value and empty inputs

An initializer is applied before the first item:

```python
print(reduce(multiply, [2, 3, 4], 1))  # 24
```

With an empty iterable, `reduce()` returns the initializer. Without one, it
raises `TypeError`:

```python
print(reduce(multiply, [], 1))  # 1
# reduce(multiply, [])          # TypeError
```

Choose a meaningful initializer: `1` is the identity for multiplication, while
`0` is the identity for addition. Without an initializer, a one-item iterable
returns its only item without calling the function.

## Real use case: inventory changes

Calculate current stock from an opening balance and a sequence of stock
movements. Positive changes represent deliveries and negative changes
represent sales:

```python
from functools import reduce

opening_stock = 20
movements = [10, -4, -3]


def apply_movement(stock, change):
    return stock + change


current_stock = reduce(apply_movement, movements, opening_stock)
print(current_stock)  # 23
```

The accumulator starts at `20`, then becomes `30`, `26`, and `23`. If there
are no movements, the result is still the opening stock. This example only
calculates the balance; an application may also need to validate movements.

For this simple addition, `opening_stock + sum(movements)` is clearer.

## When to use `reduce()`

Use `reduce()` when each step needs the previous result and the operation is
clearer as a reusable two-argument function. Prefer a simple loop when it makes
the steps or error handling easier to understand.

For common operations, built-ins often express the intent better:

```python
print(sum([1, 2, 3]))  # 6
print(max([1, 2, 3]))  # 3
```

Unlike `map()`, which transforms each item, or `filter()`, which selects items,
`reduce()` consumes the iterable to produce one accumulated result.