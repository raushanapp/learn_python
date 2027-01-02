# Reduce in Python
# The reduce() function applies a binary function cumulatively to the items of an iterable, reducing it to a single value.
from functools import reduce

def multiply(x, y):
    return x * y

def accumulator(acc,item):
    print(f"Accumulator: {acc}, Item: {item}")
    return acc + item

# Example usage:
numbers = [1, 2, 3, 4, 5]
print(reduce(multiply, numbers))
print(reduce(accumulator, numbers,0))