from functions import get_valid_bounds, guessing_game

def main():
    print("Developer: Jose Mon,IT")
    print("Guessing Game!\n")
    print("Program Requirements:")
    print("1. Create guessing game based upon pseudo-random numbers.")
    print("2. Must perform data and range validation.\n")
    
    print("***Resource(s):***")
    print("Generate pseudo-random numbers: https://docs.python.org/3/library/random.html\n")
    
    lower, upper = get_valid_bounds()
    guessing_game(lower, upper)

if __name__ == "__main__":
    main()
