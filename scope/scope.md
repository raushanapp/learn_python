# Scope in Python

## What is Scope?

Scope refers to the region of your program where a variable is accessible. Python uses **LEGB** rule to resolve variable names:

- **L**ocal - Inside the current function
- **E**nclosing - In the enclosing function (for nested functions)
- **G**lobal - At the module level
- **B**uilt-in - Python's built-in namespace

## Why is Scope Important?

1. **Namespace Management**: Prevents variable name conflicts
2. **Variable Visibility**: Controls which parts of code can access variables
3. **Memory Management**: Local variables are cleaned up after function execution
4. **Code Organization**: Helps write modular, maintainable code

---

## 1. Global Scope

Variables defined at the module level (outside any function) are in **global scope** and can be accessed anywhere in the module.

```python
# Global variable
message = "Hello, World!"

def greet():
    print(message)  # Can access global variable

greet()  # Output: Hello, World!
```

---

## 2. Local Scope

Variables defined inside a function are in **local scope** and can only be accessed within that function.

```python
def my_function():
    name = "Alice"  # Local variable
    print(name)

my_function()  # Output: Alice
# print(name)  # ERROR! name is not defined outside the function
```

---

## 3. Enclosing Scope (Nested Functions)

When a function is defined inside another function, the inner function can access variables from the outer function's scope.

```python
def outer():
    x = 10  # Enclosing scope variable

    def inner():
        print(x)  # Can access x from outer function

    inner()

outer()  # Output: 10
```

---

## 4. Built-in Scope

Python provides built-in functions and constants that are always available globally.

```python
# Built-in functions and constants
print(len([1, 2, 3]))  # len is built-in
result = max(5, 10, 3)  # max is built-in
print(result)  # Output: 10
```

---

## 5. Block Scope - Important Note!

**Python does NOT have block scope.** Unlike other languages, variables defined in `if`, `for`, or `while` blocks are still accessible outside the block.

```python
if True:
    x = 10

print(x)  # Output: 10 - x is still accessible!

for i in range(3):
    y = i

print(y)  # Output: 2 - y is still accessible!
```

---

## LEGB Rule in Action

Python searches for a variable in this order:

1. **Local** - Current function
2. **Enclosing** - Outer function (if nested)
3. **Global** - Module level
4. **Built-in** - Python's built-ins

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)  # Step 1: Finds 'x' in Local scope

    inner()
    print(x)  # Step 2: Finds 'x' in Enclosing scope

outer()
print(x)  # Step 3: Finds 'x' in Global scope
```

Output:

```
local
enclosing
global
```

---

## The `global` Keyword

Use the `global` keyword to modify a global variable from inside a function.

```python
count = 0

def increment():
    global count  # Declare that we're using the global variable
    count += 1

increment()
print(count)  # Output: 1
increment()
print(count)  # Output: 2
```

**Without `global` keyword:**

```python
count = 0

def increment():
    count += 1  # ERROR! Python thinks count is local but it's not assigned yet

# increment()  # This would raise: UnboundLocalError
```

---

## The `nonlocal` Keyword

Use the `nonlocal` keyword to modify a variable in an enclosing (outer) function.

```python
def outer():
    x = 10

    def inner():
        nonlocal x  # Declare that we're using the enclosing variable
        x += 5

    inner()
    print(x)  # Output: 15

outer()
```

**Difference between `global` and `nonlocal`:**

```python
x = "global"

def outer():
    x = "enclosing"

    def inner_global():
        global x  # Refers to the global x
        x = "changed global"

    def inner_nonlocal():
        nonlocal x  # Refers to the enclosing x
        x = "changed enclosing"

    inner_nonlocal()
    print(x)  # Output: changed enclosing
    inner_global()
    print(x)  # Output: changed enclosing (still the same)

outer()
print(x)  # Output: changed global
```

---

## Common Mistakes

### Mistake 1: Forgetting `global` Keyword

```python
total = 100

def add_to_total(amount):
    total += amount  # ERROR! Forgot 'global'

# add_to_total(50)  # UnboundLocalError
```

**Fix:**

```python
total = 100

def add_to_total(amount):
    global total
    total += amount

add_to_total(50)
print(total)  # Output: 150
```

### Mistake 2: Assuming Block Scope Exists

```python
for i in range(3):
    secret = "revealed"

print(secret)  # Output: revealed (not an error!)
```

---

## Best Practices

1. **Minimize Global Variables**: They can make code hard to debug
2. **Use Function Parameters**: Pass values as parameters instead of using globals
3. **Keep Local Scope Small**: Make functions focused and simple
4. **Be Explicit**: Use `global` and `nonlocal` when needed
5. **Return Values**: Return values from functions instead of modifying globals

**Good Practice:**

```python
def calculate_total(prices):
    return sum(prices)

prices = [10, 20, 30]
total = calculate_total(prices)
print(total)  # Output: 60
```

**Avoid:**

```python
total = 0

def calculate_total(prices):
    global total
    total = sum(prices)

prices = [10, 20, 30]
calculate_total(prices)
print(total)  # Output: 60
```

---

## Summary Table

| Scope Type | Location         | Accessible From           | How to Modify          |
| ---------- | ---------------- | ------------------------- | ---------------------- |
| Local      | Inside function  | Only within that function | Directly               |
| Enclosing  | Outer function   | Nested functions only     | Use `nonlocal`         |
| Global     | Module level     | Anywhere in module        | Use `global`           |
| Built-in   | Python built-ins | Everywhere (read-only)    | Cannot modify directly |

---

## Useful Functions

- `globals()` - Returns a dictionary of global variables
- `locals()` - Returns a dictionary of local variables
- `dir()` - Lists variables in current scope
- `vars()` - Similar to locals()

```python
x = 10

def test():
    y = 20
    print(locals())  # {'y': 20}
    print(globals())  # Includes 'x' and other global variables

test()
```
