import sys

max_size = 3
rear = -1
front = -1
queue_arr = [None] * max_size

def main():
    while True:
        print("\n===== CIRCULAR QUEUE - ENQUEUE =====")
        print("\n\n1. Enqueue")
        print("2. Dequeue")
        print("3. Traverse")
        print("4. Exit")
        option = input("Select option (1-4): ")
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
                print("Invalid option! Please try again.")

def enqueue():
    global rear, front, queue_arr
    if (rear + 1) % max_size == front:
        print("Queue Overflow!")
        input("Press any key to continue...")
        return
    try:
        add_item = int(input("\nInput the element for the queue: "))
    except:
        print("Invalid input! Please enter an integer.")
    if front == -1:
            front = 0
    rear = (rear + 1) % max_size
    queue_arr[rear] = add_item
    print(f"\nElement {add_item} added to the queue.")
    print(f"Current Queue: {queue_arr}")
    input("\nPress any key to continue...")

def dequeue():
    global rear, front, queue_arr

    if front == -1:
        print("Queue Underflow! No elements to dequeue.")
        input("\nPress any key to continue...")
        return

    removed_item = queue_arr[front]
    queue_arr[front] = None

    if front == rear:
        front = -1
        rear = -1
    else:
        front = (front + 1) % max_size

    print(f"\nElement {removed_item} dequeued from the queue.")
    input("\nPress any key to continue...")

def traverse():
    global queue_arr, front, rear

    if front == -1:
        print("\nQueue is empty.")
        return

    print("\nCurrent Queue Elements:")

    i = front
    while True:
        print(queue_arr[i], end=" ")
        if i == rear:
            break
        i = (i + 1) % max_size
    print()
    
if __name__ == "__main__":
    main()