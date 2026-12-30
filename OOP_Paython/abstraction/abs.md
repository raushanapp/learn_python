# Abstraction in Python

**Abstraction** means hiding complex implementation details and exposing only the operations a user needs.

A user can interact with an object through simple methods without needing to know how the data is stored or how the method works internally.

Abstraction helps make code:

- easier to use
- easier to change
- less dependent on implementation details
- more reusable

## Example from `abs.py`

```python
class PlayerCharacter:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    def run(self):
        print("run")

    def speak(self):
        print(f"my name is {self._name} and I am {self._age} years old.")


player1 = PlayerCharacter("Alice", 25)
player1.run()
player1.speak()
```

Output:

```text
run
my name is Alice and I am 25 years old.
```

The outside code only uses:

```python
player1.run()
player1.speak()
```

It does not need to know:

- that `_name` stores the name
- that `_age` stores the age
- how `speak()` creates its message
- how the values are formatted

This is abstraction: the public methods provide a simple interface while the internal details remain inside the class.

## The Role of the `_` Prefix

The leading underscore in `_name` and `_age` indicates that these attributes are intended for internal use:

```python
self._name = name
self._age = age
```

An underscore is a **Python naming convention**. It does not make an attribute private or prevent direct access.

The following code is possible, but it bypasses the intended class interface:

```python
player1._name = "!!!"
player1.speak()
```

For safer abstraction, the class should provide methods or properties that control changes instead of requiring outside code to modify `_name` and `_age` directly.

## Abstraction Example with a Controlled Interface

The following class hides the name and age behind public methods:

```python
class PlayerCharacter:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    def set_name(self, name):
        if not name.strip():
            raise ValueError("Name cannot be empty")
        self._name = name

    def set_age(self, age):
        if age < 0:
            raise ValueError("Age cannot be negative")
        self._age = age

    def run(self):
        print("run")

    def speak(self):
        print(
            f"my name is {self._name} "
            f"and I am {self._age} years old."
        )
```

Outside code uses the public methods:

```python
player = PlayerCharacter("Alice", 25)
player.set_name("Bob")
player.set_age(30)
player.speak()
```

Output:

```text
my name is Bob and I am 30 years old.
```

The internal attributes and validation rules are hidden from the caller.

## Real Use Case: Payment Service

A payment service is a useful real-world abstraction. An application may need to make a payment, but it should not handle payment gateway details itself.

```python
class PaymentService:
    def __init__(self, merchant_id):
        self._merchant_id = merchant_id
        self._connected = False

    def pay(self, amount):
        self._connect()
        self._send_request(amount)
        return self._confirm_payment(amount)

    def _connect(self):
        print("Connecting to payment gateway")
        self._connected = True

    def _send_request(self, amount):
        if not self._connected:
            raise RuntimeError("Payment gateway is not connected")

        print(f"Sending ${amount:.2f} payment request")

    def _confirm_payment(self, amount):
        print(f"Payment of ${amount:.2f} confirmed")
        return True
```

The application uses only the public `pay()` method:

```python
payment = PaymentService("STORE-123")
successful = payment.pay(250)

if successful:
    print("Order completed")
```

The application does not need to know how connection, request sending, or confirmation works internally.

## Real Use Case: File Reader

Another real use case is reading a file:

```python
class FileReader:
    def read(self, file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()


reader = FileReader()
content = reader.read("story.txt")
```

The caller uses `read()` without dealing directly with file opening, file handles, closing the file, or encoding details.

## Abstraction with Abstract Base Classes

Python also supports formal abstraction using `abc.ABC` and `@abstractmethod`:

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
```

`Shape` cannot be instantiated because `area()` is abstract. Each concrete shape must provide its own implementation:

```python
rectangle = Rectangle(4, 5)
print(rectangle.area())  # 20
```

This type of abstraction defines an interface that subclasses must follow.

## Abstraction vs Encapsulation

| Concept | Main purpose |
|---|---|
| Abstraction | Hide complexity and show only essential operations |
| Encapsulation | Bundle data and methods, then control access to them |

The concepts are related:

- Abstraction decides **what** the user can do.
- Encapsulation decides **how** data and behavior are grouped and protected.

In `abs.py`, the `_name` and `_age` attributes support encapsulation, while `run()` and `speak()` provide an abstracted interface.

## Summary

- Abstraction hides implementation details.
- The user interacts through simple public methods.
- `run()` and `speak()` hide how the player data is stored and used.
- `_name` and `_age` are internal attributes by convention.
- `_` does not make an attribute truly private in Python.
- Real-world abstractions include payment processing and file reading.
- `ABC` and `@abstractmethod` create formal abstract interfaces.