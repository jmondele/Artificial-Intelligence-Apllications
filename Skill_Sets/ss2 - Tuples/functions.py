# functions.py

def intro():
    print('1. Tuples (Python data structure): immutable (cannot be changed!), ordered sequence of elements.')
    print('2. Tuples are immutable/unchangeable -- that is, cannot insert, update, delete.')
    print('3. Create tuple using parentheses (tuple): tuple = (1, "test", 3.14, True)')
    print('4. Reassign tuple with, and w/o parentheses (), aka tuple "packing".')
    print('5. Use tuple (unpacking), that is, assign values from tuple to sequence of variables.')

def create_and_unpack_tuple():
    my_tuple = (1, 'test', 3.14, True)
    print("Print my_tuple:")
    print(my_tuple)

    elem1, elem2, elem3, elem4 = my_tuple
    print("Print my_tuple unpacking:")
    print(f"elem1 = {elem1}, elem2 = {elem2}, elem3 = {elem3}, elem4 = {elem4}")

    # Store for reuse
    globals()['my_tuple'] = my_tuple

def display_tuple_info():
    my_tuple = globals().get('my_tuple')
    print("Display number of my_tuple elements:")
    print(len(my_tuple))

    print("Print third element in my_tuple:")
    print(my_tuple[2])

    print("Print 'slice' of my_tuple (second and third elements):")
    print(my_tuple[1:3])

def reassign_tuple_parentheses():
    my_tuple = (1, 2, 3, 4)
    print("Reassign my_tuple using parentheses:")
    print("Print reassigned my_tuple:")
    print(my_tuple)
    globals()['my_tuple'] = my_tuple

def reassign_tuple_packing():
    my_tuple = 5, 6, 7, 8
    print("Reassign my_tuple using packing method:")
    print("Print reassigned my_tuple:")
    print(my_tuple)
    globals()['my_tuple'] = my_tuple

def delete_tuple():
    print("Delete the tuple")
    del globals()['my_tuple']
    # print(my_tuple) # Would raise an error
