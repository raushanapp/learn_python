# Lambda expressions in Python

A **lambda expression** creates a small, anonymous function. It is useful
when a short function is needed temporarily, such as a sorting key or a
condition passed to another function.

## Syntax

```python
lambda arguments: expression
```

The expression's value is returned automatically. A lambda can accept
multiple arguments, including default arguments, but its body contains only
one expression. It cannot contain statements such as `return` or `for`.

## Examples from `lambda_expression.py`

### Arguments and return values

```python
add = lambda x, y: x + y
print(add(5, 3))  # 8

square = lambda x: x * x
print(square(4))  # 16

multiply = lambda x, y, z: x * y * z
print(multiply(2, 3, 4))  # 24
```

For comparison, a regular function can perform the same operation:

```python
def square(x):
    return x * x
```

For a function you want to name and reuse, prefer `def`: it gives the function
a descriptive name and allows a docstring and multiple statements.

### Conditional expression

```python
max_value = lambda x, y: x if x > y else y
print(max_value(10, 20))  # 20
```

`x if condition else y` is a single expression. For this particular task,
the built-in `max(10, 20)` is clearer.

### Default arguments

```python
increment = lambda x, inc=1: x + inc
print(increment(5))     # 6
print(increment(5, 3))  # 8
```

When `inc` is omitted, its default value is used.

## Lambdas with `map()`, `filter()`, and `reduce()`

These examples use the same numbers as the Python file:

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

squared = list(map(lambda x: x * x, numbers))
print(squared)  # [1, 4, 9, 16, 25]

even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)  # [2, 4]

total = reduce(lambda acc, item: acc + item, numbers, 0)
print(total)  # 15
```

- `map()` transforms each item.
- `filter()` keeps items whose condition is truthy.
- `reduce()` combines items into one accumulated result.

For addition, `sum(numbers)` is simpler than the `reduce()` example. A list
comprehension can also be clearer than `map()` or `filter()` with a lambda.

## Real use case: sort products by price

Use a lambda as a `sorted()` key to display cheaper products first:

```python
products = [
    {"name": "Notebook", "price": 5},
    {"name": "Pen", "price": 2},
    {"name": "Pencil", "price": 3},
]

by_price = sorted(products, key=lambda product: product["price"])
print([product["name"] for product in by_price])
# ['Pen', 'Pencil', 'Notebook']
```

The lambda returns each product's price for comparison. `sorted()` returns a
new list; it does not reorder the original list.

## Real use case: select outstanding invoices

```python
invoices = [
    {"id": "INV-1", "paid": True},
    {"id": "INV-2", "paid": False},
    {"id": "INV-3", "paid": False},
]

outstanding = list(filter(lambda invoice: not invoice["paid"], invoices))
print([invoice["id"] for invoice in outstanding])  # ['INV-2', 'INV-3']
```

The lambda expresses the selection condition; it does not send reminders or
modify the invoices.

## When to use a lambda

Use a lambda for a short, readable expression passed to a function such as
`sorted()`, `map()`, or `filter()`. Prefer `def` when logic is complex, needs
multiple statements, deserves a name or docstring, or will be reused.

A lambda is not automatically pure: like any function, it can read or change
external state or call functions with side effects.