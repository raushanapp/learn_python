# Clean Code Principles

Clean code is writing code that is easy to read, understand, and maintain. It follows best practices and conventions that make collaboration seamless and reduce technical debt.

## 1. Simplicity and Clarity

### Principle
Write code that is simple and clear. Avoid unnecessary complexity and make your intent obvious.

### Bad Example (Complex)
```python
def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
```

**Problems:**
- Unnecessary if-else statement
- Overly verbose for a simple operation
- Creates unnecessary branches in the code

### Good Example (Simple)
```python
def is_even(num):
    return num % 2 == 0
```

**Benefits:**
- One line and clear
- Returns the boolean result directly
- Easy to understand at a glance
- Reduces code length by 50%

---

## 2. Meaningful Names

### Principle
Use clear, descriptive names for variables, functions, and classes that reveal intent and meaning.

### Good Examples
```python
# Good function names
def calculate_total_price(items):
    return sum(item.price for item in items)

def is_user_valid(user):
    return user.age >= 18 and user.email

def get_active_customers():
    return [customer for customer in customers if customer.is_active]

# Good variable names
user_age = 25
total_items = 10
is_premium_member = True
```

### Bad Examples
```python
# Avoid single letters (except in loops) or cryptic names
def calc(x):
    return x * 2

result = x + y + z  # What do these represent?
temp = get_data()   # Too vague - which data?
```

---

## 3. Keep Functions Small and Focused

### Principle
Each function should do one thing well. Functions should be small and have a single responsibility.

### Good Example
```python
def validate_email(email):
    """Check if email format is valid."""
    return '@' in email and '.' in email

def validate_age(age):
    """Check if age is valid."""
    return isinstance(age, int) and age >= 0

def register_user(email, age):
    """Register a new user."""
    if not validate_email(email):
        return False
    if not validate_age(age):
        return False
    # Save user to database
    return True
```

### Bad Example
```python
def register_user(email, age):
    """Do everything in one function."""
    if '@' not in email or '.' not in email:
        return False
    if not isinstance(age, int) or age < 0:
        return False
    # Validation, processing, and saving all mixed together
    return True
```

---

## 4. DRY - Don't Repeat Yourself

### Principle
Avoid duplicating code. If you write the same logic twice, extract it into a reusable function.

### Bad Example (Repetitive)
```python
# Checking for valid input in multiple places
def add_user(name, email):
    if name == "" or len(name) < 2:
        print("Invalid name")
        return False
    if email == "" or '@' not in email:
        print("Invalid email")
        return False
    return True

def update_user(name, email):
    if name == "" or len(name) < 2:
        print("Invalid name")
        return False
    if email == "" or '@' not in email:
        print("Invalid email")
        return False
    return True
```

### Good Example (DRY)
```python
def is_valid_name(name):
    """Validate name."""
    return name and len(name) >= 2

def is_valid_email(email):
    """Validate email."""
    return email and '@' in email

def validate_user(name, email):
    """Validate user information."""
    if not is_valid_name(name):
        print("Invalid name")
        return False
    if not is_valid_email(email):
        print("Invalid email")
        return False
    return True

def add_user(name, email):
    return validate_user(name, email)

def update_user(name, email):
    return validate_user(name, email)
```

---

## 5. Use Type Hints and Documentation

### Principle
Use type hints to make function signatures clear and add docstrings to explain what the function does.

### Good Example
```python
def calculate_discount(price: float, discount_percent: int) -> float:
    """
    Calculate the final price after applying a discount.
    
    Args:
        price: The original price (float)
        discount_percent: The discount percentage (0-100)
    
    Returns:
        The final price after discount
    
    Raises:
        ValueError: If price is negative or discount_percent is invalid
    """
    if price < 0:
        raise ValueError("Price cannot be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount
```

### Bad Example
```python
def calc(p, d):
    return p - (p * d / 100)  # Unclear parameters and no documentation
```

---

## 6. Error Handling

### Principle
Handle errors gracefully and provide meaningful error messages.

### Good Example
```python
def parse_integer(value: str) -> int:
    """Convert string to integer with proper error handling."""
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"'{value}' is not a valid integer")
    except TypeError:
        raise TypeError(f"Expected string, got {type(value).__name__}")
```

### Bad Example
```python
def parse_integer(value):
    return int(value)  # Crashes without meaningful error message
```

---

## 7. Constants Should Be Named Clearly

### Principle
Use descriptive names for constants and define them at the top of your file.

### Good Example
```python
# At the top of the file
MAX_USERNAME_LENGTH = 50
MIN_PASSWORD_LENGTH = 8
DEFAULT_TIMEOUT_SECONDS = 30
ADMIN_ROLE = "admin"

def validate_username(username: str) -> bool:
    return len(username) <= MAX_USERNAME_LENGTH
```

### Bad Example
```python
def validate_username(username):
    return len(username) <= 50  # Magic number - what does 50 mean?
```

---

## 8. Avoid Deep Nesting

### Principle
Keep code indentation levels shallow. Too much nesting makes code hard to follow.

### Bad Example (Deeply Nested)
```python
def process_orders(orders):
    for order in orders:
        if order.status == "pending":
            if order.customer:
                if order.customer.is_verified:
                    if order.total > 0:
                        # Process order
                        pass
```

### Good Example (Flattened)
```python
def process_orders(orders):
    for order in orders:
        if not is_order_valid(order):
            continue
        process_order(order)

def is_order_valid(order) -> bool:
    return (order.status == "pending" and 
            order.customer and 
            order.customer.is_verified and 
            order.total > 0)
```

---

## 9. Use List Comprehensions (when appropriate)

### Principle
Use Python idioms like list comprehensions for cleaner, more Pythonic code.

### Good Example
```python
# Pythonic way
even_numbers = [x for x in range(10) if x % 2 == 0]

# Getting first names
first_names = [user.first_name for user in users]

# Creating a dictionary
user_dict = {user.id: user.name for user in users}
```

### Less Ideal Example
```python
# More verbose
even_numbers = []
for x in range(10):
    if x % 2 == 0:
        even_numbers.append(x)
```

---

## 10. Keep It Simple (KISS Principle)

### Principle
Favor simple solutions over complex ones. If you need to explain how your code works, it's probably too complex.

### Good Example
```python
# Simple and clear
def is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

### Unnecessarily Complex Example
```python
# Overly complex
def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False
```

---

## Summary

Clean code practices:
✅ Write simple, clear code
✅ Use meaningful names
✅ Keep functions small and focused
✅ Follow DRY principle
✅ Add type hints and documentation
✅ Handle errors properly
✅ Use constants for magic numbers
✅ Keep nesting shallow
✅ Use Python idioms
✅ Prefer simplicity over complexity

By following these principles, you'll write code that is easier to understand, maintain, and collaborate on with other developers.
