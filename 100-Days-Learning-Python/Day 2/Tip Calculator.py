print("----- WELCOME TO TIP CALCULATOR -----")
print()
bill = float(input("Bill: ₱"))
tip = int(input("Tip: ₱"))
people = int(input("How many people to split the bill: "))
tip_percent = tip / 100
bill_percent = (bill * tip_percent) + bill
total_bill = bill_percent / people
print()
print("----------- TOTAL  BILL -----------")
print(f"\nEach person should pay: ₱{total_bill:.2f}")