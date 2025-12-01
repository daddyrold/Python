import os

# Defining the maximum size of the deque
max_size = 5
deque_arr = [None] * max_size
rear = -1
front = -1

def insert_rear():
    global rear, front
    if (rear + 1) % max_size == front:
        print("\nDeque overflow!\n")
        print(f"{rear}")
    else:
        add_item = int(input("\nInput the element for the deque at the rear: ") )
        if front == -1:
            front = 0
            rear = (rear + 1) % max_size
            deque_arr[rear] = add_item
            print(f"\nElement {add_item} added at the rear. \n")
        input ("Press Enter key to return to the menu ... ")

# Function to insert an element at the front
def insert_front():
    global rear, front
    if (rear + 1) % max_size == front:
        print("\nDeque overflow! \n")
    else:
        add_item = int(input("\nInput the element for the deque at the front: ") )
        if front == -1: # Inserting the first element
            front = rear = 0
        else:
            front = (front - 1 + max_size) % max_size # Move front backward in a circular way
            deque_arr[front] = add_item
            print(f"\nElement {add_item} added at the front. \n")
        input ("Press Enter key to return to the menu ... ")

# Function to delete an element from the front
def delete_front ():
    global rear, front
    if front == -1:
        print("\nDeque underflow!\n")
    else:
        print("\nElement deleted from the front is:", deque_arr[front])
        if front == rear: # Deque has only one element, reset it
            front = rear = -1
        else:
            front = (front + 1) % max_size
        input ("\nPress Enter key to return to the menu ... ")

# Function to delete an element from the rear
def delete_rear():
    global rear, front
    if front == -1:
        print("\nDeque underflow!\n")
    else:
        print("\nElement deleted from the rear is:", deque_arr[rear])
        if front == rear: # Deque has only one element, reset it
            front = rear = -1
        else:
            rear = (rear - 1 + max_size) % max_size # Move rear backward in a circular way
        input("\nPress Enter key to return to the menu ... ")

# Function to print all elements in the deque
def traverse():
    if front == -1:
        print("nDeque is empty! \n")
    else:
        print("\nDeque elements are:", end=" ")
        i = front
        while i != rear:
            print(deque_arr[i], end=" ")
            i = (i + 1) % max_size
            print(deque_arr[i]) # Print the last element (rear)
        input("\nPress Enter key to return to the menu ... ")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear' )

# Main function
def main():
    while True:
        clear_screen()
        # Display the menu for deque operations
        print("\n --- MAIN MENU --- ")
        print("DEQUE using Array\n")
        print("1. Insert at Rear")
        print("2. Insert at Front")
        print("3. Delete from Rear")
        print("4. Delete from Front")
        print("5. Traverse")
        print("6. Exit")
        choice = input("Enter Your Choice (1-6): ")
        if choice == '1':
            insert_rear()
        elif choice == '2':
            insert_front()
        elif choice == '3':
            delete_rear ()
        elif choice == '4':
            delete_front ()
        elif choice == '5':
            traverse ()
        elif choice == '6':
            print("\nThank you for using me! :) \n")
            return
        else:
            print("Invalid Choice. Please try again.")
            input("\nPress Enter key to return to the menu ... ")

# Run the program
if __name__ == "__main__":
    main()