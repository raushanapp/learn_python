#  Dunder Methods
# Dunder methods are special methods in Python that start and end with double underscores (__). They allow you to define how objects of your class behave with built-in operations.

class Toy():
    def __init__(self,color,age):
        self.color = color
        self.age = age
        self.my_dict = {
            'name':"Yoyo",
            'has_pets':False
        }
        
    def __str__(self):
        return f'{self.color} toy, {self.age} years old' 
    
    def __len__(self):
        return 5
    def __del__(self):
        print(f'{self.color} toy is being deleted')
    def __call__(self):
        return ("Yes ??")
    def __getitem__(self,i):
        return self.my_dict[i]


action_figure = Toy("red", 5)
print(action_figure.__str__())
# print(str('action_figure'))
print(str(action_figure))
print(len(action_figure))
print(action_figure())
print(action_figure['name'])
print(action_figure['has_pets'])

# del action_figure