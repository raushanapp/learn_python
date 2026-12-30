# Abstraction in Python
# Private attributes in Python are indicated by a leading underscore (_) and are used to hide the internal details of a class.
class PlayerCharacter:
    def __init__(self,name,age):
        self._name = name
        self._age = age

    def run(self):
        print("run")

    def speak(self):
        print(f'my name is {self._name} and I am {self._age} years old.')

player1 = PlayerCharacter("Alice", 25)
# we are trying to change the name and speak attributes directly
# but this is not the correct way to modify these attributes out side the class and 
#  we should use methods within the class to modify these attributes instead
# This demonstrates the concept of abstraction, where the internal details of how the class works are hidden, and we interact with it through its methods.

# player1.name = "!!!"
# player1.speak = "Booo!"

player1.run()
player1.speak()