# `map()` in Python

`map()` applies a function to items from one or more iterables. It returns a
lazy iterator: results are produced as they are requested, rather than all at
once.

## Syntax

```python
map(function, iterable, ...)
```

Pass the function itself, without calling it. Use `list()`, a loop, or another
consumer to obtain the results.

## Example from `map.py`

```python
def multiply_by2(item):
    return item * 2


numbers = [1, 2, 3, 4]
doubled = list(map(multiply_by2, numbers))
print(doubled)  # [2, 4, 6, 8]
print(numbers)  # [1, 2, 3, 4]
```

`map()` passes each number to `multiply_by2`, and `list()` collects the
results. The original source evaluates the list but does not print it.

## Lazy, single-use iteration

```python
values = map(multiply_by2, [1, 2])
print(list(values))  # [2, 4]
print(list(values))  # []
```

The second list is empty because the iterator has already been consumed. Create
a new `map` object or save the first list if you need to use the results again.

`map()` does not itself change its input, but the function passed to it can
modify mutable objects or cause other side effects.

## Real use case: convert quantities

Values read as text can be converted before calculating an order:

```python
quantities = ["12", "3", "7"]
counts = list(map(int, quantities))
print(counts)  # [12, 3, 7]
```

An invalid integer string raises `ValueError` when the iterator is consumed.
Handle invalid input where it enters the application if needed.

## Real use case: clean names

Remove leading and trailing whitespace from names before displaying them:

```python
names = [" Alice ", "Bob  ", "  Charlie"]
clean_names = list(map(str.strip, names))
print(clean_names)  # ['Alice', 'Bob', 'Charlie']
```

## Multiple iterables

The function receives one item from each iterable. Processing stops when the
shortest iterable is exhausted:

```python
prices = [10, 20, 30]
quantities = [2, 3]
totals = list(map(lambda price, quantity: price * quantity, prices, quantities))
print(totals)  # [20, 60]
```

Here, the last price is not used because there is no corresponding quantity.
If every price must have a quantity, validate the inputs before mapping.

## When to use `map()`

Use `map()` to apply the same function to every item, especially when an
existing function such as `int` or `str.strip` already does the work, or when
you want to process results one at a time.

A list comprehension can be clearer for a simple expression:

```python
doubled = [item * 2 for item in numbers]  # [2, 4, 6, 8]
```

Unlike `map()`, a list comprehension creates the whole list immediately.