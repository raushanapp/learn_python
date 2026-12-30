# Object-Oriented Programming (OOP) in Python

Object-Oriented Programming organizes code around **objects**. A class is a blueprint, and an object is a working instance created from that blueprint.

## 1. Classes and Objects

A class is created with the `class` keyword:

```python
class BigObject:
    pass
```

Creating an object is called **instantiation**:

```python
obj1 = BigObject()
obj2 = BigObject()
obj3 = BigObject()
```

`obj1`, `obj2`, and `obj3` are different instances of `BigObject`.

`type()` shows the class of a value:

```python
print(type(obj1))    # <class '__main__.BigObject'>
print(type(None))    # <class 'NoneType'>
print(type(True))    # <class 'bool'>
print(type(5))       # <class 'int'>
print(type(5.5))     # <class 'float'>
print(type("Hello")) # <class 'str'>
print(type([]))      # <class 'list'>
print(type({}))      # <class 'dict'>
print(type(()))      # <class 'tuple'>
```

This demonstrates that every value in Python belongs to a class.

## 2. Attributes and Methods

Attributes store data, while methods define actions that objects can perform.

```python
class PlayerCharacters:
    membership = True

    def __init__(self, name="anonymous", age=0):
        if PlayerCharacters.membership:
            if age > 18:
                self.name = name
                self.age = age

    def run(self, place):
        print(f"{self.name} is running to {place}!")
```

### Class attribute

`membership` belongs to the class and is shared by all instances:

```python
membership = True
```

It can be accessed through the class or an instance:

```python
PlayerCharacters.membership
player1.membership
```

### Instance attributes

`name` and `age` are instance attributes because they belong to a particular object:

```python
self.name = name
self.age = age
```

They are created for the instance by `self`.

### Methods

A method is a function defined inside a class:

```python
def run(self, place):
    print(f"{self.name} is running to {place}!")
```

The first parameter is always `self`. It refers to the current instance.

Call a method with dot notation:

```python
player1.run("the park")
```

Python automatically passes `player1` as `self`, so the method knows which player to use.

## 3. `__init__` Constructor

`__init__` is the constructor method. Python calls it automatically whenever a new instance is created.

```python
player1 = PlayerCharacters("Alice", 25)
```

This calls `__init__("Alice", 25)`, which initializes `player1`.

Default values are used when arguments are omitted:

```python
def __init__(self, name="anonymous", age=0):
```

```python
PlayerCharacters()       # name="anonymous", age=0
PlayerCharacters("Bob")  # name="Bob", age=0
```

## 4. Creating Instances

```python
player1 = PlayerCharacters("Alice", 25)
player2 = PlayerCharacters("Bob", 30)
```

Both objects use the same class, but each object has its own instance data.

```python
print(player1.name)  # Alice
print(player1.age)   # 25

print(player2.name)  # Bob
print(player2.age)   # 30
```

## 5. Class Attributes vs Instance Attributes

| Feature | Class attribute | Instance attribute |
|---|---|---|
| Where it is defined | Directly inside the class | Usually inside `__init__` using `self` |
| Example | `membership = True` | `self.name = name` |
| Shared by all instances | Yes, unless overridden | No |
| Access | `PlayerCharacters.membership` or `self.membership` | `self.name` or `player1.name` |

## 6. Using `self`

`self` means “this instance.” It allows an instance method to access or change the data belonging to that particular object.

```python
self.name = name
print(self.name)
```

The name `self` is a convention. It is not a Python keyword, but using `self` makes the code clear.

## 7. Class-Name and Instance-Name Access

Inside an instance method, class attributes can be accessed using the class name:

```python
if PlayerCharacters.membership:
```

Instance attributes must be accessed using `self`:

```python
print(f"{self.name} is running")
```

`name` is not a class attribute. Therefore, this code from the current file is incorrect:

```python
print(f"{PlayerCharacters.name} is running to {place}!")
```

The correct version uses the instance attribute:

```python
print(f"{self.name} is running to {place}!")
```

## 8. Important Notes About the Current Constructor

The constructor currently assigns `name` and `age` only when both conditions are true:

```python
if PlayerCharacters.membership:
    if age > 18:
        self.name = name
        self.age = age
```

Because of this, an instance whose age is 18 or younger will not receive `name` or `age`. For example:

```python
player3 = PlayerCharacters("Charlie", 15)
print(player3.name)  # AttributeError: name is not defined
```

For a normally working player class, initialize instance attributes regardless of age:

```python
def __init__(self, name="anonymous", age=0):
    self.name = name
    self.age = age
```

Membership can be checked separately when needed:

```python
if PlayerCharacters.membership:
    print(f"{self.name} is a member")
```

This keeps every instance initialized, even for ages 18 and below.

## Summary

- A **class** is a blueprint.
- An **object** or **instance** is a value created from a class.
- `__init__` initializes an instance.
- `self` represents the current instance.
- **Class attributes** belong to the class.
- **Instance attributes** belong to individual objects.
- **Methods** are functions that belong to a class and usually operate on an instance.
- Use dot notation to call methods and access attributes.
- In `PlayerCharacters`, `membership` is a class attribute, while `name` and `age` are intended to be instance attributes.

## 9. Decorators Used for Class Methods

Python decorators change or describe how a method is called. The OOP file uses `@classmethod` and `@staticmethod`.

```python
class ExampleDecoratorClass:
    def __init__(self, age, value):
        self.age = age
        self.value = value
```

This class has two instance attributes:

- `age`
- `value`

An instance method receives `self`, but decorators can change the first received argument.

## 10. `@classmethod`

A `@classmethod` method receives the class as its first parameter. The parameter is commonly named `cls`.

```python
@classmethod
def adding_things(cls, num1, num2):
    return num1 + num2
```

Call it using the class name:

```python
addthings = ExampleDecoratorClass.adding_things(5, 10)
print(addthings)  # 15
```

The class, not an instance, is passed automatically to `adding_things`.

The method name `adding_things` says that it performs a calculation, but it is a class method. `cls` is not used in this method because the result does not depend on class or instance data.

### Creating an Instance in a Class Method

`cls` can be used to create a new instance of the class:

```python
@classmethod
def instance_value(cls, num1, num2):
    return cls("Age :", num1 + num2)
```

Call it like this:

```python
instance_val = ExampleDecoratorClass.instance_value(15, 10)
print(instance_val.value)  # 25
```

The `cls(...)` call creates an `ExampleDecoratorClass` instance with:

- `age = "Age :"`
- `value = 15 + 10`, which is `25`

Using `cls(...)` instead of `ExampleDecoratorClass(...)` allows the method to work correctly with subclasses as well.

## 11. `@staticmethod`

A `@staticmethod` does not receive `self` or `cls` automatically.

```python
@staticmethod
def multiply_things(num1, num2):
    return num1 * num2
```

It is useful when the method does not need class or instance attributes:

```python
multiplied = ExampleDecoratorClass.multiply_things(5, 10)
print(multiplied)  # 50
```

It can also be called through an instance, but it does not receive that instance automatically.

## 12. Comparing Instance, Class, and Static Methods

| Method type | Decorator | First parameter | Used for |
|---|---|---|---|
| Instance method | None | `self` | Accessing or changing one instance |
| Class method | `@classmethod` | `cls` | Working with the class or creating instances |
| Static method | `@staticmethod` | No automatic object parameter | Independent utility operations |

```python
class NameOfClass:
    class_attribute = "value"

    def __init__(self, param1, param2):
        self.param1 = param1
        self.param2 = param2

    def method(self):
        return self.param1 + self.param2

    @classmethod
    def cls_method(cls, param1, param2):
        return cls(param1, param2)

    @staticmethod
    def static_method(param1, param2):
        return param1 + param2
```

### Instance method

```python
def method(self):
    return self.param1 + self.param2
```

An instance method works with `self.param1` and `self.param2`.

### Class method

```python
@classmethod
def cls_method(cls, param1, param2):
    return cls(param1, param2)
```

This class method creates an instance using `cls`.

### Static method

```python
@staticmethod
def static_method(param1, param2):
    return param1 + param2
```

This static method only performs the addition and does not need either `self` or `cls`.

## 13. Returning `self`

The `character` class shows another instance method pattern:

```python
class character:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(
            f"Hello, my name is {self.name} "
            f"and I am {self.age} years old."
        )

    def run(self):
        return self
```

Creating an instance:

```python
character1 = character("Charlie", 20)
```

Calling `run()`:

```python
print(character1.run())
```

returns the same object:

```python
character1.run() is character1  # True
```

The default `print()` representation will show an object such as:

```text
<__main__.character object at 0x...>
```

The exact memory address changes when the program runs.

Returning `self` is useful when a method wants to return the current object. It is also the foundation of **method chaining**, where several methods can be called in sequence:

```python
character1.run().greet()
```

In this example, `run()` returns `character1`, and `greet()` is then called on the same object.

## 14. Summary of the Decorator and `self` Concepts

- `@classmethod` defines a method that receives `cls`.
- A class method can use `cls` to create an instance or access class data.
- `@staticmethod` defines an independent utility method that receives no `cls` or `self`.
- Static methods are useful when neither class nor instance data is needed.
- An instance method receives `self` and operates on one object.
- Returning `self` returns the current instance.
- `cls(...)` creates an instance from a class method and is more subclass-friendly than hardcoding the class name.