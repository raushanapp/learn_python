# Zip in Python
# The zip() function combines elements from multiple iterables (e.g., lists, tuples) into tuples.

my_list1 = [1, 2, 3]
my_list2 = ['a', 'b', 'c']

def combine_lists(list1, list2):
    return list(zip(list1, list2))

# Example usage:
print(combine_lists(my_list1, my_list2))