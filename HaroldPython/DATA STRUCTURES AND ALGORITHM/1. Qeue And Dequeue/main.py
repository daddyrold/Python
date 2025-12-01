import sys

max_size = 3
rear = -1
front = -1
qeue_arr = [None] * max_size

def main():
    print("===== MAIN MENU =====")
    print("\n1. Enqeue")
    print("2. Deqeue")
    print("3. Traverse")
    print("4. Exit")
    option = input("Enter option (1-4): ")
    match option:
        case '1':
            enqeue()
        case '2':
            deqeue()
        case '3':
            traverse()
        case '4':
            sys.exit()
        case _:
            print("\nInvalid input! Please try again.")
            main()

def enqeue():
    global rear, front
    if rear == (max_size - 1):
        print("\nQeue overflow.")
    else:
        add_item = int(input("\nInput the element for the qeue: "))
        if front == -1:
            front = 0
        rear += 1
        qeue_arr[rear] = add_item
        print(f"\nElement '{add_item}' has been qeued")
    input("\nPress any key to return to the menu")
    main()

def deqeue():
    global rear, front
    if front == -1 or front > rear:
        print("\nQeue underflow")
    else:
        print(f"\n The item to be deqeue is '{qeue_arr[front]}'.")
        confirm = input("Are you sure you want to delete this item (Y/N): ")
        if confirm.lower() == 'y':
            print("The item is deleted successfully.")
            front += 1
        else:
            print("Deletion has been cancelled")
    input("\nPress any key to return to the menu...")
    main()

def traverse():
    global qeue_arr
    for i in range(len(qeue_arr)):
        print(i)
        i += 1
    input("Press any key to return to the menu...")

def exit():
    sys.exit()

if __name__ == "__main__":
    main()