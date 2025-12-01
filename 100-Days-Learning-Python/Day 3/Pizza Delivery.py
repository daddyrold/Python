print("----- PIZZAHUT -----")
print("\nSizes of Pizza Avaialable:")
print("Small: ₱120.00")
print("Medium: ₱155.00")
print("Large: ₱200.00")
print("----------------------------")
order = input("Size: ")
if order == "Small" or order == "small":
    price = 120
elif order == "Medium" or order == "medium":
    price = 155
elif order == "Large" or order == "large":
    price = 200
else:
    print("Invalid order.")
print("\nAdd on:")
print("""Extra Cheese: ₱20.00
Pepperoni: ₱25.00
Ham: ₱22.00
Sausage: ₱28.00
Pineapple: ₱30.00""")
print("\n-----------------------------")
add_on = input("Add on: ")
if add_on == "Extra Cheese" or add_on == "extra cheese":
    extra_cheese = 20
    bill = price + extra_cheese
    print("\n-----------------------------")
    print(f"Bill: ₱{bill:.2f}")
elif add_on == "Pepperoni" or add_on == "pepperoni":
    pepperoni = 25
    bill = price + pepperoni
    print("\n-----------------------------")
    print(f"Bill: ₱{bill:.2f}")
elif add_on == "Ham" or add_on == "ham":
    ham = 22
    bill = price + ham
    print("\n-----------------------------")
    print(f"Bill: ₱{bill:.2f}")
elif add_on == "Sausage" or add_on == "sausage":
    sausage = 28
    bill = price + sausage
    print("\n-----------------------------")
    print(f"Bill: ₱{bill:.2f}")
elif add_on == "Pineapple" or add_on == "pineapple":
    sausage = 30
    bill = price + sausage
    print("\n-----------------------------")
    print(f"Bill: ₱{bill:.2f}")
elif add_on == "No" or add_on == "no":
    print("\n-----------------------------")
    bill = price
    print(f"Bill: ₱{price:.2f}")
else:
    print("Invalid order.")
print("\nDrinks: ")
print("""Coca Cola: ₱55
Pepsi: ₱55
Royal: ₱55
Sprite: ₱55
Lemonade: ₱55
Nestea: ₱45
Pineapple Juice: ₱60
Bottled Water: ₱20""")
print("\n-----------------------------")
drinks = input("Drinks: ")
drinks = 0
if drinks == "Coca Cola" or drinks == "coca cola":
    drinks += 55
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "Pepsi" or drinks == "pepsi":
    drinks += 55
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "Royal" or drinks == "Royal":
    drinks += 55
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "Sprite" or drinks == "sprite":
    drinks += 55
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "Lemonade" or drinks == "lemonade":
    drinks += 55
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "Nestea" or drinks == "nestea":
    drinks += 45
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "Pineapple" or drinks == "pineapple":
    drinks += 60
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "Water" or drinks == "water":
    drinks += 20
    total_bill = bill + drinks
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
elif drinks == "No" or drinks == "no":
    total_bill = bill
    print("\n-----------------------------")
    print(f"Total bill: ₱{total_bill:.2f}")
else:
    print("Invalid order.")
print()
print()