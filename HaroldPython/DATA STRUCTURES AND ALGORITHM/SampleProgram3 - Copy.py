MAX = 5
deque_arr = [None] * MAX
left = -1
right = -1

# Insert element at the right side
def insert_right():
    global left, right
    added_item = int(input("Input the element for adding in queue: "))
    if (left == 0 and right == MAX - 1) or (left == right + 1):
        print("Queue Overflow")
    elif left == -1:
        left = 0
        right = 0
        deque_arr[right] = added_item
    else:
        if right == MAX - 1:
            right = 0
        else:
            right += 1
        deque_arr[right] = added_item


# Insert element at the left side
def insert_left():
    global left, right
    added_item = int(input("Input the element for adding in queue: "))
    if (left == 0 and right == MAX - 1) or (left == right + 1):
        print("Queue Overflow")
    elif left == -1:
        left = 0
        right = 0
        deque_arr[left] = added_item
    else:
        if left == 0:
            left = MAX - 1
        else:
            left -= 1
        deque_arr[left] = added_item


# Delete element from the left side
def delete_left():
    global left, right
    if left == -1:
        print("Queue Underflow")
    else:
        print("Element deleted from queue is:", deque_arr[left])
        if left == right:
            left = -1
            right = -1
        elif left == MAX - 1:
            left = 0
        else:
            left += 1


# Delete element from the right side
def delete_right():
    global left, right
    if left == -1:
        print("Queue Underflow")
    else:
        print("Element deleted from queue is:", deque_arr[right])
        if left == right:
            left = -1
            right = -1
        elif right == 0:
            right = MAX - 1
        else:
            right -= 1


# Display the deque
def display_queue():
    if left == -1:
        print("Queue is empty")
        return

    print("Queue elements:", end=" ")
    if left <= right:
        for i in range(left, right + 1):
            print(deque_arr[i], end=" ")
    else:
        for i in range(left, MAX):
            print(deque_arr[i], end=" ")
        for i in range(0, right + 1):
            print(deque_arr[i], end=" ")
    print()


# Input-restricted deque (insert only at right)
def input_que():
    while True:
        print("\nMENU OPTIONS FOR INPUT RESTRICTED QUEUE")
        print("[1] Insert at right")
        print("[2] Delete from left")
        print("[3] Delete from right")
        print("[4] Display")
        print("[5] Quit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            insert_right()
        elif choice == 2:
            delete_left()
        elif choice == 3:
            delete_right()
        elif choice == 4:
            display_queue()
        elif choice == 5:
            break
        else:
            print("Wrong choice")


# Output-restricted deque (delete only from left)
def output_que():
    while True:
        print("\nMENU OPTIONS FOR OUTPUT RESTRICTED QUEUE")
        print("[1] Insert at right")
        print("[2] Insert at left")
        print("[3] Delete from left")
        print("[4] Display")
        print("[5] Quit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            insert_right()
        elif choice == 2:
            insert_left()
        elif choice == 3:
            delete_left()
        elif choice == 4:
            display_queue()
        elif choice == 5:
            break
        else:
            print("Wrong choice")


# Main menu
def main():
    while True:
        print("\nMAIN MENU OPTIONS")
        print("[1] Input restricted deque")
        print("[2] Output restricted deque")
        print("[3] Quit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            input_que()
        elif choice == 2:
            output_que()
        elif choice == 3:
            print("Exiting program.")
            break
        else:
            print("Wrong choice")


# Run the main menu
main()
