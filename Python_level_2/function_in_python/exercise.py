# Exercise for functions in Python
def highest_even(li):
    highest = None
    for num in map(int, li):
        if num % 2 == 0:
            if highest is None or num > highest:
                highest = num
    return highest

print(highest_even([1, 2, 3, 4, 5, 6]))  # Output should be 6
print(highest_even([1, 3, 5]))  # Output should be None
print(highest_even([2, 4, 100, 120]))  # Output should be 120

#  populate a list with even numner 

def populate_even(li):
    evens=[]
    for num in li:
        if num % 2 == 0 :
            evens.append(num)
    max_even = max(evens) if evens else None
    return max_even

#  above function can be simplified using max with default value
def populate_even_highest_simplified(li):
    evens = [num for num in li if num % 2 == 0]
    return max(evens, default=None)

def populate_even_highest(li):
    evens=[]
    for num in li:
        if num % 2 == 0 :
            evens.append(num)
    if evens:
        return max(evens)
    return None
   

print(populate_even([1, 2, 3, 4, 8, 20]))  # Output should be 20
print(populate_even([1, 3, 5]))  # Output should be None
print(populate_even([2, 4, 100, 120]))  # Output should be 120

print(populate_even_highest([1, 2, 3, 4, 8, 20]))  # Output should be 20
print(populate_even_highest([1, 3, 5]))  # Output should be None
print(populate_even_highest([2, 4, 100, 120]))  # Output should be 120
print(populate_even_highest_simplified([1, 2, 3, 4, 8, 20]))  # Output should be 20
print(populate_even_highest_simplified([1, 3, 5]))  # Output should be None
print(populate_even_highest_simplified([2, 4, 100, 120]))  # Output should be 120
