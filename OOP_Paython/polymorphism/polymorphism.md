# Polymorphism in Python

**Polymorphism** means “many forms.” It allows different objects to respond to the same method call with their own implementation.

The same function or method name can perform different work depending on the object that receives it.

Polymorphism helps us:

- write general functions that work with many object types
- add new classes without changing existing calling code
- reduce repeated `if/elif` code
- separate shared operations from specialized behavior

## Example from `polymorphism.py`

```python
class User:
    def sign_in(self):
        print("User signed in")

    def attack(self):
        print("Do Nothing attacks")


class Wizard(User):
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def attack(self):
        User.attack(self)
        print(f"{self.name} attacks with {self.power}")


class Archer:
    def __init__(self, name, arrows):
        self.name = name
        self.arrows = arrows

    def attack(self):
        print(f"{self.name} attacks with {self.arrows} arrows")
```

Both `Wizard` and `Archer` provide an `attack()` method. One general function can call that method on either object:

```python
def player_attack(player):
    player.attack()


wizard1 = Wizard("Merlin", 50)
archer1 = Archer("Robin", 30)

for player in [wizard1, archer1]:
    player_attack(player)
```

Output:

```text
Do Nothing attacks
Merlin attacks with 50
Robin attacks with 30 arrows
```

The loop does not check whether `player` is a wizard or an archer. It only expects the object to provide an `attack()` method.

## Method Overriding

`Wizard` inherits from `User`, and it replaces the inherited `attack()` method:

```python
class User:
    def attack(self):
        print("Do Nothing attacks")


class Wizard(User):
    def attack(self):
        User.attack(self)
        print(f"{self.name} attacks with {self.power}")
```

This is **method overriding**.

In `Wizard.attack()`, `User.attack(self)` explicitly calls the parent implementation. The wizard then adds its own behavior:

```text
Do Nothing attacks
Merlin attacks with 50
```

A preferred way to call the parent implementation is usually `super()`:

```python
class Wizard(User):
    def attack(self):
        super().attack()
        print(f"{self.name} attacks with {self.power}")
```

`super()` is more maintainable because it lets Python find the parent implementation automatically.

## Calling Polymorphic Objects

This function works with every object that has an `attack()` method:

```python
def player_attack(player):
    player.attack()
```

```python
player_attack(wizard1)
player_attack(archer1)
```

The `player_attack()` function is polymorphic because it delegates behavior to the object.

It does not need to know the object’s class:

```python
if isinstance(player, Wizard):
    ...
elif isinstance(player, Archer):
    ...
```

Instead, it uses the shared interface: `attack()`.

## Inheritance-Based Polymorphism

The wizard example uses inheritance:

```python
class Wizard(User):
    ...
```

Both a base-class reference and a subclass can call `attack()` polymorphically.

Although `Archer` in the current file does not inherit from `User`, it still works with `player_attack()` because Python is a dynamically typed language.

This is also called **duck typing**:

> If an object has the required method and behavior, Python can use it as though it is the expected type.

## Duck Typing

Duck typing focuses on methods and behavior rather than inheritance.

```python
class Archer:
    def attack(self):
        print("Archer attacks")


class Wizard:
    def attack(self):
        print("Wizard attacks")


def attack(player):
    player.attack()


attack(Archer())
attack(Wizard())
```

Neither class needs to inherit from the other.

The only requirement is that the object passed to `attack()` provides an `attack()` method.

## Real Use Case: Payment Methods

A store can process several payment types through one interface:

```python
class CardPayment:
    def pay(self, amount):
        print(f"Paid ${amount:.2f} using a card")


class CashPayment:
    def pay(self, amount):
        print(f"Paid ${amount:.2f} using cash")


class WalletPayment:
    def pay(self, amount):
        print(f"Paid ${amount:.2f} using a digital wallet")


def process_payment(payment_method, amount):
    payment_method.pay(amount)


process_payment(CardPayment(), 500)
process_payment(CashPayment(), 500)
process_payment(WalletPayment(), 500)
```

Output:

```text
Paid $500.00 using a card
Paid $500.00 using cash
Paid $500.00 using a digital wallet
```

The `process_payment()` function does not need a separate implementation for every payment type. Each class can change how `pay()` works while using the same interface.

## Real Use Case: File Export

An application may export reports in different formats:

```python
class PDFExporter:
    def export(self, report):
        print(f"Exporting {report} as PDF")


class CSVExporter:
    def export(self, report):
        print(f"Exporting {report} as CSV")


class JSONExporter:
    def export(self, report):
        print(f"Exporting {report} as JSON")


def export_report(exporter, report):
    exporter.export(report)


export_report(PDFExporter(), "Sales Report")
export_report(CSVExporter(), "Sales Report")
export_report(JSONExporter(), "Sales Report")
```

The caller remains simple even when more exporter classes are added later.

## Real Use Case: Notification System

```python
class EmailNotification:
    def send(self, message):
        print(f"Email sent: {message}")


class SMSNotification:
    def send(self, message):
        print(f"SMS sent: {message}")


class PushNotification:
    def send(self, message):
        print(f"Push notification sent: {message}")


def notify(notification_service, message):
    notification_service.send(message)


notify(EmailNotification(), "Welcome!")
notify(SMSNotification(), "Your order shipped")
notify(PushNotification(), "New offer available")
```

Every notification class implements `send()`, but each implementation uses a different communication channel.

## Polymorphism vs Method Overriding

| Term | Meaning |
|---|---|
| Polymorphism | Different objects respond through a common method interface |
| Method overriding | A subclass replaces a method inherited from a parent |
| Duck typing | Objects are accepted based on available methods, not inheritance |

Inheritance and method overriding can support polymorphism, but polymorphism does not require inheritance in Python.

## Benefits of Polymorphism

- Caller code is simpler.
- New object types can use existing functions.
- The function can accept objects without knowing their exact class.
- Specialized behavior remains inside each class.
- Code is easier to extend.

For example, adding a `Ninja` class with an `attack()` method would allow `player_attack(ninja1)` to work without changing the `player_attack()` function.

## Summary

- Polymorphism means that different objects can respond to the same method call differently.
- `Wizard.attack()` and `Archer.attack()` provide different implementations.
- `player_attack()` is a polymorphic function.
- `Wizard` overrides `User.attack()`.
- `User.attack(self)` directly calls the parent method.
- `super().attack()` is usually a cleaner parent-method call.
- Duck typing works through a shared method interface rather than inheritance.
- Real use cases include payments, report exports, notifications, games, and file formats.