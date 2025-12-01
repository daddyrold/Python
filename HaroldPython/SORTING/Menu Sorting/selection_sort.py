import sys

def main():
    arr = []
    while True:
        print("----- SELECTION SORTING -----")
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
                    selection_sort(arr)
            case 4:
                print("\nThank you for using the program.")
                sys.exit()
            case _:
                print("Invalid choice. Please try again.")
        print()

def selection_sort(arr):
    """
    Selection sort algorithm that finds the minimum element
    and places it at the beginning of the unsorted portion.
    """
    num_array = len(arr)
    for i in range(num_array):
        # Find the minimum element in the unsorted portion
        min_index = i
        for j in range(i + 1, num_array):
            if arr[j] < arr[min_index]:
                min_index = j
        
        # Swap the found minimum element with the first element
        if min_index != i:
            original_value = arr[i]
            min_value = arr[min_index]
            arr[i], arr[min_index] = arr[min_index], arr[i]
            print(f"Pass {i + 1}: Swapped {original_value} with {min_value}")
        else:
            print(f"Pass {i + 1}: No swap needed")
        
        print(f"Pass {i + 1} Elements: {arr}")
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

