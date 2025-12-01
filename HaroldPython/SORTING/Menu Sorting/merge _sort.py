import sys

def main():
    arr = []
    while True:
        print("----- MERGE SORTING -----")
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
                    merge_sort(arr, 0, len(arr) - 1)
                    print("Sorted elements: ", arr)
            case 4:
                print("\nThank you for using the program.")
                sys.exit()
            case _:
                print("Invalid choice. Please try again.")
        print()

def merge_sort(arr, left, right):
    """
    Merge sort algorithm that divides the array into halves,
    recursively sorts them, and then merges them back together.
    """
    if left < right:
        # Find the middle point
        mid = (left + right) // 2
        
        print(f"Dividing: {arr[left:right+1]} into {arr[left:mid+1]} and {arr[mid+1:right+1]}")
        
        # Recursively sort first and second halves
        merge_sort(arr, left, mid)
        merge_sort(arr, mid + 1, right)
        
        # Merge the sorted halves
        merge(arr, left, mid, right)
        print(f"Merged: {arr[left:right+1]}")
        input("Press any key to continue...")

def merge(arr, left, mid, right):
    """
    Merge function that combines two sorted subarrays.
    """
    # Create temporary arrays for left and right subarrays
    n1 = mid - left + 1
    n2 = right - mid
    
    left_arr = [0] * n1
    right_arr = [0] * n2
    
    # Copy data to temporary arrays
    for i in range(n1):
        left_arr[i] = arr[left + i]
    for j in range(n2):
        right_arr[j] = arr[mid + 1 + j]
    
    # Merge the temporary arrays back into arr[left..right]
    i = 0  # Initial index of first subarray
    j = 0  # Initial index of second subarray
    k = left  # Initial index of merged subarray
    
    while i < n1 and j < n2:
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
    
    # Copy remaining elements of left_arr[], if any
    while i < n1:
        arr[k] = left_arr[i]
        i += 1
        k += 1
    
    # Copy remaining elements of right_arr[], if any
    while j < n2:
        arr[k] = right_arr[j]
        j += 1
        k += 1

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

