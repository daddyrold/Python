def insertion_sort(arrayList):
    number_array = len(arrayList)
    print(arrayList)

if __name__ == "__main__":
    print("----- INSERTION SORTING -----")
    number_array = int(input("\nEnter number of elements: "))
    arrayList = []
    for i in range(number_array): 
        number_array.append(int(input("\nEnter elements: ")))
    insertion_sort(arrayList)