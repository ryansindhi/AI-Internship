import requests

url = "https://official-joke-api.appspot.com/random_joke"

again = True
while again == True:

    response = requests.get(url)

    joke = response.json()
    print ("")
    print ("-------------------------------")
    print (joke["setup"])
    print (joke["punchline"])
    
    againtxt = input ("Would you like another? [y/n]: ")

    if againtxt.strip().lower() == "y":
        again = True
    else:
        again = False
    
