# Pure Functions in Python

A **pure function**:

1. returns the same output for the same input
2. does not read or change hidden state
3. does not perform observable side effects

Observable side effects include printing to the screen, writing files, changing a global variable, modifying a list received as an argument, sending network requests, and changing database data.

Pure functions make code:

- easier to test
- easier to understand
- easier to reuse
- safer to cache
- easier to run again without changing unrelated state

## Example from `pure.py`

```python
def add(a, b):
    return a + b
```

`add(2, 3)` always returns `5`:

```python
print(add(2, 3))  # 5
print(add(2, 3))  # 5
```

The function does not modify `a`, `b`, or any outside state.

## Pure Function That Processes a List

The example also shows a pure transformation:

```python
def multiply_by2(li):
    new_list = []

    for item in li:
        new_list.append(item * 2)

    return new_list
```

Usage:

```python
numbers = [1, 2, 3]
result = multiply_by2(numbers)

print(result)   # [2, 4, 6]
print(numbers)  # [1, 2, 3]
```

The input list is not changed. Instead, the function creates and returns a new list.

This is important because a function that modifies `li` directly would be impure:

```python
def multiply_by2_impure(li):
    for i in range(len(li)):
        li[i] *= 2
    return li
```

Usage:

```python
numbers = [1, 2, 3]
result = multiply_by2_impure(numbers)

print(result)   # [2, 4, 6]
print(numbers)  # [2, 4, 6]
```

The original `numbers` list is changed unexpectedly. This is a side effect.

## Why `print()` Inside a Function Can Be a Side Effect

The source comments mention this implementation:

```python
return print(new_list)
```

It is not a side-effect-free implementation because `print()` writes output to the console.

The correct form in `pure.py` is:

```python
def multiply_by2(li):
    new_list = []

    for item in li:
        new_list.append(item * 2)

    return new_list
```

Printing can happen outside the function:

```python
result = multiply_by2([1, 2, 3])
print(result)
```

This keeps the transformation pure and gives the caller control over output.

## Modifying a Pure Function

A function can be made more convenient while preserving purity.

For example, `multiply_by2()` can be rewritten using a list comprehension:

```python
def multiply_by2(li):
    return [item * 2 for item in li]
```

This is still pure because:

- it creates a new list
- it does not modify `li`
- it does not print or write anything
- its result depends only on `li`

It can also accept tuple input:

```python
def multiply_by2(values):
    return [value * 2 for value in values]


print(multiply_by2((1, 2, 3)))  # [2, 4, 6]
```

The input type may be a list or tuple because iteration is supported.

## Identifying an Impure Function

This function is impure:

```python
count = 0


def add_to_count(value):
    global count
    count += value
    return count
```

Reasons:

- it reads `count`
- it modifies `count`
- its output depends on hidden state
- repeated calls with `1` produce different results:

```python
print(add_to_count(1))  # 1
print(add_to_count(1))  # 2
print(add_to_count(1))  # 3
```

A pure version receives the current value as an argument:

```python
def add_to_count(count, value):
    return count + value


print(add_to_count(0, 1))  # 1
print(add_to_count(1, 1))  # 2
print(add_to_count(2, 1))  # 3
```

The pure function returns a new value instead of storing or changing shared state.

## Real Use Case: Calculating an Invoice

A function that calculates totals without changing input data can be pure:

```python
def calculate_total(prices, tax_rate):
    subtotal = sum(prices)
    tax = subtotal * tax_rate
    return subtotal + tax


prices = [100, 50]

print(calculate_total(prices, 0.10))  # 165.0
print(prices)                          # [100, 50]
```

The same prices and tax rate always return `165.0`. The original price list is not modified.

An impure version might write to a database or update an invoice object while calculating. The calculation can remain pure while saving is handled separately.

## Real Use Case: Filtering Users

```python
def active_users(users):
    return [user for user in users if user["active"]]


users = [
    {"name": "Alice", "active": True},
    {"name": "Bob", "active": False}
]

result = active_users(users)

print(result)
print(users)
```

`active_users()`:

- reads the input list
- creates a new output list
- does not modify the original objects or list

## Real Use Case: Text Formatting

```python
def format_price(amount):
    return f"${amount:.2f}"


print(format_price(125))      # $125.00
print(format_price(125))      # $125.00
```

This function is useful in templates, reports, invoices, and APIs because it always produces the same text for the same amount.

## Real Use Case: Shopping Cart

```python
def add_item(items, item):
    return items + [item]


old_items = ["Laptop"]
new_items = add_item(old_items, "Mouse")

print(old_items)  # ["Laptop"]
print(new_items)  # ["Laptop", "Mouse"]
```

The `add_item()` function returns a new list instead of appending to `items`.

## Pure vs Impure Functions

| Feature | Pure function | Impure function |
|---|---|---|
| Output | Depends only on input | May depend on hidden state |
| Input mutation | Does not mutate input | May mutate input |
| Side effects | No | May print, write, or change state |
| Same input | Same output | Output may differ |
| Testing | Easy and isolated | May require setup or cleanup |

## When Is Impurity Necessary?

Not every function can or should be pure. Applications must perform necessary actions such as:

- reading user input
- printing output
- saving files
- updating databases
- sending notifications
- making network requests

The practical approach is to keep calculations pure and place side effects at the boundaries of the application.

## Correct Modification Pattern

To modify an impure function:

1. identify external state or mutations
2. pass required values as arguments
3. create and modify new values instead of input values
4. return the result
5. move printing or writing outside the function

For `multiply_by2()`:

```python
# Correct modification
def multiply_by2(li):
    new_list = []

    for item in li:
        new_list.append(item * 2)

    return new_list
```

This function may receive a list, but it creates a separate list and does not change the original data.

## Summary

- Pure functions return results using inputs only.
- Pure functions do not modify input data or hidden state.
- Pure functions do not create printing or storage side effects.
- `add(a, b)` is a pure function.
- `multiply_by2(li)` is pure because it returns a new list.
- Use `print()` outside the function when output is needed.
- Pure functions are useful for calculations, filtering, formatting, and data transformation.