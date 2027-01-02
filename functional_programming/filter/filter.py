# Filter in Python
# The filter() function constructs an iterator from elements of an iterable for which a function returns true.

def is_odd(item):
    return item % 2 != 0

# Example usage:
# list(filter(is_odd, [1, 2, 3, 4, 5]))
print(list(filter(is_odd, [1, 2, 3, 4, 5])))