#  Enumerate
#  it's give you index and character
#  enumerate when we need to index
for i, char in enumerate("Hello World!"):
    print(char, i)
# List
for i, number in enumerate([1, 2, 3]):
    print(number, ":", i)
# Tuple
for i, t in enumerate((3, 4, 5, 6)):
    print(t, ":", i)

for i, chara in enumerate(list(range(100))):
    if chara == 50:
        print(f'index {i}, chara {chara}')
