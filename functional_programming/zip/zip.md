# `zip()` in Python

`zip()` combines items from iterables by position. Each result is a tuple
containing one item from each iterable.

## Syntax

```python
zip(iterable1, iterable2, ...)
```

`zip()` returns a lazy iterator: tuples are produced as the iterator is
consumed. Use `list()`, a loop, or another consumer to see the results.

## Example from `zip.py`

```python
my_list1 = [1, 2, 3]
my_list2 = ["a", "b", "c"]


def combine_lists(list1, list2):
    return list(zip(list1, list2))


print(combine_lists(my_list1, my_list2))
# [(1, 'a'), (2, 'b'), (3, 'c')]
```

The first items form `(1, 'a')`, the second form `(2, 'b')`, and the third
form `(3, 'c')`. The input lists are not changed.

## Real use case: order totals

Pair product names, unit prices, and quantities from an order:

```python
products = ["Notebook", "Pen"]
prices = [5, 2]
quantities = [2, 3]

for product, price, quantity in zip(products, prices, quantities):
    print(f"{product}: ${price * quantity}")
```

Output:

```text
Notebook: $10
Pen: $6
```

Each iteration unpacks a tuple into three variables. In an application, check
that these related inputs have matching lengths before calculating totals.

## Different-length inputs

By default, `zip()` stops when the shortest iterable is exhausted:

```python
names = ["Alice", "Bob", "Charlie"]
scores = [90, 85]

print(list(zip(names, scores)))  # [('Alice', 90), ('Bob', 85)]
```

`Charlie` has no matching score and is omitted. This may be unexpected when
all values are required.

### Require matching lengths

On Python 3.10 and later, use `strict=True` to raise a `ValueError` if the
iterables have different lengths:

```python
names = ["Alice", "Bob"]
scores = [90, 85]
print(list(zip(names, scores, strict=True)))
# [('Alice', 90), ('Bob', 85)]
```

The error is raised during iteration, so a loop can have already processed
earlier pairs before it detects a mismatch.

### Keep unmatched items

Use `itertools.zip_longest()` when missing values should be filled instead:

```python
from itertools import zip_longest

names = ["Alice", "Bob", "Charlie"]
scores = [90, 85]
print(list(zip_longest(names, scores, fillvalue=None)))
# [('Alice', 90), ('Bob', 85), ('Charlie', None)]
```

## Real use case: create a lookup

Pair product codes and prices to create a dictionary:

```python
codes = ["P01", "P02", "P03"]
prices = [5, 2, 8]
price_by_code = dict(zip(codes, prices))
print(price_by_code)  # {'P01': 5, 'P02': 2, 'P03': 8}
```

Check lengths if every code needs a price. Dictionary keys must be hashable;
if a code appears more than once, the later price replaces the earlier one.

## Unzipping pairs

Use `*` to unpack a non-empty sequence of pairs into separate tuples:

```python
pairs = [("Alice", 90), ("Bob", 85)]
names, scores = zip(*pairs)
print(names)   # ('Alice', 'Bob')
print(scores)  # (90, 85)
```

Handle an empty `pairs` sequence separately if two outputs are expected:
`zip(*pairs)` produces no tuples, so the assignment would raise `ValueError`.

## Lazy, single-use iteration

```python
paired = zip([1, 2], ["a", "b"])
print(list(paired))  # [(1, 'a'), (2, 'b')]
print(list(paired))  # []
```

The second list is empty because the iterator has been consumed. Save the
first list or create a new `zip()` iterator to use the pairs again.

## When to use `zip()`

Use `zip()` when items at the same position belong together, such as product
codes and prices or names and scores. It avoids manually managing indexes.
Choose `strict=True` when unequal lengths should be an error, or
`zip_longest()` when unmatched values must be kept.