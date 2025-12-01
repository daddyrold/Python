import random
import keyword
# import main
# random_number = random.randint(1, 10)
# print(random_number)
# print(main.name)

# Generate random between 0 - 1 Unsure 
# random_number_1_to_2 = random.random() * 2 # Adding multiplier will expand to its limit (instead of generating 0 - 1 it will generate 1 - 2)
# print(random_number_1_to_2)
# Coin Flip
conflip = random.randint(0, 1)
if conflip == 0:
    print("Heads")
else:
    print("Tails")