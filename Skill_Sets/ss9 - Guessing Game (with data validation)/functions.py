import random

def get_valid_int(prompt, min_val, max_val):
    while True:
        try:
            val = int(input(prompt))
            if min_val <= val <= max_val:
                return val
            else:
                print(f"Value must be between {min_val} and {max_val}.")
        except ValueError:
            print("Not an int! Try again.")

def get_valid_bounds():
    while True:
        lower = get_valid_int("Enter lower number: ", -1000, 1000)
        upper = get_valid_int("Enter upper number: ", -1000, 1000)
        if lower <= upper:
            return lower, upper
        else:
            print("Lower number must be less than or equal to upper number! Try again!")

def guessing_game(lower, upper):
    target = random.randint(lower, upper)
    tries = 0
    while True:
        guess = get_valid_int("Enter guess: ", lower, upper)
        tries += 1
        if guess < target:
            print("Too low!")
        elif guess > target:
            print("Too high!")
        else:
            print(f"Bingo! Number of tries: {tries}")
            break
