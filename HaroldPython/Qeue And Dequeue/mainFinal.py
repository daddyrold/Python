import sys

max_size = 3
rear = -1
front = -1
queue_arr = [None] * max_size

def main():
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Traverse")
        print("4. Exit")
        option = input("Enter option (1-4): ")

        match option:
            case '1':
                enqueue()
            case '2':
                dequeue()
            case '3':
                traverse()
            case '4':
                sys.exit()
            case _:
                print("\nInvalid input! Please try again.")

def enqueue():
    global rear, front
    if rear == (max_size - 1):
        print("\nQueue overflow.")
    else:
        try:
            add_item = int(input("\nInput the element for the queue: "))
            if front == -1:
                front = 0
            rear += 1
            queue_arr[rear] = add_item
            print(f"\nElement '{add_item}' has been queued.")
        except ValueError:
            print("\nInvalid input. Please enter a number.")
    print(f"{queue_arr}")
    input("\nPress Enter to return to the menu...")

def dequeue():
    global rear, front
    if front == -1 or front > rear:
        print("\nQueue underflow.")
    else:
        print(f"\nThe item to be dequeued is '{queue_arr[front]}'.")
        confirm = input("Are you sure you want to delete this item (Y/N): ")
        if confirm.lower() == 'y':
            print("The item is deleted successfully.")
            front += 1
            # Reset if queue becomes empty
            if front > rear:
                front = rear = -1
        else:
            print("Deletion has been cancelled.")
    print(f"\n{queue_arr}")
    input("\nPress Enter to return to the menu...")

def traverse():
    global queue_arr, front, rear
    if front == -1:
        print("\nQueue is empty.")
    else:
        print("\nCurrent queue elements:")
        for i in range(front, rear + 1):
            print(f"Elements in: [{i}] = {queue_arr[i]}")
    input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()
