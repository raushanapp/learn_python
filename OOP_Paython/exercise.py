# Exercise Cats Everywhere
class Cat:
    def __init__(self,name,age):
        self.name = name
        self.age = age 
    
 
def oldest_cat(*arg):
        return max(arg)
       
cat1 = Cat("Whiskers", 5)
cat2= Cat("Mittens", 7)
cat3 = Cat("Shadow", 3)


print(f'Oldest Cat is {oldest_cat(cat1.age, cat2.age, cat3.age)} years old.')

# Exercise Pets Everywhere

class Pets():
        animals = []
        def __init__(self,animals):
                self.animals = animals
                
        def walk(self):
         for animal in self.animals:
                 print(animal)
                 print(animal.walk())               
class Cat1():
    
        is_lazy = True
        
        def __init__(self,name,age):
                self.name = name 
                self.age = age
                
        def walk(self):
                return f"{self.name} is just walking around"

class Simon(Cat1):
        
        def sing(self,sound):
                return f"{sound}"
class Silly(Cat1):
        def dance(self):
                return f"{self.name} is dancing around"
        
class LazyCat(Cat1):
        def relax(self):
                return f"{self.name} is relaxing around"

my_cats = Pets([Simon("Simon", 4), Silly("Silly", 2), LazyCat("Lazy", 5)])
my_cats.walk()       

# 
class SuperList(list):
        
        def __len__(self):
                return 1000

super_list = SuperList()
print(len(super_list))
super_list.append(5)
print(super_list[0])

print(issubclass(SuperList, list))
print(issubclass(list, object))