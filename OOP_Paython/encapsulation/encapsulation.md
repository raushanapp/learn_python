# Encapsulation in Python

**Encapsulation** means bundling related data and the methods that use that data inside one class.

It also means exposing only the operations a class should provide and hiding internal implementation details. Encapsulation helps make code:

- easier to understand
- safer to maintain
- less dependent on direct access to data
- less likely to be changed incorrectly

Python does not provide strict data hiding like some other languages. Instead, it mainly uses naming conventions.

## Example from `encapsulation.py`

```python
class PlayerCharacter:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):
        print("run")

    def speak(self):
        print(f"my name is {self.name} and I am {self.age} years old.")
```

Here, `PlayerCharacter` bundles:

- **Data:** `name` and `age`
- **Behavior:** `run()` and `speak()`

The constructor stores the data in instance attributes:

```python
player1 = PlayerCharacter("Alice", 25)
```

The object can then use its own methods:

```python
player1.run()
player1.speak()
```

Output:

```text
run
my name is Alice and I am 25 years old.
```

## How Encapsulation Is Used

`run()` and `speak()` are the operations exposed by the object. They allow the rest of the program to interact with a player through methods rather than using unrelated functions.

For example, `speak()` is responsible for presenting the player's name and age:

```python
def speak(self):
    print(f"my name is {self.name} and I am {self.age} years old.")
```

This keeps the message format inside the `PlayerCharacter` class. If the display format changes, it can be updated in `speak()` without changing every place that prints player information.

## Public Attributes

In the current example, `name` and `age` are public attributes because they do not begin with an underscore:

```python
self.name = name
self.age = age
```

They can be accessed and changed directly:

```python
print(player1.name)
player1.age = 26
```

Direct access is not an encapsulation violation, but it gives outside code control over the values. This can be unsafe when validation or rules are required.

## Real Use Case: Bank Account

In a real application, balance data should not usually be changed directly. Instead, the class can expose methods that validate operations:

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
            return

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
            return False

        if amount > self._balance:
            print("Insufficient balance")
            return False

        self._balance -= amount
        return True

    def get_balance(self):
        return self._balance
```

Usage:

```python
account = BankAccount("Alice", 100)

account.deposit(50)
account.withdraw(30)

print(account.get_balance())  # 120
```

The `_balance` attribute is intended as an internal attribute by Python convention. A single underscore indicates to other developers that it should not be accessed directly.

The actual external operations are controlled through `deposit()`, `withdraw()`, and `get_balance()`. For example, negative deposits and withdrawals greater than the available balance are rejected.

## Public and Private Naming Conventions

| Naming | Convention | Meaning |
|---|---|---|
| `name` | Public | Can be used by outside code |
| `_balance` | Protected/internal convention | Intended for internal use |
| `__balance` | Name-mangling convention | Intended to discourage outside access |

Python still allows access to underscored names. `_balance` is not truly protected by Python, and `__balance` is only name-mangled. It is not a security system.

Example of name mangling:

```python
class Account:
    def __init__(self):
        self.__balance = 100

account = Account()
print(account.__balance)  # AttributeError
print(account._Account__balance)  # 100
```

Using `__balance` mainly expresses intent and makes accidental outside access less likely.

## Properties for Controlled Access

Methods or properties can provide controlled access while keeping fields internal:

```python
class PlayerCharacter:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value
```

Now outside code uses:

```python
player = PlayerCharacter("Alice", 25)
print(player.age)
player.age = 26
```

The `age` property looks like an attribute, but assignment passes through the setter and applies validation.

## Encapsulation vs Other Concepts

- **Encapsulation:** combines data and behavior and controls access.
- **Abstraction:** hides complex details and exposes a simple interface.
- **Inheritance:** allows a class to reuse or extend another class.
- **Polymorphism:** allows different classes to provide the same operation with different implementations.

## Summary

- Encapsulation bundles related data and methods in a class.
- The `PlayerCharacter` example groups `name`, `age`, `run()`, and `speak()`.
- Public attributes such as `name` and `age` can be accessed directly.
- `_single_underscore` indicates an internal attribute by convention.
- `__double_underscore` activates name mangling and does not create true private variables.
- Methods and properties can validate and control access to internal data.
- Encapsulation improves organization, maintenance, and safety of object-oriented code.