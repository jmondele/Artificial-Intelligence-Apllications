# functions.py

def intro():
    print("Print set1 created using curly brackets:")
    global set1
    set1 = {2, "test", 3.14, True}
    print("Note: Following values used: 2, 'test', 3.14, True")
    print("Note: Value sequence *used* not guaranteed!")
    print(set1)

def create_sets():
    print("Print set1 type:")
    print(type(set1))

    set2 = set([2, "test", 3.14, True])
    print("Print set2 created using set() function with list:")
    print(set2)
    print("Print set2 type:")
    print(type(set2))

    set3 = set((2, "test", 3.14, True))
    print("Print set3 created using set() function with tuple:")
    print(set3)
    print("Print set3 type:")
    print(type(set3))

def inspect_sets():
    print("Display number of set1 elements:")
    print(len(set1))

def modify_set():
    set1.add(5)
    print("Add set element (5) using add() method:")
    print(set1)

    print("Display updated set1 elements:")
    print("Note: Updated with following values: 1, 2, 3, 4")
    print("Note: Sets can ONLY contain unique elements! (Note: True=1, and value 2 already exist!)")
    set1.update([1, 2, 3, 4])
    print(set1)

def delete_set_elements():
    set1.discard(4)
    print("Discard 4:")
    print(set1)

    print("Length of set1:")
    print(len(set1))

    set1.remove('test')
    print("Remove 'test':")
    print(set1)

    print("Length of set1:")
    print(len(set1))

    print("Note: When deleting set element that doesn’t exist, discard() ignores it, but remove() raises KeyError!")

def set_math():
    print("Display minimum value (Note: True=1):")
    print(min(set1))

    print("Display maximum value:")
    print(max(set1))

    print("Display set1 elements:")
    print(set1)

    print("Display sum of values (*must* be numeric, or able to convert to numeric):")
    numeric_set = {2, 3.14, 5, 4}
    print(sum(numeric_set))

def final_operations():
    set1.clear()
    print("Delete all set elements:")
    print(set1)

    print("Length of set1:")
    print(len(set1))
