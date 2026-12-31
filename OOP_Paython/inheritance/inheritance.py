# Inheritance 
# Inheritance allows a class (child class) to inherit attributes and methods from another class (parent class). This promotes code reuse and establishes a relationship between classes.

class User():
    def __init__(self,email):
        self.email = email
    def sign_in(self):
        print("User signed in")

class Wizard(User):
    
    def __init__(self,name,power,email):
        User.__init__(self,email=email)
        self.name = name 
        self.power = power
        
    def attack(self):
        print(f'{self.name} attacks with {self.power}')

class Archer(User):
    def __init__(self,name,arrows,email):
        super().__init__(email=email)
        self.name = name
        self.arrows = arrows
    def attack(self):
        print(f'{self.name} attacks with {self.arrows} arrows')
    def run(self):
        print(f'{self.name} is running')

class HybridBorg(Wizard,Archer):
    
    def __init__(self,name,power,arrows,email):
        Wizard.__init__(self,name=name,power=power,email=email)
        Archer.__init__(self,name=name,arrows=arrows,email=email)
    

hb1=HybridBorg("Hybrid", 40, 20, "hybrid@example.com")
print(hb1.name)
print(hb1.power)
print(hb1.arrows)
hb1.attack()
hb1.run()

wizard1 = Wizard("Merlin",50,"merlin@example.com")
archer1 = Archer("Robin",30,"robin@example.com")

wizard1.attack()
archer1.attack()
wizard1.sign_in()
archer1.sign_in()

print(isinstance(wizard1, User))
print(isinstance(archer1, User))
print(isinstance(wizard1, Wizard))
print(isinstance(archer1, Archer))

# introspection --> when the code running we can examine the type and attributes of objects
print(type(wizard1))
print(dir(wizard1))
print(type(archer1))
print(dir(archer1))
