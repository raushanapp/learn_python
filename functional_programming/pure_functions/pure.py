# Pure functions
# A pure function is a function where the output value is determined only by its input values, without observable side effects.

def add(a, b):
    return a + b


def multiply_by2(li):
    new_list=[]
    for item in li:
        new_list.append(item*2)
    # return print(new_list) this have side effect, so instead we return the new list
    return new_list