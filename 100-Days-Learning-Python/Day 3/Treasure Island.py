print("----- WELCOME TO TREASURE ISLAND -----")
print()
print()
print("Your mission is to find the treasure.")
print()
option_One = input("""You're at a cross road. Where you want to go?
    \"Left\" or \"Right\": """)
if option_One == "Right":
    print("You fell into a hole. Game Over.")
elif option_One == "Left":
    print("You've come to a lake. There is an island in the middle of the lake.")
    option_Two = input("""Type \"wait\" to wait for a boat. Type \"swim\" to swim across.""")
    if option_Two == "wait":
        print(input("""You arrived at the island unharmed. There is a house with 3 doors.
                    One red, One Yellow and One Blue. Which colour do you choose."""))
        if option_Two == "red":
            print("It's a room full of fire. Game Over")
        elif option_Two == "yellow":
            print("You found the treasure. You Win!")
        else:
            print("You enter a room of beasts. Game Over!")
    elif option_Two == "swim":
        print("You got attacked by an angry trout. Game Over.")
    else:
        print("Invalid option.")
else:
    print("Invalid option.")