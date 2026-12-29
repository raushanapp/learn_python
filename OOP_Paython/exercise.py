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