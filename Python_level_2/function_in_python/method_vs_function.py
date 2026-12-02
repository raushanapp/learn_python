# Method vs Function
# Examples of built-in functions in Python
list()
print()
max()
min()
input()

#  custom function in Python
def greet(name):
    return f"Hello, {name}!"

# Example usage of the custom function
print(greet("Alice"))

# Methods in Python are functions that are associated with objects.
#  Methods are use DOT NOTATION to be called on objects.
# Methods own something and who own whatever left to DOT NOTATION is the object they belong to.
#  there are many built-in methods for different types of objects in Python.
'hello'.capitalize()
[1, 2, 3].append(4)
[1, 2, 3].pop()

# Example of string method
'hello world'.upper()
'hello world'.lower()
'hello world'.title()
'hello world'.replace('world', 'Python')

# Example of list method
[1, 2, 3].append(4)
[1, 2, 3].pop()
[1, 2, 3].extend([4, 5])
[1, 2, 3].remove(2)
[1, 2, 3].insert(1, 10)  # Insert 10 at index 1
[1, 2, 3].index(2)  # Get the index of element 2
[1, 2, 3].count(2)  # Count occurrences of element 2
[1, 2, 3].sort()  # Sort the list in ascending order
[1, 2, 3].reverse()  # Reverse the list order   
# Example of dictionary method  
{'a': 1, 'b': 2}.keys()  # Get all keys in the dictionary   
{'a': 1, 'b': 2}.values()  # Get all values in the dictionary
{'a': 1, 'b': 2}.items()  # Get all key-value pairs in the dictionary
{'a': 1, 'b': 2}.get('a')  # Get the value for key 'a'
{'a': 1, 'b': 2}.pop('a')  # Remove the key 'a' and return its value
{'a': 1, 'b': 2}.update({'c': 3})  # Update the dictionary with new key-value pair
{'a': 1, 'b': 2}.clear()  # Remove all items from the dictionary
# Example of set method
{1, 2, 3}.add(4)  # Add an element to the set
{1, 2, 3}.remove(2)  # Remove an element from the set
{1, 2, 3}.discard(2)  # Remove an element if it exists
{1, 2, 3}.pop()  # Remove and return an arbitrary element
{1, 2, 3}.clear()  # Remove all elements from the set
# Example of tuple method
(1, 2, 3).count(2)  # Count occurrences of element 2
(1, 2, 3).index(2)  # Get the index of element 2
# Example of set method
{1, 2, 3}.add(4)  # Add an element to the set
{1, 2, 3}.remove(2)  # Remove an element from the set
{1, 2, 3}.discard(2)  # Remove an element if it exists
{1, 2, 3}.pop()  # Remove and return an arbitrary element
{1, 2, 3}.clear()  # Remove all elements from the set
# Example of boolean method
True.__and__(False)  # Logical AND operation
True.__or__(False)  # Logical OR operation
True.__xor__(False)  # Logical XOR operation
not True  # Logical NOT operation

# Example of numeric method
(10).__add__(5)  # Addition
(10).__sub__(5)  # Subtraction
(10).__mul__(5)  # Multiplication
(10).__truediv__(5)  # Division
(10).__floordiv__(3)  # Floor division
(10).__mod__(3)  # Modulus
(10).__pow__(2)  # Exponentiation
(10).__neg__()  # Negation
(10).__abs__()  # Absolute value
(10).__round__()  # Round the number to the nearest integer
(10).__floor__()  # Floor the number
(10).__ceil__()  # Ceil the number
(10).__trunc__()  # Truncate the number
(10).__float__()  # Convert the number to a float
(10).__int__()  # Convert the number to an integer
(10).__complex__()  # Convert the number to a complex number
(10).__round__(2)  # Round the number to 2 decimal places   
(10).__trunc__()  # Truncate the number to remove the decimal part
# Example of complex number method
(10+5j).__abs__()  # Absolute value of the complex number
(10+5j).__conjugate__()  # Conjugate of the complex number
(10+5j).__add__(5+2j)  # Addition with another complex number
(10+5j).__sub__(3+1j)  # Subtraction with another complex number
(10+5j).__mul__(2+3j)  # Multiplication with another complex number
(10+5j).__truediv__(1+1j)  # Division with another complex number
(10+5j).__neg__()  # Negation of the complex number
(10+5j).__abs__()  # Absolute value of the complex number after negation
(10+5j).__conjugate__()  # Conjugate of the complex number after negation
(10+5j).__add__(5+2j)  # Addition with another complex number after negation
(10+5j).__sub__(3+1j)  # Subtraction with another complex number after negation
(10+5j).__mul__(2+3j)  # Multiplication with another complex number after negation
(10+5j).__truediv__(1+1j)  # Division with another complex number after negation
# Example of string method
("hello").__len__()  # Get the length of the string
("hello").__getitem__(1)  # Get the character at index 1
("hello").__contains__("e")  # Check if the string contains a character
("hello").__add__(" world")  # Concatenate with another string
("hello").__mul__(3)  # Repeat the string 3 times
("hello").__eq__("hello")  # Check if the string is equal to another string
("hello").__ne__("world")  # Check if the string is not equal to another string
("hello").__lt__("world")  # Check if the string is less than another string
("hello").__le__("world")  # Check if the string is less than or equal to another string
("hello").__gt__("world")  # Check if the string is greater than another string
("hello").__ge__("world")  # Check if the string is greater than or equal to another string
("hello").__str__()  # Convert the string to a string (essentially returns itself)
("hello").__repr__()  # Get the official string representation of the string
("hello").__format__("")  # Format the string using the given format specifier
("hello").__hash__()  # Get the hash value of the string
("hello").__bool__()  # Get the boolean value of the string (True if non-empty, False if empty)
("hello").__iter__()  # Get an iterator for the string
("hello").__reversed__()  # Get a reversed iterator for the string  
("hello").__contains__("h")  # Check if the string contains a character
("hello").__delitem__(0)  # Delete the character at index 0 (will raise an error since strings are immutable)
("hello").__setitem__(0, "H")  # Set the character at index 0 (will raise an error since strings are immutable) 