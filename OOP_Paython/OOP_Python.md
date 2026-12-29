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