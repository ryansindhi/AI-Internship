#Weather Advisor
again = True
while again == True:
    
    currweath = input("Is it raining? (Y/N): ")
    if currweath.strip().lower() == "y":
        print ("Be sure to grab an umbrella!")
    elif currweath.strip().lower() == "n":
        print ("Enjoy the Sunshine!")
    else:
        print ("I didn't quite catch that. Could you please try again?")    
