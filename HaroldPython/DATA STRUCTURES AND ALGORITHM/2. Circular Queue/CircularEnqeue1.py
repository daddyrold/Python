import sys

max_size = 3
rear = -1
front = -1
queue_arr = [None] * max_size

def main():
    while True:
        print("\n===== CIRCULAR QUEUE MENU =====")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Traverse (Display Queue)")
        print("4. Exit")
        try:
            option = int(input("Select option (1-4): "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if option == 1:
            enqueue()
        elif option == 2:
            dequeue()
        elif option == 3:
            traverse()
        elif option == 4:
            exit_program()
        else:
            print("Invalid option! Please try again.")

def enqueue():
    global rear, front, queue_arr

    if (rear + 1) % max_size == front:
        print("Queue Overflow! Cannot insert new element.")
        return

    try:
        add_item = int(input("\nEnter the element to enqueue: "))
    except ValueError:
        print("Invalid input! Please enter an integer.")
        return

    if front == -1:
        front = 0

    rear = (rear + 1) % max_size
    queue_arr[rear] = add_item
    print(f"\n✅ Element {add_item} added to the queue.")
    traverse()

def dequeue():
    global rear, front, queue_arr

    if front == -1:
        print("Queue Underflow! No elements to dequeue.")
        return

    removed_item = queue_arr[front]
    queue_arr[front] = None


    if front == rear:
        front = -1
        rear = -1
    else:
        front = (front + 1) % max_size

    print(f"\nElement {removed_item} dequeued from the queue.")
    traverse()

def traverse():
    global queue_arr, front, rear

    if front == -1:
        print("\nQueue is empty.")
        return

    print("\n📜 Current Queue Elements:")
    i = front
    while True:
        print(queue_arr[i], end=" ")
        if i == rear:
            break
        i = (i + 1) % max_size
    print()

def exit_program():
    print("\nExiting the program. Goodbye!")
    sys.exit()

if __name__ == "__main__":
    main()
