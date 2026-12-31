# Dunder Methods in Python

**Dunder** means **double underscore**. Dunder methods start and end with `__`, such as `__str__`, `__len__`, and `__call__`.

Dunder methods are also called **magic methods** or **special methods**. Python calls them automatically when an object uses built-in syntax or a built-in function.

Example:

```python
str(action_figure)
len(action_figure)
action_figure()
action_figure["name"]
```

Python translates these operations to dunder calls such as:

```python
action_figure.__str__()
action_figure.__len__()
action_figure.__call__()
action_figure.__getitem__("name")
```

You normally call the built-in operation instead of calling the dunder method directly.

## Example from `dunder_method.py`

```python
class Toy:
    def __init__(self, color, age):
        self.color = color
        self.age = age
        self.my_dict = {
            "name": "Yoyo",
            "has_pets": False
        }

    def __str__(self):
        return f"{self.color} toy, {self.age} years old"

    def __len__(self):
        return 5

    def __del__(self):
        print(f"{self.color} toy is being deleted")

    def __call__(self):
        return "Yes ??"

    def __getitem__(self, i):
        return self.my_dict[i]
```

Creating the object:

```python
action_figure = Toy("red", 5)
```

## `__init__`

`__init__` runs when a new object is created.

```python
def __init__(self, color, age):
    self.color = color
    self.age = age
    self.my_dict = {
        "name": "Yoyo",
        "has_pets": False
    }
```

It initializes the object's state:

- `color`
- `age`
- `my_dict`

## `__str__`

`__str__` controls the human-readable string returned by `str(object)`.

```python
def __str__(self):
    return f"{self.color} toy, {self.age} years old"
```

Usage:

```python
print(action_figure.__str__())
print(str(action_figure))
print(action_figure)
```

Output:

```text
red toy, 5 years old
red toy, 5 years old
red toy, 5 years old
```

Calling `str(action_figure)` is preferable to calling `action_figure.__str__()` directly.

`__str__` should return a string. Its purpose is to provide a readable description of the object.

Without `__str__`, a custom object would usually display its default representation, such as:

```text
<__main__.Toy object at 0x...>
```

## `__len__`

`__len__` controls `len(object)`.

```python
def __len__(self):
    return 5
```

Usage:

```python
print(len(action_figure))  # 5
```

Python calls `action_figure.__len__()` automatically.

The result must be a non-negative integer. The implementation should represent a meaningful size.

In this toy example, `5` is a fixed demonstration value. In a real object, `__len__` should generally return the actual number of stored items.

For a real collection:

```python
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)


cart = ShoppingCart()
cart.add("Laptop")
cart.add("Mouse")

print(len(cart))  # 2
```

Here, changing the object updates `len(cart)` correctly.

## `__call__`

`__call__` allows an object to be called like a function.

```python
def __call__(self):
    return "Yes ??"
```

Usage:

```python
print(action_figure())  # Yes ??
```

Python calls `action_figure.__call__()` when `action_figure(...)` is written.

Use `__call__` when an object represents an action or callable configuration.

Real use case:

```python
class Discount:
    def __init__(self, percent):
        self.percent = percent

    def __call__(self, price):
        return price * (1 - self.percent / 100)


student_discount = Discount(20)

print(student_discount(1000))  # 800.0
print(student_discount(500))   # 400.0
```

The object behaves like a function but also keeps configuration in its attributes.

## `__getitem__`

`__getitem__` allows an object to support bracket access:

```python
object[key]
```

```python
def __getitem__(self, i):
    return self.my_dict[i]
```

Usage:

```python
print(action_figure["name"])      # Yoyo
print(action_figure["has_pets"])  # False
```

The expressions call:

```python
action_figure.__getitem__("name")
action_figure.__getitem__("has_pets")
```

The key is passed to `self.my_dict`, so missing keys behave like missing dictionary keys:

```python
print(action_figure["unknown"])  # KeyError
```

### Real use case: Read-only customer data

```python
class CustomerRecord:
    def __init__(self, name, email):
        self._data = {
            "name": name,
            "email": email
        }

    def __getitem__(self, key):
        if key not in self._data:
            raise KeyError(f"Unknown customer field: {key}")
        return self._data[key]


customer = CustomerRecord("Alice", "alice@example.com")

print(customer["name"])
print(customer["email"])
```

Here, bracket syntax provides a simple interface for controlled record access.

## `__del__`

`__del__` is called when an object is being finalized or deleted.

```python
def __del__(self):
    print(f"{self.color} toy is being deleted")
```

When the object is deleted with:

```python
del action_figure
```

Python may print:

```text
red toy is being deleted
```

The exact timing of `__del__` can be affected by object references and Python garbage collection.

`__del__` is not a normal cleanup method in most applications. It should not be used when cleanup must happen immediately or reliably.

Prefer `close()`, a context manager, or `try/finally` for resources such as files or database connections:

```python
class DatabaseConnection:
    def __init__(self):
        print("Connection opened")

    def close(self):
        print("Connection closed")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()


with DatabaseConnection():
    print("Using database")
```

Output:

```text
Connection opened
Using database
Connection closed
```

## Modifying Dunder Method Behavior

You can modify a dunder method to change how an object behaves with Python syntax.

For example, the class can customize `__len__` to return the actual number of toys:

```python
class ToyBox:
    def __init__(self, toys):
        self.toys = toys

    def __len__(self):
        return len(self.toys)

    def __str__(self):
        return f"Toy box containing {len(self)} toy(s)"


toy_box = ToyBox(["Yoyo", "Robot", "Car"])

print(toy_box)       # Toy box containing 3 toy(s)
print(len(toy_box))  # 3
```

This makes the new behavior consistent and useful:

- `__str__` controls display text
- `__len__` controls the object's reported size
- both methods read real object state instead of a fixed value

## Real Use Case: Vector or Measurements

Dunder methods can make custom data types easier to use.

```python
class Distance:
    def __init__(self, meters):
        self.meters = meters

    def __str__(self):
        return f"{self.meters} meters"

    def __add__(self, other):
        if not isinstance(other, Distance):
            raise TypeError("Can only add another Distance")
        return Distance(self.meters + other.meters)


first = Distance(100)
second = Distance(250)

print(first + second)  # 350 meters
```

The `__add__` method controls `+` for `Distance` objects.

## Real Use Case: A Custom String Template

```python
class Template:
    def __init__(self, text):
        self.text = text

    def __call__(self, name):
        return self.text.format(name=name)

    def __str__(self):
        return self.text


welcome = Template("Welcome, {name}!")

print(welcome("Alice"))  # Welcome, Alice!
print(str(welcome))      # Welcome, {name}!
```

The object is callable and has a readable string representation.

## Important Rules

When implementing dunder methods:

- use the intended return type
- `__str__` must return a string
- `__len__` must return a non-negative integer
- `__getitem__` should raise `KeyError` or `IndexError` appropriately
- `__add__` should handle unsupported types clearly
- do not call dunder methods directly unless debugging or defining them
- prefer built-in syntax: `str()`, `len()`, `()`, `[]`, and operators
- implement only methods that make the custom object intuitive

## Summary

- Dunder methods are special methods surrounded by double underscores.
- Python calls them automatically for built-in syntax and functions.
- `__str__` defines readable text for `str()` and `print()`.
- `__len__` defines `len(object)`.
- `__call__` allows an object to be called like a function.
- `__getitem__` defines bracket access.
- `__del__` runs during object finalization, but is not the preferred resource-cleanup method.
- Custom dunder implementations make objects behave like built-in Python types.