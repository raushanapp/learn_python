# Encapsulation in Python
class PlayerCharacter:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def run(self):
        print("run")
    def speak(self):
        print(f'my name is {self.name} and I am {self.age} years old.')

player1 = PlayerCharacter("Alice", 25)
player1.run()
player1.speak()