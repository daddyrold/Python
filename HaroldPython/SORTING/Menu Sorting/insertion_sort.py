import sys

def main():
    arr = []
    while True:
        print("----- INSERTION SORTING -----")
        print()
        print("1. Add Elements")
        print("2. Display Elements")
        print("3. Sort Elements")
        print("4. Exit")
        choice = int(input("Enter your choice (1-4): "))
        match choice:
            case 1:
                add_elements(arr)
            case 2:
                display_elements(arr)
            case 3:
                if len(arr) == 0:
                    print("No elements were added.")
                else:
                    print("Unsorted elements: ", arr)
                    insertion_sort(arr)
            case 4:
                print("\nThank you for using the program.")
                sys.exit()
            case _:
                print("Invalid choice. Please try again.")
        print()

def insertion_sort(arr):
    """
    Insertion sort algorithm that builds a sorted array one element at a time.
    Takes each element and inserts it into its correct position in the sorted portion.
    """
    num_array = len(arr)
    for i in range(1, num_array):
        key = arr[i]  # Element to be inserted
        j = i - 1
        
        print(f"Pass {i}: Inserting {key} into sorted portion")
        
        # Move elements greater than key one position ahead
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            print(f"  Moved {arr[j + 1]} to position {j + 2}")
        
        # Insert key in its correct position
        arr[j + 1] = key
        print(f"Pass {i} Elements: {arr}")
        input("Press any key to continue...")
    
    print("Sorted elements: ", arr)

def add_elements(arr):
    n = int(input("How many elements would you like to add: "))
    for i in range(n):
        element = int(input(f"Enter element {i + 1}: "))
        arr.append(element)
    print("Elements added: ", arr)

def display_elements(arr):
    if len(arr) == 0:
        print("No elements were added.")
    else:
        print("Current elements: ", arr)

if __name__ == "__main__":
    main()

