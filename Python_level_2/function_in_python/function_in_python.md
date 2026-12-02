# Functions in Python

Functions are reusable blocks of code that perform specific tasks. They help organize code, make it more modular, and reduce redundancy.

## 1. Basic Functions

### What is a Function?
A function is a block of code that performs a specific task. It can accept input (parameters), process it, and return output.

### Syntax
```python
def function_name(parameters):
    """Docstring - describes what the function does"""
    # Function body
    return result
```

### Simple Example
```python
def say_hello():
    print("Hello!")

say_hello()  # Output: Hello!
```

**Real-life Use Case:**
```python
def send_notification(user_email, message):
    """Send notification to user"""
    # In a real app, this would send an email
    print(f"Email sent to {user_email}: {message}")

send_notification("user@example.com", "Your order is ready!")
```

---

## 2. Parameters vs Arguments

### Parameters
Variables in the function definition that receive values when the function is called.

### Arguments
The actual values passed to the function when it's called.

### Example
```python
# 'name' and 'emoji' are PARAMETERS
def greet(name, emoji):
    print(f"Hello, {name}! {emoji}")

# "Alice" and "😊" are ARGUMENTS
greet("Alice", "😊")  # Output: Hello, Alice! 😊
```

---

## 3. Types of Arguments

### A. Positional Arguments
Arguments passed in the same order as parameters are defined.

```python
def describe_person(name, age, city):
    print(f"{name} is {age} years old and lives in {city}")

# Positional arguments - order matters
describe_person("Alice", 30, "New York")
# Output: Alice is 30 years old and lives in New York
```

**Real-life Use Case:**
```python
def create_user_account(username, password, email):
    """Create a new user account"""
    print(f"Account created for {username} with email {email}")

create_user_account("johndoe", "securepass123", "john@example.com")
```

### B. Keyword Arguments
Arguments passed by explicitly specifying the parameter name, regardless of order.

```python
def describe_person(name, age, city):
    print(f"{name} is {age} years old and lives in {city}")

# Keyword arguments - order doesn't matter
describe_person(city="New York", name="Alice", age=30)
# Output: Alice is 30 years old and lives in New York
```

**When to Use Keyword Arguments:**
- When calling functions with many parameters
- When you want to make code more readable
- When you need to skip some parameters and use defaults for others

**Real-life Use Case:**
```python
def configure_server(host="localhost", port=8000, debug=False, ssl=True):
    """Configure server settings"""
    print(f"Server: {host}:{port}, Debug: {debug}, SSL: {ssl}")

# Using keyword arguments for clarity
configure_server(port=3000, debug=True)
# Output: Server: localhost:3000, Debug: True, SSL: True
```

---

## 4. Default Parameters

Default values are assigned when a parameter is not provided by the caller.

### Syntax
```python
def function_name(param1="default_value", param2="default"):
    # Function body
    pass
```

### Example
```python
def say_default_hello(name="World"):
    print(f"Hello, {name}!")

say_default_hello()           # Output: Hello, World!
say_default_hello("Alice")    # Output: Hello, Alice!
```

**Real-life Use Case:**
```python
def apply_discount(price, discount_percent=10):
    """Apply discount to price (default 10%)"""
    final_price = price - (price * discount_percent / 100)
    return final_price

# Regular customer gets default 10% discount
regular_customer_price = apply_discount(100)
print(f"Regular customer pays: ${regular_customer_price}")  # $90

# VIP customer gets 20% discount
vip_customer_price = apply_discount(100, discount_percent=20)
print(f"VIP customer pays: ${vip_customer_price}")  # $80
```

---

## 5. Return Statement

Functions can return values to be used elsewhere in the program.

### Example
```python
def sum1(num1, num2):
    return num1 + num2

total = sum1(3, 5)
print(total)  # Output: 8
```

### Important: Functions Without Return
If a function doesn't explicitly return a value, it returns `None`.

```python
def say_goodbye():
    print("Goodbye!")
    # No return statement

result = say_goodbye()
print(result)  # Output: None
```

**Real-life Use Case:**
```python
def calculate_shipping_cost(weight, distance):
    """Calculate shipping cost based on weight and distance"""
    base_rate = 5.0
    per_kg = 0.5
    per_km = 0.1
    
    shipping_cost = base_rate + (weight * per_kg) + (distance * per_km)
    return shipping_cost

# In an e-commerce app
order_weight = 2.5  # kg
delivery_distance = 50  # km
cost = calculate_shipping_cost(order_weight, delivery_distance)
print(f"Shipping cost: ${cost}")  # Output: Shipping cost: $12.5
```

---

## 6. *args (Variable Positional Arguments)

Use `*args` when you don't know how many positional arguments will be passed.

### Example
```python
def super_func(*args):
    print(args)  # args is a tuple
    print(sum(args))

super_func(1, 2, 3, 4, 5)
# Output: (1, 2, 3, 4, 5)
#         15
```

**Real-life Use Case:**
```python
def add_numbers(*numbers):
    """Add any number of arguments"""
    return sum(numbers)

print(add_numbers(5, 10))           # Output: 15
print(add_numbers(1, 2, 3, 4, 5))   # Output: 15
print(add_numbers(100, 200, 300))   # Output: 600

# In a shopping cart - calculate total price
def calculate_total(*prices):
    """Calculate total of multiple items"""
    return sum(prices)

total = calculate_total(29.99, 15.50, 42.00)
print(f"Total: ${total}")  # Output: Total: $87.49
```

---

## 7. **kwargs (Variable Keyword Arguments)

Use `**kwargs` when you don't know how many keyword arguments will be passed.

### Example
```python
def super_func(**kwargs):
    print(kwargs)  # kwargs is a dictionary
    total = 0
    for item in kwargs.values():
        total += item
    return total

result = super_func(num1=15, num2=23, num3=10)
# Output: {'num1': 15, 'num2': 23, 'num3': 10}
print(result)  # Output: 48
```

**Real-life Use Case:**
```python
def create_profile(**details):
    """Create a user profile with any details"""
    profile = {}
    for key, value in details.items():
        profile[key] = value
    return profile

# Flexible - pass different details for different users
user1 = create_profile(name="Alice", age=30, city="New York")
user2 = create_profile(name="Bob", age=25, job="Engineer", hobby="Gaming")

print(user1)  # {'name': 'Alice', 'age': 30, 'city': 'New York'}
print(user2)  # {'name': 'Bob', 'age': 25, 'job': 'Engineer', 'hobby': 'Gaming'}
```

---

## 8. Combining args and kwargs

You can use both `*args` and `**kwargs` together. The order matters:
1. Regular parameters
2. `*args`
3. Default parameters
4. `**kwargs`

### Example
```python
def super_func(name, *args, age=18, **kwargs):
    print(f"Name: {name}")
    print(f"Args: {args}")
    print(f"Age: {age}")
    print(f"Kwargs: {kwargs}")

super_func("Alice", 1, 2, 3, age=30, city="NYC", hobby="coding")
# Output:
# Name: Alice
# Args: (1, 2, 3)
# Age: 30
# Kwargs: {'city': 'NYC', 'hobby': 'coding'}
```

**Real-life Use Case:**
```python
def order_food(customer_name, *items, delivery_address="To be confirmed", **preferences):
    """Place a food order"""
    order = {
        'customer': customer_name,
        'items': items,
        'delivery': delivery_address,
        'preferences': preferences
    }
    return order

order = order_food(
    "Alice",
    "Pizza", "Coke", "Dessert",  # *items
    delivery_address="123 Main St",
    no_onions=True,
    extra_cheese=True,
    leave_at_door=False
)

print(order)
# Output: {'customer': 'Alice', 'items': ('Pizza', 'Coke', 'Dessert'), 
#          'delivery': '123 Main St', 'preferences': {'no_onions': True, 
#          'extra_cheese': True, 'leave_at_door': False}}
```

---

## 9. Docstrings

Docstrings are documentation strings that explain what a function does, what parameters it expects, and what it returns.

### Syntax
```python
def function_name(parameters):
    """
    Brief description of what the function does.
    
    Parameters:
    param1 (type): Description of param1
    param2 (type): Description of param2
    
    Returns:
    type: Description of return value
    
    Raises:
    Exception: Description of when exception is raised
    
    Example:
    >>> function_name(arg1, arg2)
    expected_output
    """
    # Function body
    pass
```

### Example from docstrings.py
```python
def test(a):
    """
    This is a test function that takes one argument.

    Parameters:
    a (any): The input argument.

    Returns:
    None
    """
    print(a)
    
test("Hello, World!")  # Output: Hello, World!
help(test)             # Shows the docstring
print(test.__doc__)    # Prints the docstring
```

**When to Use Docstrings:**
- For all public functions and classes
- To document parameters, return values, and exceptions
- To provide usage examples
- To help other developers understand your code

**Real-life Use Case:**
```python
def calculate_bmi(weight, height):
    """
    Calculate Body Mass Index (BMI).
    
    Parameters:
    weight (float): Weight in kilograms
    height (float): Height in meters
    
    Returns:
    float: BMI value rounded to 2 decimal places
    
    Raises:
    ValueError: If weight or height is non-positive
    
    Example:
    >>> calculate_bmi(70, 1.75)
    22.86
    """
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive")
    
    bmi = weight / (height ** 2)
    return round(bmi, 2)

# Using help()
help(calculate_bmi)

# Accessing docstring directly
print(calculate_bmi.__doc__)

# Testing
print(calculate_bmi(70, 1.75))  # Output: 22.86
```

**Benefits of Docstrings:**
✅ Makes code self-documenting
✅ Provides help through Python's help() function
✅ Improves code maintainability
✅ Facilitates team collaboration
✅ Useful for IDE auto-completion and hints

---

## 10. Function Design Principles

Good functions follow these principles:

✅ **Do One Thing Really Well** - Each function should have a single responsibility
✅ **Return Something** - Functions should return useful results
✅ **Clear and Descriptive Name** - Name should indicate what it does
✅ **Minimal Side Effects** - Avoid changing external state unexpectedly
✅ **Easy to Test** - Functions should be testable in isolation
✅ **Well-defined Input and Output** - Clear expectations
✅ **Avoid Unnecessary Complexity** - Keep it simple
✅ **Consistent Style** - Follow conventions
✅ **Appropriate Error Handling** - Handle errors gracefully

### Good Example (Follows All Principles)
```python
def validate_email(email):
    """
    Validate if email format is correct.
    
    Parameters:
    email (str): Email address to validate
    
    Returns:
    bool: True if valid, False otherwise
    """
    return '@' in email and '.' in email

def send_welcome_email(user_email):
    """Send welcome email to new user"""
    if not validate_email(user_email):
        raise ValueError("Invalid email format")
    
    print(f"Welcome email sent to {user_email}")
    return True

# Usage
try:
    send_welcome_email("user@example.com")
except ValueError as e:
    print(f"Error: {e}")
```

### Bad Example (Violates Multiple Principles)
```python
def doStuff(x,y):  # Unclear name, single-letter parameters
    # Does multiple things: validates, processes, and stores
    if x and y:
        result = x + y
        print("Processing...")
        # Side effect: modifying global state - BAD!
        global_data.append(result)
        return result
```

---

## 11. Functions vs Methods

### Understanding the Difference

**Functions:**
- Standalone blocks of code
- Called directly by name: `function_name()`
- Not tied to any object
- General-purpose operations

**Methods:**
- Functions associated with objects
- Called using dot notation: `object.method()`
- Belong to and operate on specific objects
- Object-specific operations

### Examples

**Built-in Functions:**
```python
print()           # Function - operates on any input
len([1, 2, 3])    # Function - returns length
sum([1, 2, 3])    # Function - returns sum
max([1, 2, 3])    # Function - returns max value
min([1, 2, 3])    # Function - returns min value
```

**Custom Functions:**
```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))  # Output: Hello, Alice!
```

**String Methods (Methods belong to string objects):**
```python
"hello".upper()           # Method - returns HELLO
"hello".capitalize()      # Method - returns Hello
"hello world".replace('world', 'Python')  # Method - returns hello Python
"hello,world".split(',')  # Method - returns ['hello', 'world']
```

**List Methods (Methods belong to list objects):**
```python
numbers = [1, 2, 3]
numbers.append(4)         # Method - modifies list
numbers.sort()            # Method - sorts list
numbers.reverse()         # Method - reverses list
numbers.pop()             # Method - removes and returns last item
```

**Dictionary Methods (Methods belong to dictionary objects):**
```python
user = {'name': 'Alice', 'age': 30}
user.keys()               # Method - returns dict_keys(['name', 'age'])
user.values()             # Method - returns dict_values(['Alice', 30])
user.items()              # Method - returns dict_items([('name', 'Alice'), ('age', 30)])
user.get('name')          # Method - returns 'Alice'
user.pop('age')           # Method - removes key and returns its value
user.update({'email': 'alice@example.com'})  # Method - adds new key-value pair
user.clear()              # Method - removes all items
```

### Key Difference Table

| Aspect | Function | Method |
|--------|----------|--------|
| **Called by** | Direct name | Dot notation |
| **Belongs to** | Standalone | Object/Class |
| **Example** | `len(list)` | `list.append(item)` |
| **Ownership** | Independent | Owned by object |
| **Self parameter** | No | Yes (implicit) |
| **Purpose** | General operations | Object-specific operations |

### Real-life Use Case: When to Use Each

**Use Functions:**
```python
def calculate_discount(price, discount_percent):
    """Calculate discount for any price"""
    return price * (1 - discount_percent / 100)

shirt_price = 50
pants_price = 80

# Same function used for different items
shirt_discount = calculate_discount(shirt_price, 20)
pants_discount = calculate_discount(pants_price, 15)

print(f"Shirt sale: ${shirt_discount}")     # Shirt sale: $40
print(f"Pants sale: ${pants_discount}")     # Pants sale: $68
```

**Use Methods:**
```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def apply_discount(self, discount_percent):
        """Apply discount to this specific product"""
        self.price = self.price * (1 - discount_percent / 100)
        return self.price
    
    def get_info(self):
        """Get product information"""
        return f"{self.name}: ${self.price}"

shirt = Product("T-Shirt", 50)
pants = Product("Pants", 80)

# Methods work on specific objects
shirt.apply_discount(20)
pants.apply_discount(15)

print(shirt.get_info())  # T-Shirt: $40.0
print(pants.get_info())  # Pants: $68.0
```

**When to Use What:**

✅ **Use Functions When:**
- Performing generic operations that work on any data
- Writing utility code for common tasks
- Operation doesn't belong to a specific object
- Example: data validation, calculations, conversions

✅ **Use Methods When:**
- Operating on object-specific data
- Encapsulating behavior with objects
- Working with classes and instances
- Example: modifying object state, retrieving object data

---

## 12. Nested Functions (Closures)

Functions defined inside other functions. Powerful for creating specialized functions and decorators.

### Example
```python
def outer(x, y):
    def inner(a, b):
        return a + b
    return inner(x, y)

result = outer(3, 5)
print(result)  # Output: 8
```

**Real-life Use Case: Function Factory**
```python
def create_multiplier(factor):
    """Create a multiplier function with a specific factor"""
    def multiply(number):
        return number * factor
    return multiply

# Create specialized multiplier functions
double = create_multiplier(2)
triple = create_multiplier(3)
half = create_multiplier(0.5)

print(double(5))  # Output: 10
print(triple(5))  # Output: 15
print(half(5))    # Output: 2.5
```

**Real-world E-commerce Example:**
```python
def create_price_calculator(store_name, tax_rate, shipping_cost):
    """Create a price calculator for a specific store"""
    def calculate_final_price(base_price):
        tax = base_price * tax_rate
        final_price = base_price + tax + shipping_cost
        return round(final_price, 2)
    
    return calculate_final_price

# Create calculators for different stores
walmart_calc = create_price_calculator("Walmart", 0.07, 5.00)
amazon_calc = create_price_calculator("Amazon", 0.08, 10.00)
local_store_calc = create_price_calculator("Local", 0.06, 3.00)

item_price = 100

print(f"Walmart: ${walmart_calc(item_price)}")        # Walmart: $112.0
print(f"Amazon: ${amazon_calc(item_price)}")          # Amazon: $118.0
print(f"Local Store: ${local_store_calc(item_price)}") # Local Store: $109.0
```

**Benefits of Nested Functions:**
- Encapsulation - inner functions are hidden
- Closures - access outer function's variables
- Factory pattern - create specialized functions
- Decorators - enhance function behavior

---

## Summary Table

| Concept | Purpose | When to Use | Example |
|---------|---------|------------|---------|
| **Functions** | Reusable code | General tasks | `def greet(name):` |
| **Parameters** | Function inputs | Define inputs | `def func(param1):` |
| **Return** | Function output | Get results | `return result` |
| **Default Parameters** | Pre-set values | Optional params | `def func(name="World"):` |
| ***args** | Variable positional | Unknown count | `def func(*args):` |
| ****kwargs** | Variable keyword | Named flexible params | `def func(**kwargs):` |
| **Docstrings** | Documentation | Explain functions | `"""Description"""` |
| **Methods** | Object operations | Object-specific tasks | `str.upper()` |
| **Nested Functions** | Inner logic | Closures/decorators | Function factories |

---

## Best Practices Checklist

✅ Use meaningful function names (snake_case)
✅ Keep functions small and focused (do one thing)
✅ Write docstrings for all public functions
✅ Use type hints for clarity
✅ Handle errors appropriately
✅ Avoid modifying global variables
✅ Keep parameter lists short
✅ Use *args, **kwargs for variable parameters
✅ Test functions independently
✅ Follow Python naming conventions
✅ Document parameters, returns, and exceptions
✅ Provide usage examples in docstrings

By following these principles and understanding these concepts, you'll write clean, maintainable, and professional Python code!
