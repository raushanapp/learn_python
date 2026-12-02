# Example of using the walrus operator in Python
# :=
# The walrus operator allows assignment within an expression

a="helloooooooo"
if len(a)>10:
    print(f"too long{len(a)} elements")
    
if((n := len(a)) > 10):
    print(f"too long {n} elements")


while((n := len(a))>1):
    print(n)
    a = a[:-1]