import sys
from unittest import case


def main():
    while True:
        print("----- WELCOME SELECTED SORTING MENU -----")
        print()
        print("1. Add elements")
        print("2. Display elements")
        print("3. Selected sorting")
        print("4. Exit")
        choice = input("\nEnter your choice (1-4): ")
        match choice:
            case 1:
                add_elements()
            case 2:
                display_elements()
            case 3:
                selected_sorting()
            case 4:
                sys.exit()
            case _:
                print("\nInvalid choice. Please try again.")
input("Press any key to continue...")

def add_elements():

def display_elements():

def selected_sorting():


if __name__ == "__main__":
    main()
