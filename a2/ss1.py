# ss1
print("Python Lists Program")
print("Developer: Jose Mon, IT")

print('1. List:mutable, ordered sequence of elements.')
print('2. List are mutable/changeable -- that is,can insert,update,delete.')
print('3. Create 2 lists - using square brackets.')
print('4. Backward-engineer the following program.')

# Create the first list
list1 = [1, 'test', 3.14, True]
print("Print list1:")
print(list1)

# Append '@' character to end of list1
list1.append('@')
print("Append '@' to end of list1:")
print(list1)


# Insert number 6 at beginning of list1
list1.insert(0, 6)
print("Insert 6 at beginning of list1:")
print(list1)

# Display number of list1 elements
print("Display number of list1 elements:")
print(len(list1))
# Reverse list1

list1.reverse()
print("Reverse list1:")
print(list1)
# Remove last list1 element
list1.pop()
print("Remove last list1 element:")
print(list1)
# Delete second element from list1 by index (index 1 = 2nd element)
del list1[1]

print("Delete second element from list1 by index:")
print(list1)

# Delete element from list1 by value (3.14)
list1.remove(3.14)
print("Delete element from list1 by value (3.14):")
print(list1)

# Delete all elements from list1
list1.clear()
print("Delete all elements from list1:")
print(list1)

# Create second list
list2 = ['test', 'a', 'new', 'list']
print("Print list2:")
print(list2)

# Sort elements in list2 alphabetically
list2.sort()
print("Sort elements in list2 alphabetically:")
print(list2)
# Sort elements in list2 reverse alphabetically
list2.sort(reverse=True)
print("Sort elements in list2 reverse alphabetically:")
print(list2)