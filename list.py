# List functions and methods

# Create a list
my_list = [1, 2, 3, 4, 5]

# append() - Add an element to the end of the list
my_list.append(6)
print("Append:", my_list)  # [1, 2, 3, 4, 5, 6]

# extend() - Add multiple elements to the end of the list
my_list.extend([7, 8, 9])
print("Extend:", my_list)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# insert() - Insert an element at a specified position
my_list.insert(0, 0)
print("Insert:", my_list)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# remove() - Remove the first occurrence of a specified element
my_list.remove(0)
print("Remove:", my_list)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# pop() - Remove and return the element at a specified position
popped_element = my_list.pop(0)
print("Pop:", my_list)  # [2, 3, 4, 5, 6, 7, 8, 9]
print("Popped element:", popped_element)  # 1

# index() - Return the index of the first occurrence of a specified element
index = my_list.index(5)
print("Index:", index)  # 3

# count() - Return the number of occurrences of a specified element
count = my_list.count(5)
print("Count:", count)  # 1

# sort() - Sort the list in ascending order
my_list.sort()
print("Sort:", my_list)  # [2, 3, 4, 5, 6, 7, 8, 9]

# reverse() - Reverse the order of the elements
my_list.reverse()
print("Reverse:", my_list)  # [9, 8, 7, 6, 5, 4, 3, 2]

# clear() - Remove all elements from the list
# my_list.clear()
# print("Clear:", my_list)  # []

# copy() - Return a shallow copy of the list
new_list = my_list.copy()
print("Copy:", new_list)  # [9, 8, 7, 6, 5, 4, 3, 2]

# len() - Return the number of elements in the list
length = len(my_list)
print("Length:", length)  # 8

# max() - Return the maximum element in the list
max_element = max(my_list)
print("Max:", max_element)  # 9

# min() - Return the minimum element in the list
min_element = min(my_list)
print("Min:", min_element)  # 2

# sum() - Return the sum of all elements in the list
total = sum(my_list)
print("Sum:", total)  # 44

# any() - Return True if at least one element is True
my_bool_list = [True, False, False]
result = any(my_bool_list)
print("Any:", result)  # True

# all() - Return True if all elements are True
my_bool_list = [True, True, True]
result = all(my_bool_list)
print("All:", result)  # True

# enumerate() - Return an iterator that produces tuples containing the index and value
for index, value in enumerate(my_list):
    print("Enumerate:", index, value)

# zip() - Return an iterator that aggregates elements from multiple lists
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
for pair in zip(list1, list2):
    print("Zip:", pair)
