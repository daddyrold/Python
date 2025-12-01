import os

class BinarySearch:
    def __init__(self):
        self.elements = []
    
    def add_elements(self, date):
        self.elements.append(date)
        self.elements.sort()  # Sort after adding to maintain sorted order for binary search
        print(f"Element {date} added to the list.")
        input("Press any key to return to the menu...")
    
    def binary_search(self, target):
        low = 0
        high = len(self.elements) - 1
        while low <= high:
            mid = (low + high) // 2
            if self.elements[mid] == target:
                return mid
            elif self.elements[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1
    
    def display_search_results(self, target):
        index = self.binary_search(target)
        if index != -1:
            print(f"Element {target} found at index {index}.")
        else:
            print(f"Element {target} not found in the list.")
        input("Press any key to return to the menu...")
    
    def display(self):
        if len(self.elements) == 0:
            print("\nList is empty.")
        else:
            print("\nList elements:", end=" ")
            for i in range(len(self.elements)):
                print(self.elements[i], end=" ")
            print()
        input("Press any key to return to the menu...")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    bs = BinarySearch()
    while True:
        clear_screen()
        print("\n----- Binary Search Menu -----")
        print("\n1. Add element")
        print("2. Search element")
        print("3. Display list")
        print("4. Exit")
        choice = input("\nEnter your choice: ")
        
        if choice == "1":
            try:
                element = int(input("Enter element to add: "))
                bs.add_elements(element)
            except ValueError:
                print("Invalid input. Please enter a number.")
                input("Press any key to return to the menu...")
        elif choice == "2":
            if len(bs.elements) == 0:
                print("\nList is empty. Please add elements first.")
                input("Press any key to return to the menu...")
            else:
                try:
                    target = int(input("Enter element to search: "))
                    bs.display_search_results(target)
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    input("Press any key to return to the menu...")
        elif choice == "3":
            bs.display()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
            input("Press any key to return to the menu...")

if __name__ == "__main__":
    main()