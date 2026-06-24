import random

again = True

while again == True:
   
    result1 = random.randint(1,6)
    result2 = random.randint(1,6)
    print ( "Dice 1: ", result1)
    print ( "Dice 2: ", result2)
    print (f"Total:  {result1+result2}\n")

    againtxt = str(input("Would you like to roll again [Y/N]: ")).strip().lower()
    if againtxt == "y":
        again = True
    else:
        again = False

