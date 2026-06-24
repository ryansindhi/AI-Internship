#Program to grade students

score = int(input("Enter your score: "))

if score >= 85:
    print ("You got an A grade")

elif 85 > score >= 65:
    print ("You got an B grade")

elif 65 > score >= 35:
    print ("You got an C grade")

elif score < 35:
    print ("You FAILED")

else:
    print ("Your score seems a bit off. Please try again.")