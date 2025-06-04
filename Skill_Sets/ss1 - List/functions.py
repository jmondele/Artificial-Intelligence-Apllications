# functions.py

def intro():
    print('1. List: mutable, ordered sequence of elements.')
    print('2. Lists are mutable/changeable -- that is, can insert, update, delete.')
    print('3. Create 2 lists - using square brackets.')
    print('4. Backward-engineer the following program.')

def create_and_modify_list1():
    list1 = [1, 'test', 3.14, True]
    print("Print list1:")
    print(list1)

    list1.append('@')
    print("Append '@' to end of list1:")
    print(list1)

    list1.insert(0, 6)
    print("Insert 6 at beginning of list1:")
    print(list1)

    print("Display number of list1 elements:")
    print(len(list1))

    list1.reverse()
    print("Reverse list1:")
    print(list1)

    list1.pop()
    print("Remove last list1 element:")
    print(list1)

    del list1[1]
    print("Delete second element from list1 by index:")
    print(list1)

    if 3.14 in list1:
        list1.remove(3.14)
        print("Delete element from list1 by value (3.14):")
    else:
        print("3.14 not found in list1.")
    print(list1)

    globals()['list1'] = list1  # For use in clear_list1()

def clear_list1():
    list1 = globals().get('list1', [])
    list1.clear()
    print("Delete all elements from list1:")
    print(list1)

def create_and_sort_list2():
    list2 = ['test', 'a', 'new', 'list']
    print("Print list2:")
    print(list2)

    list2.sort()
    print("Sort elements in list2 alphabetically:")
    print(list2)

    list2.sort(reverse=True)
    print("Sort elements in list2 reverse alphabetically:")
    print(list2)
