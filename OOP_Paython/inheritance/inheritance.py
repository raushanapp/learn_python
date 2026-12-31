# Inheritance 
# Inheritance allows a class (child class) to inherit attributes and methods from another class (parent class). This promotes code reuse and establishes a relationship between classes.

class User():
    
    def sign_in(self):
        print("User signed in")

class Wizard(User):
    
    def __init__(self,name,power):
        self.name = name 
        self.power = power
        
    def attack(self):
        print(f'{self.name} attacks with {self.power}')

class Archer(User):

    def __init__(self,name,arrows):
        self.name = name
        self.arrows = arrows
    def attack(self):
        print(f'{self.name} attacks with {self.arrows} arrows')


wizard1 = Wizard("Merlin",50)
archer1 = Archer("Robin",30)

wizard1.attack()
archer1.attack()
wizard1.sign_in()
archer1.sign_in()

print(isinstance(wizard1, User))
print(isinstance(archer1, User))
print(isinstance(wizard1, Wizard))
print(isinstance(archer1, Archer))