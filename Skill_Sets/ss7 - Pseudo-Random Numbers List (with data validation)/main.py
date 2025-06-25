from functions import get_valid_list_size, generate_random_list

def main():
    print("Developer: Jose Mon,IT")
    print("Pseudo-Random Number Lists!\n")
    print("Program Requirements:")
    print("1. Create pseudo-random list of numbers.")
    print("2. Sort pseudo-random list of numbers.")
    print("3. Must perform data and range validation.\n")
    
    print("***Resource(s):***")
    print("Generate pseudo-random numbers: https://docs.python.org/3/library/random.html")
    print("for loop with range() function: https://www.freecodecamp.org/news/python-for-loop-for-i-in-range-example/\n")
    
    size = get_valid_list_size()
    rand_list = generate_random_list(size)
    
    print("\nOriginal pseudo-random number list:", rand_list)
    print("Sorted list (ascending):", sorted(rand_list))
    print("Sorted list (descending):", sorted(rand_list, reverse=True))

if __name__ == "__main__":
    main()
