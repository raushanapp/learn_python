# Map in Python
# The map() function applies a given function to all items in an input list (or any iterable) and returns a map object (which can be converted to a list).



def multiply_by2(item):
    return item * 2

list(map(multiply_by2, [1, 2, 3, 4]))