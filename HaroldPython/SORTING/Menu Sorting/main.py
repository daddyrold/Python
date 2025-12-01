import sys
import bubble_sort
import selection_sort
import insertion_sort
import quick_sort
import merge_sort

def main():
    while True:
        print("----- WELCOME TO THE SORTING MENU -----")
        print("\n1. Bubble Sort")
        print("2. Selection Sort")
        print("3. Insertion Sort")
        print("4. Quick Sort")
        print("5. Merge Sort")
        print("6. Exit")
        choice = int(input("Enter your choice (1-6): "))
        match choice:
            case 1:
                bubble_sort.main()
            case 2:
                selection_sort.main()
            case 3:
                insertion_sort.main()
            case 4:
                quick_sort.main()
            case 5:
                merge_sort.main()
            case 6:
                print("Thank you for using the program.")
                sys.exit()
            case _:
                print("Invalid choice. Please try again.")
        input("Press any key to continue...")