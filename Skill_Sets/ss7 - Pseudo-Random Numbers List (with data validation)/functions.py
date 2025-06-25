import random

def get_valid_list_size():
    while True:
        try:
            size = int(input("Enter list size: "))
            if 1 <= size <= 10:
                return size
            else:
                print("List size must be between 1 and 10.")
        except ValueError:
            print("Not an int! Try again.")

def generate_random_list(size):
    return [random.randint(1, 10) for _ in range(size)]
