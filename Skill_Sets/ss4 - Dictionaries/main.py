# main.py


print('Program Name: Python Dictionaries Demo')
print('Developer: Jose Mon')
print('Requirements:')
print('1. Demonstrate creation and manipulation of Python dictionaries.')
print('2. Perform operations: initialize, access, update, delete, and iterate through key-value pairs.')
print('3. Display keys, values, data type, and dictionary length.')


from dictionary_functions import *

# Initialize and display dictionary
states = create_initial_dictionary()
print_dictionary(states)

# Print dictionary data structure
print_data_structure(states)

# Print dictionary items
print_items(states)

# Print dictionary items using loop
print_items_loop(states)

# Display keys
display_keys(states)

# Display values
display_values(states)

# Print a value using a key
print_value_by_key(states, "Alaska")

# Print count of items
print_count(states)

# Add new element
add_element(states, "Arizona", "Scottsdale")
print_dictionary(states)

# Update element
update_element(states, "Arizona", "Phoenix")
print_dictionary(states)

# Delete element
delete_element(states, "Arizona")
print_dictionary(states)

# Clear all
clear_dictionary(states)
print(type(states))
