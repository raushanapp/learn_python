#  Function in Python
def say_hello():
    print("Hello!")

say_hello()
#  Default Parameter
def say_default_hello(name="World"):
    print(f"Hello, {name}!")
    
say_default_hello()
say_default_hello("Alice")

picture = [
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0],
]
fill="*"
empty=" "

def show_tree():
    for row in picture:
        for pixel in row:
            if pixel:
                print(fill, end="")
            else:
                print(empty, end="")
        print("")
    
show_tree()

# Arugment vs Parameter
# Parameter : -> a variable in the function definition that receives a value when the function is called
def greet(name,emoji):  # 'name' is a parameter
    print(f"Hello, {name}! {emoji}")

# argument : -> the actual value passed to the function parameter
greet("Alice", "😊")  # "Alice" and "😊" are arguments
# postional arguments: arguments that are passed to the function in the same order as the parameters are defined
greet("Alice", "😊")  # "Alice" and "😊" are arguments

# keyword arguments: arguments that are passed to the function by explicitly specifying the parameter name
greet(name="Alice", emoji="😊")  # "Alice" and "😊" are arguments

#  keyword arguments allow you to pass arguments to a function by explicitly specifying the parameter name, regardless of their order in the function definition

def definiton_with_keyword_arguments(name="test", emoji="😊"):
    print(f"Hello, {name}! {emoji}")

# calling the function with only the name argument, emoji will use the default value
definiton_with_keyword_arguments(name="Alice")  # "Alice" and default "😊" are arguments
definiton_with_keyword_arguments(name="Alice", emoji="😎")  # "Alice" and "😎" are arguments

# calling the function with only the emoji argument, name will use the default value
definiton_with_keyword_arguments(emoji="😎")  # default "Alice" and "😎" are arguments

# Return 

def sum1(num1,num2):
    return num1 + num2

total = sum1(3, 5)
print(total)

# Rule for Function Design Principles : Each function should follow these guidelines to ensure clean, maintainable, and reliable code.
#  Function Design Principles
#  Should do one thing really well
#  Should return something
#  Should have a clear and descriptive name
#  Should have minimal side effects
#  Should be easy to test
#  Should have well-defined input and output
#  Should avoid unnecessary complexity
#  Should be consistent in style and conventions
#  Should have appropriate error handling

def add(num1, num2):
    def another_func(n1,n2):
        return n1 + n2
    return another_func(num1,num2)

total1=add(3, 5)
print(total1)
#  if function is not returning  ->>  None

# *args and **kwargs
def super_func(*args, **kwargs):
    print(args)
    print(kwargs)
    total=0
    for item in kwargs.values():
        total += item
    return sum(args) + total

# Rule : params, *args, default parameters, **kwargs
fc= super_func(1,2,3,4,5, num1=15, num2=23)
print(fc)