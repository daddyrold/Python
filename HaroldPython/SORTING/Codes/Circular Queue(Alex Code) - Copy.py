import os

max_size = 5
queue_arr = [None] * max_size
rear = -1
front = -1

# Create a function named enqueue
def enqueue(): # Line no. 1
    # Use the front and rear variables as global
    global rear, front # Line no. 2
        # Display "CIRCULAR QUEUE - ENQUEUE"
    print("nCIRCULAR QUEUE - ENQUEUE\n") # Line no. 3
    # Check if (rear + 1) % max_size == front. If it is, disolay "Queue overflow!". If it is not,
    # proceed to line 7
    if (rear + 1) % max_size == front: # Line no. 4
        print("Queue overflow!\n") # Line no. 5
    else: # Line no. 6
        # Input an element then assign it to the variable add_item
        add_item = int(input("\nInput the element for the queue: ") ) # Line no. 7
        # Check if front is equal to -1, if it is, set it to 0
        if front == -1:
            # Line no. 8
            front = 0 # Line no. 9
            # move the position of the rear by using the formula rear = (rear + 1) % max_size
            rear = (rear + 1) % max_size # Line no. 10
            # assign the value of the add_item to the array
            queue_arr[rear] = add_item # Line no. 11
            # Confirm the adding of the item to the array
            print(f"Element {add_item} added to the queue.") # Line no. 12
        # Go back to the main menu
        input("\nPress Enter key to return to the menu ... ") # Line no. 13

# Create a function named dequeue
def dequeue () :
    # Use the front and rear variables as global
    global rear, front
    # Display "CIRCULAR QUEUE - DEQUEUE"
    print("nCIRCULAR QUEUE - DEQUEUE\n")
    # Check if front is equal to -1, if it is, display "Queue underflow".
    if front == -1:
        print("Queue underflow!\n")
        # If it is not, Ask the user if he/she wanted to delete the displayed item. Assign the answer to the variable co
    else:
        confirm = input(f"The item to be deleted is '{queue_arr[front]}'.\nAre you sure you want to delete this item? (Y/N): ")
        # Check if confirm is equal to 'y' or 'Y'.
        if confirm.lower() == 'y':
            # If it is, Confirm the deletion of the item from the array
            print("Element deleted from the queue is:", queue_arr[front])
            # Delete the item from the array by using the formula queue_arr[front] = None
            queue_arr [front] = None
            # Check if front is equal to rear. If it is, set both front and rear to -1.
            if front == rear:
                front = rear = -1
                # If it is not, move the position of front by using the formula front = (front + 1) % max_size
            else:
                front = (front + 1) % max_size #

                # If the answer is no, Confirm that the deletion has been cancelled
                print("Deletion has been cancelled.")
                # Go back to the main menu
            
            input("\nPress Enter key to return to the menu ... ")

# Function to print all elements in the queue
# Create a function named traverse
def traverse(): # Line # 1
    # Display "CIRCULAR QUEUE - TRAVERSE"
    print("\nCIRCULAR QUEUE - TRAVERSE\n") # Line # 1
    # Check if front is equal to -1, if it is, display "Queue is empty". If it is not, proceed to line 6.
    if front == -1: # Line # 3
        print("Queue is empty! \n") # Line # 4
    else: # Line # 5
        print("Queue elements are:", end=" ") # Line # 6
        i = front # Line # 7
        while i != rear: # Line # 8
            print(queue_arr[i], end=" ") # Line # 9
            i = (i + 1) % max_size # Line # 10
            print(queue_arr[i]) # Print the last element (rear) # Line # 11
        input("\nPress Enter key to return to the menu ... ") # Line # 12

# Clear screen utility
def clear_screen():
    os. system('cls' if os.name == 'nt' else 'clear')

# Main function
def main():
    while True:
        clear_screen() # Clear screen at the beginning of each menu display
        # Display the menu for queue operations
        print("\n --- MAIN MENU --- ")
        print("CIRCULAR QUEUE using Array\n")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Traverse")
        print("4. Exit")
        choice = input("Enter Your Choice (1-4): ")
        if choice == '1':
            enqueue ()
        elif choice == '2':
            dequeue ()
        elif choice == '3':
            traverse()
        elif choice == '4':
            print("\nThank you for using me! :) \n")
            return
        else:
            print("Invalid Choice. Please try again.")
        input("\nPress Enter key to return to the menu ... ")

# Run the program
if __name__ == "__main__":
    main()

