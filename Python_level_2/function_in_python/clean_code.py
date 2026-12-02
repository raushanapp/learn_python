# Clean code 
def  is_even(num):
    if num % 2 ==0:
        return True
    else:
        return False
   
def  is_even1(num):
    return num % 2 == 0
                 
print(is_even(4))
print(is_even(5))
print(is_even1(4))
print(is_even1(5))