# Walrus Operator in Python

The walrus operator (`:=`) is an assignment expression that allows you to assign a value to a variable and use that value in the same expression. It was introduced in Python 3.8.

## 1. What is the Walrus Operator?

### Basic Concept
The walrus operator (`:=`) allows you to:
- Assign a value to a variable
- Use that assigned value in the same expression
- Reduce code redundancy and improve readability

### Syntax
```python
variable := value
```

### Why "Walrus"?
The `:=` symbol looks like the eyes and tusk of a walrus! 🦭

---

## 2. Without Walrus Operator (Before Python 3.8)

### Problem: Code Repetition
```python
# Without walrus operator - calling the same function twice
a = "helloooooooo"

# First call: len(a) in condition
if len(a) > 10:
    print(f"too long {len(a)} elements")  # Second call: len(a) again!
```

**Problems:**
- Calling `len(a)` twice - inefficient
- Code is repetitive
- If you need the calculated value, you must calculate it again
- Makes code longer than necessary

---

## 3. With Walrus Operator (Python 3.8+)

### Solution: Single Expression
```python
a = "helloooooooo"

# With walrus operator - assign AND use in one expression
if (n := len(a)) > 10:
    print(f"too long {n} elements")
```

**Benefits:**
✅ Assignment and usage in one expression
✅ No redundant function calls
✅ Variable `n` available within the scope
✅ Cleaner and more efficient code

---

## 4. Walrus Operator with If Statements

### Example 1: Simple Condition Check
```python
# Without walrus operator
user_input = input("Enter a number: ")
if user_input and user_input.isdigit():
    num = int(user_input)
    if num > 0:
        print(f"Positive: {num}")

# With walrus operator - much cleaner
if (user_input := input("Enter a number: ")) and user_input.isdigit():
    if (num := int(user_input)) > 0:
        print(f"Positive: {num}")
```

### Example 2: Length Check (From walrus.py)
```python
a = "helloooooooo"

# Without walrus operator
if len(a) > 10:
    print(f"too long {len(a)} elements")

# With walrus operator
if (n := len(a)) > 10:
    print(f"too long {n} elements")
```

**Real-life Use Case:**
```python
def validate_username(username):
    """Check if username is valid"""
    # Without walrus
    username = username.strip()
    if len(username) > 0 and len(username) <= 20:
        return True
    
    # With walrus - cleaner
    if 0 < (length := len(username.strip())) <= 20:
        print(f"Username '{username}' has valid length: {length}")
        return True
    return False
```

---

## 5. Walrus Operator with While Loops

### Example 1: Reading Input Until Condition Met
```python
# Without walrus operator
while True:
    command = input("Enter command (or 'quit'): ")
    if command == 'quit':
        break
    print(f"Processing: {command}")

# With walrus operator - single line condition
while (command := input("Enter command (or 'quit'): ")) != 'quit':
    print(f"Processing: {command}")
```

### Example 2: Shrinking String (From walrus.py)
```python
a = "helloooooooo"

# Without walrus operator
while True:
    if len(a) <= 1:
        break
    print(len(a))
    a = a[:-1]

# With walrus operator - assign in condition
while (n := len(a)) > 1:
    print(n)
    a = a[:-1]
```

**Output:**
```
12
11
10
9
8
7
6
5
4
3
2
```

**Real-life Use Case: Reading File Line by Line**
```python
# Without walrus operator
file = open("data.txt", "r")
while True:
    line = file.readline()
    if not line:
        break
    print(line.strip())
file.close()

# With walrus operator - much cleaner
with open("data.txt", "r") as file:
    while (line := file.readline()):
        print(line.strip())
```

---

## 6. Walrus Operator with List Comprehensions

### Example 1: Filter with Calculation
```python
# Without walrus operator
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = []
for num in numbers:
    squared = num ** 2
    if squared > 20:
        result.append(squared)

# With walrus operator in list comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = [squared for num in numbers if (squared := num ** 2) > 20]
print(result)  # Output: [25, 36, 49, 64, 81, 100]
```

**Real-life Use Case: Price Filter**
```python
# E-commerce: Get expensive items after discount
products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Phone", "price": 500},
    {"name": "Tablet", "price": 300},
    {"name": "Monitor", "price": 400}
]

# Without walrus
expensive_after_discount = []
for product in products:
    discounted_price = product["price"] * 0.8
    if discounted_price > 300:
        expensive_after_discount.append({
            "name": product["name"],
            "original": product["price"],
            "discounted": discounted_price
        })

# With walrus operator
expensive_after_discount = [
    {"name": p["name"], "original": p["price"], "discounted": disc_price}
    for p in products
    if (disc_price := p["price"] * 0.8) > 300
]
print(expensive_after_discount)
```

---

## 7. Walrus Operator with Dictionary Operations

### Example: Get and Process Dictionary Values
```python
# Without walrus operator
data = {"user": "Alice", "age": 30, "score": 95}

if "age" in data:
    age = data["age"]
    if age >= 18:
        print(f"Adult user, age: {age}")

# With walrus operator
if (age := data.get("age")) and age >= 18:
    print(f"Adult user, age: {age}")
```

**Real-life Use Case: API Response Handling**
```python
# Without walrus operator
api_response = {"status": 200, "data": {"user_id": 123, "name": "Alice"}}

if api_response.get("data"):
    data = api_response.get("data")
    if data.get("user_id"):
        user_id = data.get("user_id")
        print(f"User: {user_id}")

# With walrus operator - much cleaner
if (data := api_response.get("data")) and (user_id := data.get("user_id")):
    print(f"User: {user_id}")
```

---

## 8. Walrus Operator with Function Calls

### Example: Filtering Results
```python
# Without walrus operator
def get_user(username):
    users = {"alice": {"age": 30}, "bob": {"age": 25}}
    return users.get(username)

username = "alice"
if get_user(username):
    user = get_user(username)  # Called twice!
    print(f"User: {user}")

# With walrus operator - single call
if (user := get_user(username)):
    print(f"User: {user}")
```

**Real-life Use Case: Database Query**
```python
# Without walrus operator
def get_user_by_id(user_id):
    # Simulating database query
    database = {1: {"name": "Alice", "active": True}, 2: {"name": "Bob", "active": False}}
    return database.get(user_id)

user_id = 1
result = get_user_by_id(user_id)
if result and result.get("active"):
    user = get_user_by_id(user_id)
    print(f"Active user: {user['name']}")

# With walrus operator
if (user := get_user_by_id(user_id)) and user.get("active"):
    print(f"Active user: {user['name']}")
```

---

## 9. Walrus Operator with Regular Expressions

### Example: Pattern Matching
```python
import re

# Without walrus operator
text = "Email: john@example.com"
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

match = re.search(email_pattern, text)
if match:
    email = match.group()
    print(f"Found email: {email}")

# With walrus operator
if (match := re.search(email_pattern, text)):
    print(f"Found email: {match.group()}")
```

**Real-life Use Case: Input Validation**
```python
import re

def validate_and_extract_email(text):
    """Extract email from text"""
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    
    # With walrus operator
    if (match := re.search(pattern, text)):
        return match.group()
    return None

result = validate_and_extract_email("Contact: alice@example.com")
print(result)  # Output: alice@example.com
```

---

## 10. When to Use the Walrus Operator

### ✅ **Perfect Use Cases:**

1. **Avoiding Redundant Function Calls**
   ```python
   # Good: Call function only once
   if (data := expensive_calculation()) > threshold:
       process(data)
   ```

2. **Simplifying While Loops**
   ```python
   # Good: Assignment in condition
   while (line := file.readline()):
       process(line)
   ```

3. **Conditional Assignments**
   ```python
   # Good: Assign and check in one go
   if (user := get_user(id)):
       print(user.name)
   ```

4. **List/Dict Comprehensions with Filtering**
   ```python
   # Good: Calculate and filter simultaneously
   results = [result for item in items if (result := process(item)) > threshold]
   ```

### ❌ **Avoid Using When:**

1. **Simple Single Assignments**
   ```python
   # Bad: Unnecessarily complex
   if (x := 5) > 3:
       print(x)
   
   # Good: Use regular assignment
   x = 5
   if x > 3:
       print(x)
   ```

2. **Reducing Readability**
   ```python
   # Bad: Too many walrus operators make it confusing
   if (a := func1()) and (b := func2()) and (c := func3()):
       process(a, b, c)
   
   # Good: Use regular assignment for clarity
   a = func1()
   b = func2()
   c = func3()
   if a and b and c:
       process(a, b, c)
   ```

3. **Nested Expressions (Too Complex)**
   ```python
   # Bad: Hard to read
   if ((x := y := z := 5) > 3):
       print(x)
   
   # Good: Keep it simple
   x = y = z = 5
   if x > 3:
       print(x)
   ```

---

## 11. Comparison: Before and After

### Scenario 1: Input Validation
```python
# BEFORE (Without Walrus Operator) - Repetitive
password = input("Enter password: ")
if len(password) < 8:
    print(f"Password too short: {len(password)} characters")
elif len(password) > 20:
    print(f"Password too long: {len(password)} characters")
else:
    print(f"Valid password length: {len(password)} characters")

# AFTER (With Walrus Operator) - Clean
if (pwd_len := len(password := input("Enter password: "))) < 8:
    print(f"Password too short: {pwd_len} characters")
elif pwd_len > 20:
    print(f"Password too long: {pwd_len} characters")
else:
    print(f"Valid password length: {pwd_len} characters")
```

### Scenario 2: File Processing
```python
# BEFORE (Without Walrus Operator)
file = open("data.txt")
line = file.readline()
while line:
    print(line.strip())
    line = file.readline()
file.close()

# AFTER (With Walrus Operator)
with open("data.txt") as file:
    while (line := file.readline()):
        print(line.strip())
```

### Scenario 3: API Response Processing
```python
# BEFORE (Without Walrus Operator)
response = make_api_call()
if response and response.get("success"):
    data = response.get("data")
    if data and data.get("user"):
        user = data.get("user")
        print(f"User: {user['name']}")

# AFTER (With Walrus Operator)
if (response := make_api_call()) and \
   (data := response.get("data")) and \
   (user := data.get("user")):
    print(f"User: {user['name']}")
```

---

## 12. Real-World Examples

### Example 1: Web Scraping
```python
import re

def extract_emails(html_content):
    """Extract all emails from HTML content"""
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    
    emails = []
    for line in html_content.split('\n'):
        # With walrus: assign and check in one expression
        if (match := re.search(email_pattern, line)):
            emails.append(match.group())
    
    return emails

html = """
<div>Contact: alice@example.com</div>
<div>Support: support@company.org</div>
"""
print(extract_emails(html))
# Output: ['alice@example.com', 'support@company.org']
```

### Example 2: Data Validation and Processing
```python
def process_user_data(users):
    """Filter and process users based on criteria"""
    
    # Without walrus: redundant calculations
    # valid_users = []
    # for user in users:
    #     score = user.get("score", 0)
    #     if score > 50:
    #         valid_users.append({"name": user["name"], "score": score})
    
    # With walrus: cleaner and more efficient
    valid_users = [
        {"name": user["name"], "score": score}
        for user in users
        if (score := user.get("score", 0)) > 50
    ]
    
    return valid_users

users_data = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 45},
    {"name": "Charlie", "score": 90},
    {"name": "Diana", "score": 30}
]

result = process_user_data(users_data)
for user in result:
    print(f"{user['name']}: {user['score']}")
# Output:
# Alice: 85
# Charlie: 90
```

### Example 3: Configuration Validation
```python
def load_config(config_dict):
    """Load and validate configuration"""
    
    # With walrus operator for clean validation
    if (host := config_dict.get("host")) and \
       (port := config_dict.get("port", 8000)) and \
       (debug := config_dict.get("debug", False)):
        
        return {
            "host": host,
            "port": int(port),
            "debug": debug,
            "valid": True
        }
    
    return {"valid": False}

config = {
    "host": "localhost",
    "port": "3000",
    "debug": True
}

result = load_config(config)
print(result)
# Output: {'host': 'localhost', 'port': 3000, 'debug': True, 'valid': True}
```

---

## 13. Important Rules

### Rule 1: Parentheses Required
```python
# Walrus operator MUST be wrapped in parentheses in most contexts

# Wrong - will cause SyntaxError
if n := len(a) > 10:
    print(n)

# Correct - parentheses required
if (n := len(a)) > 10:
    print(n)
```

### Rule 2: Scope of Assigned Variable
```python
# The variable assigned with := is available in the outer scope

if (x := 10) > 5:
    print("Inside if")

print(x)  # x is still available here! Output: 10
```

### Rule 3: Can't Use in f-strings (In Some Cases)
```python
# This works - assignment in expression before f-string
if (n := len("hello")) > 3:
    print(f"Length: {n}")

# This may not work in older f-string implementations
# print(f"Length: {(n := len('hello'))}")  # Avoid this pattern
```

---

## 14. Summary

| Aspect | Walrus Operator | Regular Assignment |
|--------|-----------------|-------------------|
| **Syntax** | `var := value` | `var = value` |
| **Where used** | Inside expressions | Standalone statements |
| **Returns value** | Yes | No |
| **Can assign & use same line** | Yes | Partially |
| **Reduces redundancy** | Yes | No |
| **Python version** | 3.8+ | All versions |
| **Use for** | Calculations in conditions | Regular assignments |

---

## 15. Best Practices

✅ **DO:**
- Use for avoiding redundant function calls
- Use in loops and conditionals
- Use when it improves readability
- Keep expressions simple
- Wrap in parentheses

❌ **DON'T:**
- Use when it makes code less readable
- Use for simple single assignments
- Create overly complex nested expressions
- Forget parentheses
- Use in older Python projects (< 3.8)

---

## Conclusion

The walrus operator is a powerful tool that can make your code cleaner and more efficient by:
- ✅ Eliminating redundant calculations
- ✅ Simplifying while loops
- ✅ Making conditions more readable
- ✅ Reducing variable assignments
- ✅ Improving performance for expensive operations

Use it wisely to write more Pythonic and efficient code! 🐍
