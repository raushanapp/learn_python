# `filter()` in Python

`filter()` selects items from an iterable using a condition. It returns an
iterator containing the original items for which the condition is truthy.

## Syntax

```python
filter(function, iterable)
```

- `function` receives one item and returns a truthy or falsy value.
- `iterable` supplies the items, such as a list, tuple, or generator.

Pass the function without calling it. Use `list()`, a loop, or another consumer
to get the results.

## Example from `filter.py`

```python
def is_odd(item):
    return item % 2 != 0


numbers = [1, 2, 3, 4, 5]
odd_numbers = list(filter(is_odd, numbers))
print(odd_numbers)  # [1, 3, 5]
```

`is_odd()` returns `True` for odd numbers, so those numbers are kept. Even
numbers are excluded. The original list remains unchanged.

## Lazy, single-use iteration

`filter()` does not evaluate every item when it is created. It checks items as
the iterator is consumed:

```python
odds = filter(is_odd, [1, 2, 3, 4, 5])
print(list(odds))  # [1, 3, 5]
print(list(odds))  # []
```

The second list is empty because the iterator has been exhausted. Save the
first list or create a new filter if the results are needed again.

`filter()` does not itself modify its input, but the condition function can
modify mutable items or produce side effects.

## Real use case: active users

Select active users before sending them an account update:

```python
users = [
    {"name": "Alice", "active": True},
    {"name": "Bob", "active": False},
    {"name": "Charlie", "active": True},
]


def is_active(user):
    return user["active"]


active_users = list(filter(is_active, users))
print([user["name"] for user in active_users])  # ['Alice', 'Charlie']
```

The filtered list contains references to the original user dictionaries; it
does not copy them. Sending the update is a separate operation.

## Real use case: products in stock

Show only products that are available to order:

```python
products = [
    {"name": "Notebook", "stock": 5},
    {"name": "Pen", "stock": 0},
    {"name": "Pencil", "stock": 12},
]


def in_stock(product):
    return product["stock"] > 0


available = list(filter(in_stock, products))
print([product["name"] for product in available])  # ['Notebook', 'Pencil']
```

## Using `lambda`

For a short condition, a `lambda` can be used instead of a named function:

```python
scores = [42, 75, 88, 59]
passing = list(filter(lambda score: score >= 60, scores))
print(passing)  # [75, 88]
```

A named function is often clearer when the condition is complex or reused.

## Filtering truthy values with `None`

Passing `None` instead of a function keeps truthy items:

```python
values = ["Alice", "", None, 0, "Bob"]
print(list(filter(None, values)))  # ['Alice', 'Bob']
```

Be careful: this also removes `0` and `False`, which may be valid data. To
remove only `None`, use an explicit condition:

```python
values = [0, None, False, 5]
print(list(filter(lambda value: value is not None, values)))  # [0, False, 5]
```

## When to use `filter()`

Use `filter()` when you need to select items based on a condition, particularly
when you already have a named condition function or want to process results
one at a time.

A list comprehension can be clearer for a simple condition:

```python
odd_numbers = [number for number in numbers if number % 2 != 0]
```

The comprehension creates a list immediately; `filter()` produces an iterator.
Unlike `filter()`, `map()` transforms items by returning the function's results
instead of selecting the original items.