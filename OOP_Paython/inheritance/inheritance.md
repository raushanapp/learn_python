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
    def __init__(self, email):
        self.email = email

    def sign_in(self):
        print("User signed in")


class Wizard(User):
    def __init__(self, name, power, email):
        User.__init__(self, email=email)
        self.name = name
        self.power = power

    def attack(self):
        print(f"{self.name} attacks with {self.power}")


class Archer(User):
    def __init__(self, name, arrows, email):
        super().__init__(email=email)
        self.name = name
        self.arrows = arrows

    def attack(self):
        print(f"{self.name} attacks with {self.arrows} arrows")
```

`Wizard(User)` means that `Wizard` inherits from `User`. `Archer(User)` means that `Archer` also inherits from `User`.

Creating objects:

```python
wizard1 = Wizard("Merlin", 50, "merlin@example.com")
archer1 = Archer("Robin", 30, "robin@example.com")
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

The `User` class now defines shared initialization:

```python
class User:
    def __init__(self, email):
        self.email = email
```

Each child class defines its own `__init__` method, and also initializes the inherited `email` attribute.

The wizard uses the parent class name directly:

```python
def __init__(self, name, power, email):
    User.__init__(self, email=email)
    self.name = name
    self.power = power
```

The archer uses `super()`:

```python
def __init__(self, name, arrows, email):
    super().__init__(email=email)
    self.name = name
    self.arrows = arrows
```

Calling the parent constructor initializes `email`:

```python
print(wizard1.email)  # merlin@example.com
print(archer1.email)  # robin@example.com
```

Both approaches call the `User` constructor:

```python
User.__init__(self, email=email)
super().__init__(email=email)
```

`super()` is usually preferred because it works with the current class hierarchy and remains easier to maintain.

## Introspection

**Introspection** means examining a running object or class to discover its type and available attributes and methods.

Python provides functions and attributes for this purpose.

### Check the exact type

```python
print(type(wizard1))
print(type(archer1))
```

The result shows the runtime class of each object:

```text
<class '__main__.Wizard'>
<class '__main__.Archer'>
```

### Inspect available names

```python
print(dir(wizard1))
print(dir(archer1))
```

`dir()` returns a list of names available on an object, including:

- inherited methods such as `sign_in()`
- its own methods such as `attack()`
- attributes such as `name`, `power`, `arrows`, and `email`
- built-in Python attributes and methods

Introspection is useful for debugging and exploring unfamiliar objects.

## Checking Object Types

`isinstance(object, class)` checks whether an object is an instance of a class or an inherited child of that class.

This example checks both direct and inherited class relationships:

```python
print(isinstance(wizard1, User))
print(isinstance(archer1, User))
print(isinstance(wizard1, Wizard))
print(isinstance(archer1, Archer))
```

The result is:

```text
True
True
True
True
```

`isinstance()` is more useful in normal application code than checking exact types with `type()`. It also recognizes an instance's inherited parent class.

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
- The parent `User` constructor initializes the shared `email` attribute.
- Child constructors use `User.__init__()` or `super()` to initialize shared parent data.
- Each subclass can define a specialized `attack()` method.
- Method overriding replaces an inherited method with a subclass implementation.
- `isinstance()` identifies a class and its inheritance relationship.
- `type()` identifies the exact runtime class, while `dir()` inspects available names.
- Introspection helps inspect objects while the program is running.
- `super()` calls the parent class constructor or method.
- Real use cases include employee types, vehicles, game characters, and account types.

## Multiple Inheritance in the Updated Example

The updated inheritance example adds `HybridBorg`, a class that combines features from both `Wizard` and `Archer`:

```python
class HybridBorg(Wizard, Archer):
    def __init__(self, name, power, arrows, email):
        Wizard.__init__(self, name=name, power=power, email=email)
        Archer.__init__(self, name=name, arrows=arrows, email=email)
```

`HybridBorg(Wizard, Archer)` means that `HybridBorg` inherits behavior and attributes from two parents:

- `Wizard` provides `name`, `power`, and `attack()`
- `Archer` provides `arrows` and `run()`
- `User` provides `email` and `sign_in()`

Create a hybrid object:

```python
hb1 = HybridBorg(
    "Hybrid",
    40,
    20,
    "hybrid@example.com"
)

print(hb1.name)   # Hybrid
print(hb1.power)  # 40
print(hb1.arrows) # 20

hb1.attack()
hb1.run()
hb1.sign_in()
```

Expected specialized output:

```text
Hybrid attacks with 40
Hybrid is running
User signed in
```

### Why `HybridBorg.attack()` Uses the Wizard Implementation

The inheritance order determines method lookup:

```python
class HybridBorg(Wizard, Archer):
    pass
```

Python searches from left to right for `attack()`:

```text
HybridBorg
Wizard
Archer
User
object
```

Because `Wizard` appears first and defines `attack()`, the wizard implementation is used. The same `attack()` call could use an archer implementation if `Archer` appeared first and had the only matching method.

You can inspect the actual lookup order with:

```python
print(HybridBorg.__mro__)
print(HybridBorg.mro())
```

Output has this general order:

```text
HybridBorg, Wizard, Archer, User, object
```

This lookup order is called the **Method Resolution Order**, or **MRO**.

## Direct Constructor Calls

The updated example initializes both parents explicitly:

```python
Wizard.__init__(
    self,
    name=name,
    power=power,
    email=email
)

Archer.__init__(
    self,
    name=name,
    arrows=arrows,
    email=email
)
```

Direct calls make the initialization code very clear:

- `Wizard.__init__()` initializes `name`, `power`, and `email`
- `Archer.__init__()` initializes `name`, `arrows`, and `email`

This may be suitable for a small learning example. However, direct parent constructor calls can cause initialization problems in larger class hierarchies because the shared `User` constructor may be called more than once.

## Diamond Inheritance

`HybridBorg` creates a diamond-shaped inheritance hierarchy:

```text
             User
            /    \
        Wizard  Archer
            \    /
          HybridBorg
```

Both `Wizard` and `Archer` inherit from `User`, so `User` is a shared ancestor.

Direct constructor calls do not automatically use Python's full cooperative inheritance mechanism. For maintainable code, constructors can use `super()` with carefully designed keyword arguments.

One design for cooperative initialization is:

```python
class User:
    def __init__(self, email, **kwargs):
        super().__init__(**kwargs)
        self.email = email

    def sign_in(self):
        print("User signed in")


class Wizard(User):
    def __init__(self, name, power, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.power = power

    def attack(self):
        print(f"{self.name} attacks with {self.power}")


class Archer(User):
    def __init__(self, name, arrows, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.arrows = arrows

    def run(self):
        print(f"{self.name} is running")

    def attack(self):
        print(f"{self.name} attacks with {self.arrows} arrows")


class HybridBorg(Wizard, Archer):
    def __init__(self, name, power, arrows, email):
        super().__init__(
            name=name,
            power=power,
            arrows=arrows,
            email=email
        )


hybrid = HybridBorg(
    "Hybrid",
    40,
    20,
    "hybrid@example.com"
)
```

The actual call path follows the MRO:

```text
HybridBorg.__init__
-> Wizard.__init__
-> Archer.__init__
-> User.__init__
-> object.__init__
```

This cooperative pattern passes extra arguments through `**kwargs` and lets every class initialize its own data once.

## Method Overlap in Multiple Inheritance

The first matching method in the MRO wins.

In the current example:

```python
class HybridBorg(Wizard, Archer):
    pass
```

- `HybridBorg.attack()` resolves to `Wizard.attack()`
- `HybridBorg.run()` resolves to `Archer.run()`
- `HybridBorg.sign_in()` resolves to `User.sign_in()`

If a method has conflicting behavior, the parent order matters:

```python
class HybridBorg(Archer, Wizard):
    pass
```

This would make `Archer` take precedence for matching methods.

Multiple inheritance should therefore be intentional and documented.

## Real Use Case: Employee Roles

An employee system can combine independent capabilities:

```python
class EmailUser:
    def send_email(self, message):
        print(f"Email sent: {message}")


class CodeReviewer:
    def review_code(self):
        print("Code review completed")


class MeetingFacilitator:
    def run_meeting(self):
        print("Meeting completed")


class TechLead(
    EmailUser,
    CodeReviewer,
    MeetingFacilitator
):
    def __init__(self, name):
        self.name = name
```

Usage:

```python
lead = TechLead("Alice")

lead.send_email("Sprint starts today")
lead.review_code()
lead.run_meeting()
```

`TechLead` is a role that can perform all of these capabilities. This is a possible multiple-inheritance use case, but the classes are easier to maintain when each represents a clear capability.

## Real Use Case: Application Features

A support application may combine independent behaviors:

```python
class LoggerMixin:
    def log(self, message):
        print(f"LOG: {message}")


class ExportMixin:
    def export_csv(self):
        print("CSV exported")


class SupportDashboard(LoggerMixin, ExportMixin):
    pass


dashboard = SupportDashboard()
dashboard.log("Dashboard opened")
dashboard.export_csv()
```

Mixin classes usually:

- provide a small, reusable capability
- do not represent complete standalone objects
- are often named with a `Mixin` suffix
- do not usually add instance construction state

Mixins are often more maintainable than a large set of overlapping base classes.

## Multiple Inheritance Guidelines

Use multiple inheritance only when:

- the child genuinely combines distinct, meaningful capabilities
- method name collisions are understood
- the MRO is predictable
- shared constructors are designed cooperatively
- mixins represent small reusable behaviors

Prefer composition or mixins when:

- one object uses another object as a component
- the relationship is `has-a` rather than `is-a`
- parent classes contain conflicting methods
- constructor relationships become difficult to understand

For a vehicle system:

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

This is a `has-a` relationship, so composition is more appropriate than inheritance.

## Multiple Inheritance Summary

- Multiple inheritance allows one class to inherit from more than one parent.
- `HybridBorg(Wizard, Archer)` combines wizard and archer capabilities.
- `Wizard` first in the MRO means `HybridBorg.attack()` uses `Wizard.attack()`.
- `Archer.run()` is available to `HybridBorg`.
- `User.sign_in()` is available through both parent branches.
- `MRO` determines which parent method Python uses.
- `__mro__` and `mro()` help inspect method lookup order.
- Direct constructor calls are explicit but can initialize shared parents more than once.
- Cooperative `super()` initialization is safer and more maintainable for a diamond hierarchy.
- Mixins are a practical use of multiple inheritance.