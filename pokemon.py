
import json

pokemon = {"rayquaza":"Height: 7 meters"
"Weight: 206.5 kilograms"
"Type: DRAGON/FLYING"}

again = True
while again == True:
    poke_name = input("Enter Pokemon Name: ")

    if poke_name in pokemon:
        with open("pokemon.json","w") as file:
            json.dump(pokemon[poke_name], file)
            again = False      
    
    else:
        print ("Try again.")


import csv

with open("pokemon.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print (row)
