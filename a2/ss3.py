# ss3


print("Developer: Jose Mon, IT")
set1 = {2, "test", 3.14, True}
print("Print set1 created using curly brackets:")
print("Note: Following values used: 2, 'test', 3.14, True")
print("Note: Value sequence *used* not guaranteed!")
print(set1)  # Output order is not guaranteed

# 2. Print set1 type
print("Print set1 type:")
print(type(set1))  # <class 'set'>

# 3. Create set using set() function with list
set2 = set([2, "test", 3.14, True])
print("Print set2 created using set() function with list:")
print(set2)
print("Print set2 type:")
print(type(set2))  # <class 'set'>

# 4. Create set using set() function with tuple
set3 = set((2, "test", 3.14, True))
print("Print set3 created using set() function with tuple:")
print(set3)
print("Print set3 type:")
print(type(set3))  # <class 'set'>

# 5. Display number of elements in set1
print("Display number of set1 elements:")
print(len(set1))  # 4

# 6. Add element to set using add() method
set1.add(5)
print("Add set element (5) using add() method:")
print(set1)

# 7. Update set1 with new values (duplicates ignored)
print("Display updated set1 elements:")
print("Note: Updated with following values: 1, 2, 3, 4")
print("Note: Sets can ONLY contain unique elements! (Note: True=1, and value 2 already exist!)")
set1.update([1, 2, 3, 4])
print(set1)  # True==1, so no duplicate 1s or 2s

# 8. Discard an element (safe, no error if not found)
set1.discard(4)
print("Discard 4:")
print(set1)

# 9. Check length after discard
print("Length of set1:")
print(len(set1))

# 10. Remove an element (error if not found)
set1.remove('test')
print("Remove 'test':")
print(set1)

# 11. Check length after removal
print("Length of set1:")
print(len(set1))

# 12. Show note about discard vs remove behavior
print("Note: When deleting set element that doesn’t exist, discard() ignores it, but remove() raises KeyError!")

# 13. Display minimum and maximum values
print("Display minimum value (Note: True=1):")
print(min(set1))  # True (acts like 1)
print("Display maximum value:")
print(max(set1))  # Max numeric value

# 14. Display final set elements
print("Display set1 elements:")
print(set1)

# 15. Display sum of values (must be numeric)
print("Display sum of values (*must* be numeric, or able to convert to numeric):")
numeric_set = {2, 3.14, 5, 4}
print(sum(numeric_set))  # 14.14

# 16. Clear the set
set1.clear()
print("Delete all set elements:")
print(set1)

# 17. Check length after clear
print("Length of set1:")
print(len(set1))