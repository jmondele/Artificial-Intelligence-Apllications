import os
from functions import list_dir, move_up, move_down, count_files, total_size, search_files

def display_menu():
    print("\nMENU:")
    print("1 List")
    print("2 Up")
    print("3 Down")
    print("4 Count")
    print("5 Size")
    print("6 Search")
    print("7 Quit")

def main():
    current_dir = os.getcwd()
    print("Developer: Jose Mon,IT")
    print("Program provides file system navigation and information.")
    print(f"\nCurrent working directory:\n{current_dir}")

    while True:
        display_menu()
        try:
            command = int(input("\nEnter command: "))
        except ValueError:
            print("Invalid input. Enter a number.")
            continue

        if command == 1:
            list_dir(current_dir)
        elif command == 2:
            current_dir = move_up(current_dir)
        elif command == 3:
            current_dir = move_down(current_dir)
        elif command == 4:
            count_files(current_dir)
        elif command == 5:
            total_size(current_dir)
        elif command == 6:
            search_files(current_dir)
        elif command == 7:
            print("\nStopping program!")
            break
        else:
            print("Invalid command. Choose between 1 and 7.")

if __name__ == "__main__":
    main()
