# dictionary_functions.py

"""
Program Name: Python Dictionaries Demo
Developer: Jose Mon
Requirements:
- Provide functions for dictionary operations:
  Create, read, update, delete, count, and display keys/values.
"""

def create_initial_dictionary():
    return {
        'Alaska': 'Juneau',
        'Texas': 'Austin',
        'California': 'Sacramento',
        'Montana': 'Helena',
        'New Mexico': 'Santa Fe'
    }

def print_dictionary(d):
    print(d)

def print_data_structure(d):
    print(type(d))

def print_items(d):
    print(d.items())

def print_items_loop(d):
    for key, value in d.items():
        print(f"key:{key}, value:{value}")

def display_keys(d):
    print(d.keys())

def display_values(d):
    print(d.values())

def print_value_by_key(d, key):
    print(d[key])

def print_count(d):
    print(len(d))

def add_element(d, key, value):
    d[key] = value

def update_element(d, key, value):
    d[key] = value

def delete_element(d, key):
    if key in d:
        del d[key]

def clear_dictionary(d):
    d.clear()
