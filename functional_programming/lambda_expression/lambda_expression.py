# Lambda Expressions in Python
# Lambda expressions are anonymous functions defined using the lambda keyword. They can have any number of arguments but only one expression.

# Example usage:
add = lambda x, y: x + y
print(add(5, 3))

# Another example with a single argument
square = lambda x: x * x
print(square(4))

# Example with multiple arguments
multiply = lambda x, y, z: x * y * z
print(multiply(2, 3, 4))

# Example with a conditional expression
max_value = lambda x, y: x if x > y else y
print(max_value(10, 20))

# Example with a default argument
increment = lambda x, inc=1: x + inc
print(increment(5))
print(increment(5, 3))

# Example with lambda used in a higher-order function
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x * x, numbers))
print(squared_numbers)

# Example with lambda used in the filter function
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# Example with lambda used in the reduce function
from functools import reduce
sum_numbers = reduce(lambda acc, item: acc + item, numbers, 0)
print(sum_numbers)