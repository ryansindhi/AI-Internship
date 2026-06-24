#Password Program

#Hardcoded password
pw = "deutschland"

#initialize attempts
again = 3

#Take inputs
while again > 0:
    attempt = str(input("Enter the password: "))

    
    if attempt == pw:
        print ("Congratulations! Password is correct.")
        break

    else:
        again -= 1
        if again < 1:
            print ("Password incorrect.")
        else:
            print ("Password incorrect. Please try again")
            print (f"You have {again} attempts remaining.")
        

        
