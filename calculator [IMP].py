#Calculator


again = True
while again == True:
    print ("Welcome to the Python Calculator. Please refer to the following instructions on how to use this platform.\n Choose the arithmetic operation you would like to do from the list below\n [1] Addition\n [2] Subtraction\n [3] Multiplication\n [4] Division\n [5] Square-Cube\n")

    op = int(input("Enter your choice number: "))

    x = float(input("Enter the first number: "))
    y = float(input("Enter the second number: "))
   
   
    #ADDITION
    if op == 1:
        print (f"{x} + {y} = {x+y}")
        again_txt = input("Would you like to try again (Yes/No): ").strip().lower()

        if again_txt == "yes":
            again = True
        else:
            again = False
    
   
    #SUBTRACTION
    elif op == 2:
        print (f"{x} - {y} = {x-y}")
        again_txt = input("Would you like to try again (Yes/No): ").strip().lower()

        if again_txt == "yes":
            again = True
        else:
            again = False
    
   
    #MULTIPLICATION
    elif op == 3:
        print (f"{x} x {y} = {x*y}")
        again_txt = input("Would you like to try again (Yes/No): ").strip().lower()

        if again_txt == "yes":
            again = True
        else:
            again = False
   
   
    #DIVISION
    elif op == 4:
        print (f"{x} / {y} = {x/y}")
        again_txt = input("Would you like to try again (Yes/No): ").strip().lower()

        if again_txt == "yes":
            again = True
        else:
            again = False
    
   
    #SQUARE&CUBE (CUSTOM ASSIGNMENT)
    elif op == 5:
        print (f"{x} squared = {x**2} and {y} cubed = {y**3}")
        again_txt = input("Would you like to try again (Yes/No): ").strip().lower()

        if again_txt == "yes":
            again = True
        else:
            again = False
    
   
    #THE USER IS DUMB 
    else:
        print ("Please try again")
        again_txt = input("Would you like to try again (Yes/No): ").strip().lower()

        if again_txt == "yes":
            again = True
        else:
            again = False


#END