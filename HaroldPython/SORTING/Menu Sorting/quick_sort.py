import sys

def main():
    arr = []
    while True:
        print("----- QUICK SORTING -----")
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
                    quick_sort(arr, 0, len(arr) - 1)
                    print("Sorted elements: ", arr)
            case 4:
                print("\nThank you for using the program.")
                sys.exit()
            case _:
                print("Invalid choice. Please try again.")
        print()

def quick_sort(arr, low, high):
    """
    Quick sort algorithm that sorts the array in place.
    Uses the partition function to divide and conquer.
    """
    if low < high:
        # Partition the array and get the pivot index
        pivot_index = partition(arr, low, high)
        print(f"Pivot position: {pivot_index}, Current array: {arr}")
        
        # Recursively sort elements before and after partition
        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)

def partition(arr, low, high):
    """
    Partition function that places the pivot element at its correct position.
    Elements smaller than pivot go to the left, larger to the right.
    """
    # Choose the rightmost element as pivot
    pivot = arr[high]
    
    # Index of smaller element (indicates right position of pivot)
    i = low - 1
    
    for j in range(low, high):
        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    # Place pivot in its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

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

