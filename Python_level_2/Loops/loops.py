# Loops
for item in "Zero to Master":
    print(item)
for list_item in [1, 2, 3, 4, 5]:
    print(list_item, "List")
for set_item in {1, 2, 3, 4, 5}:
    print(set_item, "Sets")
for tuple_item in (1, 2, 3, 4, 5):
    print(tuple_item, "Tuple")
print(tuple_item)

for list_item in [1, 2, 3, 4, 5]:
    for x in ["a", "b", "c"]:
        print(list_item, "--> ", x, "nested loops")

# iterables --> list ,dictionary ,tuple set, string
#  iterated --> one by one check each item in the collection
#  items values and keys it allows us to iterate to the dictionary data structure
user = {
    "name": "Golem",
    "age": 50,
    "can_swim": False
}

for item in user:
    print(item, "--> ", user[item])

for item in user.items():
    key, value = item
    print(key, " key--> value ", value)
#
for k, v in user.items():
    print(k, "k--> v ", v)

for item in user.items():
    print(item, "--> ")

for item in user.values():
    print(item, "--> ")

for item in user.keys():
    print(item, "--> ")
