# while  loop
# while condition:
i = 0
while i < 50:
    print(i)
    i += 1
    # break
else:
    print('End of loop')

#  either jump to condition false or break the loop


i = 0
while i < 50:
    print(i)
    i += 1
    break
else:
    print('End of loop')  # here else not execute when we use break
# when should is use while loop or when should use for loop
my_list = [1, 2, 3, 4]

for item in my_list:
    print(item)
i = 0
while i < len(my_list):
    print(my_list[i])
    i += 1

while True:
    response = input('say something : ')
    if response == 'bye':
        break
#  break , continue, pass
# break keyword work in for loop as well

j = 0
my_list1 = [1, 2, 3, 4]
while j < len(my_list1):
    print(my_list1[j])
    j += 1
    continue

while j < len(my_list1):
    print(my_list1[j], "[ass")
    j += 1
    #  thinking about it
    pass
