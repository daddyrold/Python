print("----- WELCOME TO ROLLERCOASTER BOOTH TICKET -----")
height = float(input("\nEnter your height: "))
if height >= 120:
    print("\n----- YOU CAN RIDE THE ROLLERCOASTER -----")
    age = int(input("\nEnter your age: "))
    if age < 12:
        price = 5
        print(f"Bill: ₱{price:.2f}")
        print("--------------------------")
        want_photo = input("Do you want to add photo? ")
        if want_photo == "Yes" or want_photo == "yes":
            photo_price = 3
            print(f"Photo: {photo_price:.2f}")
            total_bill = price + photo_price
            print(f"Total Bill: ₱{total_bill:.2f}")
        else:
            print(f"Total Bill: ₱{price:.2f}")
    elif age <= 18:
        price = 7
        print(f"Bill: ₱{price:.2f}")
        print("--------------------------")
        want_photo = input("\nDo you want to add photo? ")
        if want_photo == "Yes" or want_photo == "yes":
            photo_price = 3
            print(f"Photo: {photo_price:.2f}")
            total_bill = price + photo_price
            print("--------------------------")
            print(f"Total Bill: ₱{total_bill}")
        else:
            print("--------------------------")
            print(f"Total Bill: ₱{price}")
    else:
        price = 12
        print(f"Bill: ₱{price:.2f}")
        print("--------------------------")
        want_photo = input("\nDo you want to add photo? ")
        if want_photo == "Yes" or want_photo == "yes":
            photo_price = 3
            print(f"Photo: {photo_price:.2f}")
            total_bill = price + photo_price
            print("--------------------------")
            print(f"Total Bill: ₱{total_bill}")
        else:
            print("--------------------------")
            print(f"Total Bill: ₱{price}")
else:
    print("\n------ YOU CAN'T RIDE THE ROLLERCOASTER -----")