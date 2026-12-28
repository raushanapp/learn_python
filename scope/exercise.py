# Exercise on variable scope in Python
# Scope - What variables do i have access to ? 

total=0
def count(total):
    # global total
    total +=1
    return total 

# count()
# count()
# print(count())

print(count(count(count(total))))

#  doing like this we called dependcies injections because we are injecting the global variable into the function scope
# Non-local 

def outer():
    x = "local"
    def inner():
        # nonlocal x if i comment this line then x inside inner will be local to inner function
        x = "nonlocal"
        print("Inner :",x)
    inner()
    print("Outer :",x)
    
outer()