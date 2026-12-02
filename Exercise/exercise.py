#  input("jayjay")
#  input("secret")

# print('{username}, your password {*******} is {6} letters long')

# print("*" * 10)


# username = input('what is your name?')
# password = input('what is your password?')
# password_lenght = len(password)
# hidden_password = "*" * password_lenght
#
# print(f'{username}, your passowrd {hidden_password}  is {password_lenght} characters long')

#  Gaming company
is_magician = True
is_expert = False

#  check if magician and expert : "you are a master magician"
#  chek if magician but not expert : "At least you're getting there"
#  if you're not a magician : "You need magic powers

if is_magician and is_expert:
    print('you are a master magician')
elif is_magician and not is_expert:
    print('At least you are getting there')
elif not is_magician:
    print('You need magic powers')

# Build a simple counter

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

counter = 0
for item in my_list:
    counter = counter + item
print(counter)

# Exercise !

picture = [
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0],
]

#  iterate over
for item in picture:
    for index in range(len(item)):
        if item[index] == 1:
            print("*")
        else:
            print(" ")

# put_picture = []
#
# for i, item in enumerate(picture):
#     for j, items in enumerate(item):
#         if items == 1:
#             put_picture.append("*")
#         else:
#             put_picture.append("!")
#
#     print('')
# print(put_picture)
# clean 
# Readability 
# predicatability
# Consistency
# DRY - Don't Repeat Yourself

for row in picture:
    for pixel in row:
        if pixel == 1:
            print("*", end="")
        else:
            print(" ", end="")

    print('') # need  a new line after each row
    

# clean code principles applied

fill="*"
empty=""

for row in picture:
    for pixel in row:
        if (pixel):
            print(fill, end="")
        else:
            print(empty, end="")

    print('') # need  a new line after each row


# Check for duplicate in list
some_list =[ 'a', 'b', 'c', 'a',"m","b",'n','n']
dublicate =[]

for value in some_list:
    if some_list.count(value) > 1 :
        if value not in dublicate:
            dublicate.append(value)

# dublicate = list(set(dublicate))
print(dublicate)
# Check Drive Age 

def check_driver_age(age=18):
    if int(age) <18:
      return  print("You are too young to drive")
    elif int(age) == 18:
       return   print("Congratulations on your first year of driving. Enjoy the ride!")
    elif int(age) > 18:
       return print("Powering On. Enjoy the ride!")

check_driver_age(17)
check_driver_age(18)
check_driver_age(20)