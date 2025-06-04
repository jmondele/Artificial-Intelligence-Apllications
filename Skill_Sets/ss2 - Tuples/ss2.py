# ss2

print("Python Tuples Program")

print("Developer: Jose Mon, IT")

print('1. Tuples (Python data structure): immutable (cannot be changed!), ordered sequence of elemen')
print('2.Tuples are immutable/unchangeable--that is, cannot insert, update, delete.')
print('3. Create tuple using parentheses (tuple): tuple = (include below list elements here...)')
print('4. Reassign tuple with, and w/o parentheses (), aka tuple "packing.')
print('4. Use tuple (unpacking), that is, assign values from tuple to sequence of variables: elem1, elem2, elem3, elem4 = my_tuple')

# Create a tuple
my_tuple = (1, 'test', 3.14, True)
print("Print my_tuple:")
print( my_tuple)
# Unpack the tuple

elem1, elem2, elem3, elem4 = my_tuple
print("Print my_tuple unpacking:")
print("elem1 =", elem1, ", elem2 =", elem2, ", elem3 =", elem3, ", elem4 =", elem4)

# Display number of tuple elements
print("Display number of my_tuple elements:")
print( len(my_tuple))
# Print third element in the tuple
print("Print third element in my_tuple:")
print(my_tuple[2])
# Print slice of my_tuple (second and third elements)
print("Print 'slice' of my_tuple (second and third elements):")
print (my_tuple[1:3])
# Reassign the tuple using parentheses
my_tuple = (1, 2, 3, 4)
print("Reassign my_tuple using parentheses:")
print("Print reassigned my_tuple:")
print( my_tuple)
# Reassign the tuple using "packing" method (no parentheses)
my_tuple = 5, 6, 7, 8
print("Reassign my_tuple using packing method:")
print("Print reassigned my_tuple:")
print( my_tuple)

print(" Delete the tuple")
del my_tuple

# This line would raise an error if uncommented, because my_tuple no longer exists
# print(my_tuple)
