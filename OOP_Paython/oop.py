"""This module demonstrates Object-Oriented Programming (OOP)."""

# class
class BigObject:  # A simple class representing a big object
    # code
    
    """
    A simple class representing a big object.
    """

obj1=BigObject() # Creating an instance of BigObject
obj2=BigObject() # Creating an instance of BigObject
obj3=BigObject() # Creating an instance of BigObject

print(type(obj1))
print(type(None))
print(type(True))
print(type(5))
print(type(5.5))
print(type("Hello"))
print(type([]))
print(type({}))
print(type(()))


class PlayerCharacters:
    # Class Object Attributes and Methods
    # this static attribute is shared among all instances of the class
    membership = True # Class attribute indicating membership status for all instances of the class
    
    def __init__(self,name="anonymous",age=0):
        # Initialize the instance attributes only if the class membership is True
        # if(self.membership):
        if(PlayerCharacters.membership):
            if(age > 18):
                self.name = name # attribute for the name of the player or (attributes of the class instance itself)
                self.age = age # attribute for the age of the player or (attributes of the class instance itself)
        
    def run(self,place):
        print(f"{self.name} is running to {place}!")
        
    def shout(self,place):
        # Method to shout while running to a place
        # inside method, we can access class attributes using the class name
        # However, 'name' is an instance attribute, not a class attribute, so this will raise an error
        print(f"{PlayerCharacters.name} is running to {place}!")

player1= PlayerCharacters("Alice", 25) # Creating an instance of PlayerCharacters
player2 = PlayerCharacters("Bob", 30) # Creating an instance of PlayerCharacters

print(player1.name)
print(player1.age)
player1.run("the park")

print(player2.name)
print(player2.age)
player2.run("the gym")

# print(player1)
# print(player2)

# Methods and Attributes

#  decorators
class ExampleDecoratorClass:
    def __init__(self,age,value):
        self.age = age
        self.value = value

    @classmethod
    def adding_things(cls,num1,num2):
        return num1 + num2
    # do care about class attributes
    @classmethod
    def instance_value(cls,num1,num2):
        return cls("Age :",num1 + num2)
    # when we don't need to access the class or instance attributes, we can use a static method
    @staticmethod
    def multiply_things(num1,num2):
        return num1 * num2

addthings= ExampleDecoratorClass.adding_things(5, 10)
print(addthings)

instance_val = ExampleDecoratorClass.instance_value(15, 10)
print(instance_val.value)

multiplied = ExampleDecoratorClass.multiply_things(5, 10)
print(multiplied)

class NameOfClass():
    class_attribute = "value"
    def __init__(self,param1,param2):
        self.param1 = param1
        self.param2 = param2
    
    def method(self):
        # code for the method
        return self.param1 + self.param2
    
    @classmethod
    def cls_method(cls,param1,param2):
        # code for the class method
        return cls(param1,param2)
    
    
    @staticmethod
    def static_method(param1,param2):
        # code for the static method
        return param1 + param2
    
class character:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")
    
    def run(self):
        return self
    
character1 = character("Charlie", 20)
# character1.greet()
print(character1.run())