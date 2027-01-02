# Lambda Expressions Exercise

# Square 
my_list = [5, 10, 15]


squared_list=list(map(lambda num:num**2, my_list))
print(squared_list)

# list sorting 
sorted_list = sorted(my_list, key=lambda num: num)
print(sorted_list)

a =[(0,2),(4,3),(10,-1),(9,9)]
a.sort(key=lambda x : x[1])
print(a)

a.sort(key=lambda x : x[0])