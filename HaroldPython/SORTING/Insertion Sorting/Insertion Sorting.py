def sort(arr):
    n = len(arr)
    print("\n Unsorted list is: ") 
    print(arr)
    for j in range (1, n):
        key = arr[j]
        i = j -1
        print(f"{j}")
        print(f"{key}")
        while i >= 0 and arr[i] > key:
            arr[i + 1] = arr[i]
            i -= 1
        arr[i + 1] = key
        print(f"Pass {j}, Element inserted in proper place: {key}")
        print(arr)
    print("\nSorted list is: ")
    print(arr)
if __name__ == "__main__":
    print("----- INSERTION SORTING -----\n")
    n = int(input("Enter the number of elements: "))
    arr = []
    for i in range(n):
        arr.append(int(input(f"Enter element: {i + 1}: ")))
    sort(arr)
