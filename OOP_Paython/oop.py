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
