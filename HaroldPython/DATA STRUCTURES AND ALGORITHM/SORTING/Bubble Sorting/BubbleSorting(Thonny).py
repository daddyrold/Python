import sys


def main():
    while True:
        arr = []
        n = 0
        print("----- BUBBLE SORTING -----")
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
                    bubble_sort(arr)
            case 4:
                print("\nThank you for using the program.")
                sys.exit()

def bubble_sort(arr):
    num_array = len(arr)
    for i in range(num_array):
        x = 0
        print(f"Pass {i + 1} Elements: {arr[i]} ")
        for j in range(num_array - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                x += 1
                print(f"Elements are: {arr}")
            else:
                print("No Swapping.")
        print(f"Pass {i + 1} Elements: {arr} ")
        input("Press any key to continue...")
        if x == 0:
            print("No more swaps needed. Lists is already sorted.")
            break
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