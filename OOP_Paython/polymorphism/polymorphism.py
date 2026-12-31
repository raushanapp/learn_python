# Polymorphism
# Polymorphism allows objects of different classes to be treated as objects of a common superclass. It is often used to implement methods that can work on objects of different types.

class User():
    def sign_in(self):
        print("User signed in")
    def attack(self):
        print("Do Nothing attacks")


class Wizard(User):
    def __init__(self,name,power):
        self.name = name
        self.power = power
    def attack(self):
        User.attack(self)
        print(f'{self.name} attacks with {self.power}')

class Archer(User):
    def __init__(self,name,arrows):
        self.name = name
        self.arrows = arrows
    def attack(self):
        print(f'{self.name} attacks with {self.arrows} arrows')

def player_attack(player):
    player.attack()

wizard1 = Wizard("Merlin",50)
archer1 = Archer("Robin",30)

for player in [wizard1, archer1]:
    player_attack(player)

player_attack(wizard1)
player_attack(archer1)