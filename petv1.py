#VIRTUAL PET

import time
import random

#COLORS
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
RESET = '\033[0m'


name = input("What is your pet's name? ")

happiness = 5
hunger = 5
energy = 5

again = True
while again == True:
    
    act = input(f"\nWhat would you like to do?\n[1] Feed {name}\n[2] Play with {name}\n[3] Let {name} sleep \n[4] Display {name}'s Stats \n[5] Exit \nEnter your choice : ")

    #FEED PET
    if act == "1":
        hunger -= 2
        energy += 2

        if hunger<0:
            hunger = 0
        if hunger>10:
            hunger = 10
        if energy<0:
            energy = 0
        if energy>10:
            energy = 10
        if happiness<0:
            happiness= 0
        if happiness>10:
            happiness = 10

        print (f"\n{GREEN}Hunger: {hunger}{RESET}")
        print (f"{GREEN}Energy: {energy}{RESET}")

        print (f"{name} is now fed. {name} feels energized.")
    
        
    
    
    #PLAY WITH PET
    if act == "2":
        happiness += 2
        hunger += 1
        energy -= 2

        if hunger<0:
            hunger = 0
        if hunger>10:
            hunger = 10
        if energy<0:
            energy = 0
        if energy>10:
            energy = 10
        if happiness<0:
            happiness= 0
        if happiness>10:
            happiness = 10

        print (f"\n{GREEN}Happiness: {happiness}{RESET}")
        print (f"{RED}Hunger: {hunger}{RESET}")
        print (f"{RED}Energy: {energy}{RESET}")

        print (f"{name} is feeling happier! {name} had fun playing with you.")

 
    #LET PET REST
    if act == "3":
        hunger += 1
        energy += random.randint(2,4)

        if hunger<0:
            hunger = 0
        if hunger>10:
            hunger = 10
        if energy<0:
            energy = 0
        if energy>10:
            energy = 10
        if happiness<0:
            happiness= 0
        if happiness>10:
            happiness = 10

        print (f"{GREEN}Energy: {energy}{RESET}")
        print (f"{RED}Hunger: {hunger}{RESET}")
     
        print (f"{name} took rest. {name} feels energized.")




    #ASSIST USER
    if hunger>=8:
        print (f"{YELLOW}ATTENTION! {name} is getting very hungry. Please feed {name}.{RESET}")
    if happiness<=2:
        print (f"{YELLOW}ATTENTION! {name} is feeling sad. Please play with {name}.{RESET}")
    if energy<=2:
        print (f"{YELLOW}ATTENTION! {name} is getting very tired. Please let {name} take rest.{RESET}")




    #DISPLAY STATS
    if act == "4":
        print (f"Hunger: {hunger}")
        print (f"Happiness: {happiness}")
        print (f"Energy: {energy}")


    
    
    #EXIT
    if act == "5":
        happiness -= 2

        if hunger<0:
            hunger = 0
        if hunger>10:
            hunger = 10
        if energy<0:
            energy = 0
        if energy>10:
            energy = 10
        if happiness<0:
            happiness= 0
        if happiness>10:
            happiness = 10

        
        print (f"\n{RED}Happiness: {happiness}{RESET}")
        
        print (f"{name} is sad that you are leaving.")
        print ("GOODBYE!")

        break