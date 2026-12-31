# Inheritance in Python

**Inheritance** allows a class to reuse attributes and methods from another class.

The class that provides the attributes and methods is called the **parent class**, **base class**, or **superclass**. The class that receives them is called the **child class**, **subclass**, or **derived class**.

Inheritance:

- promotes code reuse
- creates an `is-a` relationship
- allows common behavior to be stored in one place
- lets child classes provide specialized behavior

## Example from `inheritance.py`

```python
class User:
    def sign_in(self):
        print("User signed in")


class Wizard(User):
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def attack(self):
        print(f"{self.name} attacks with {self.power}")


class Archer(User):
    def __init__(self, name, arrows):
        self.name = name
        self.arrows = arrows

    def attack(self):
        print(f"{self.name} attacks with {self.arrows} arrows")
```

`Wizard(User)` means that `Wizard` inherits from `User`. `Archer(User)` means that `Archer` also inherits from `User`.

Creating objects:

```python
wizard1 = Wizard("Merlin", 50)
archer1 = Archer("Robin", 30)
```

The objects can use their own `attack()` methods:

```python
wizard1.attack()
archer1.attack()
```

Output:

```text
Merlin attacks with 50
Robin attacks with 30 arrows
```

## Inherited Methods

`User` defines the common `sign_in()` method:

```python
class User:
    def sign_in(self):
        print("User signed in")
```

Because `Wizard` and `Archer` inherit from `User`, both can use `sign_in()` even though it is not defined inside either child class:

```python
wizard1.sign_in()
archer1.sign_in()
```

Both print:

```text
User signed in
```

## Syntax

Create a child class using this syntax:

```python
class ChildClass(ParentClass):
    pass
```

For example:

```python
class Wizard(User):
    pass
```

The child class inherits public and protected attributes and methods from the parent.

## `isinstance()` Function

`isinstance(object, class)` checks whether an object is an instance of a class or an inherited child of that class.

```python
print(isinstance(wizard1, User))
print(isinstance(archer1, User))
print(isinstance(wizard1, Wizard))
print(isinstance(archer1, Archer))
```

Output:

```text
True
True
True
True
```

This is true because:

- `wizard1` is a `Wizard`, and `Wizard` is a `User`
- `archer1` is an `Archer`, and `Archer` is a `User`
- each object is directly an instance of its own class

## Overriding Methods

Both child classes define their own `attack()` method:

```python
class Wizard(User):
    def attack(self):
        print(f"{self.name} attacks with {self.power}")


class Archer(User):
    def attack(self):
        print(f"{self.name} attacks with {self.arrows} arrows")
```

Defining a method in a child class with the same name as a parent method is called **method overriding**.

In this example, `User` has no `attack()` method, but the child classes still provide their own implementations. The concept is demonstrated through polymorphic behavior: calling `attack()` on different object types runs a different implementation.

## Constructors in Inherited Classes

Each child class defines its own `__init__` method:

```python
def __init__(self, name, power):
    self.name = name
    self.power = power
```

and:

```python
def __init__(self, name, arrows):
    self.name = name
    self.arrows = arrows
```

The parent `User` class does not currently define `__init__`, so there is no need to call `super().__init__()`.

If `User` later receives common initialization, a child constructor can call the parent constructor with `super()`:

```python
class User:
    def __init__(self, name):
        self.name = name

    def sign_in(self):
        print("User signed in")


class Wizard(User):
    def __init__(self, name, power):
        super().__init__(name)
        self.power = power
```

`super()` calls methods from the parent class.

## Real Use Case: Employee Management

An employee system can use a base `Employee` class for shared information:

```python
class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def work(self):
        print(f"{self.name} is working")

    def get_details(self):
        return f"{self.name}, ID: {self.employee_id}"


class Developer(Employee):
    def __init__(self, name, employee_id, programming_language):
        super().__init__(name, employee_id)
        self.programming_language = programming_language

    def work(self):
        print(
            f"{self.name} is developing software "
            f"using {self.programming_language}"
        )


class Manager(Employee):
    def __init__(self, name, employee_id, team_size):
        super().__init__(name, employee_id)
        self.team_size = team_size

    def work(self):
        print(f"{self.name} is managing a team of {self.team_size}")
```

Usage:

```python
developer = Developer("Alice", "D101", "Python")
manager = Manager("Bob", "M201", 8)

developer.work()
manager.work()

print(developer.get_details())
print(manager.get_details())
```

Every employee inherits `get_details()` from `Employee`. Each child class overrides `work()` to describe a specialized task.

## Real Use Case: Vehicle System

```python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"{self.brand} vehicle started")


class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors

    def start(self):
        print(f"{self.brand} car started")


class Motorcycle(Vehicle):
    def start(self):
        print(f"{self.brand} motorcycle started")
```

Usage:

```python
car = Car("Toyota", 4)
bike = Motorcycle("Honda")

car.start()
bike.start()
```

The relationship is:

```text
Car is a Vehicle.
Motorcycle is a Vehicle.
```

This is an `is-a` relationship, so inheritance is appropriate.

## Multiple Inheritance

Python supports inheritance from more than one parent:

```python
class Flying:
    def fly(self):
        print("Flying")


class Swimming:
    def swim(self):
        print("Swimming")


class Duck(Flying, Swimming):
    pass


duck = Duck()
duck.fly()
duck.swim()
```

Multiple inheritance should be used carefully because unrelated or overlapping parent classes can make method resolution difficult.

## When Inheritance Is Appropriate

Use inheritance when:

- child classes share common behavior
- the child is meaningfully a kind of the parent
- shared behavior belongs in the parent
- child classes need specialized implementations

Examples:

```text
Wizard is a User.
Archer is a User.
Developer is an Employee.
Manager is an Employee.
Car is a Vehicle.
```

## Inheritance vs Composition

Inheritance means `is-a`; composition means `has-a`.

```python
class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()
```

Here, a `Car` has an `Engine`, so composition is more natural than making `Engine` a parent of `Car`.

## Summary

- Inheritance allows a child class to reuse parent attributes and methods.
- `Wizard(User)` makes `Wizard` inherit from `User`.
- `Archer(User)` makes `Archer` inherit from `User`.
- Both subclasses inherit `sign_in()`.
- Each subclass can define a specialized `attack()` method.
- Method overriding replaces an inherited method with a subclass implementation.
- `isinstance()` identifies a class and its inheritance relationship.
- `super()` calls the parent class constructor or method.
- Real use cases include employee types, vehicles, game characters, and account types.