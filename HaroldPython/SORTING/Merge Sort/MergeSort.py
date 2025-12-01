def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    midArray = len(arr) // 2
    leftArray = merge_sort(arr[:midArray])
    rightArray = merge_sort(arr[midArray:])
    return merge(leftArray, rightArray)

def merge(leftArray, rightArray):
    sortedArray = []
    i = j = 0
    while i < len(leftArray) and j < len(rightArray):
        if leftArray[i] < rightArray[j]:
            sortedArray.append(leftArray[i])
            i += 1
        else:
            sortedArray.append(rightArray[j])
            j += 1
    sortedArray.extend(leftArray[i:])
    sortedArray.extend(rightArray[j:])
    print(f"Merged: {sortedArray}")
    return sortedArray

if __name__ == "__main__":
    print("----- MERGE SORTING -----")
    n = int(input("\nEnter the number of elements: "))
    arr = []
    for i in range(n):
        arr.append(int(input(f"Enter element {i + 1}: ")))
    print("Unsorted elements: ", arr)
    sorted_arr = merge_sort(arr)
    print("Sorted elements: ", sorted_arr)