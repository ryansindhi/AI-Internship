#Pizza Size Selector 


again = True
while again:
    pizza = input("What pizza size would you like? (Small/Medium/Large): ").strip().lower()

    if pizza in ["small", "medium", "large"]:
        print(f"You have chosen a pizza of {pizza} size.")
        again_txt = input("Would you like to add another? (Y/N): ").strip().lower()
        
        if again_txt == "y":
            again = True
        else:
            again = False
    else: 
        print("Please try again.")
        again = True