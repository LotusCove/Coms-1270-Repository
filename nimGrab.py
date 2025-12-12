# Clara Jacobs             10/09/2025

# Making a number game in python that has pvp and pve

import random

print("NIMGRAB Game!")
print()
print("By: Clara Jacobs")
print("[COMS 1270 1]")
print()
quitability = True

while quitability == True:
    choice = input("What would you like to do: [p]lay, [r]ead rules, [q]uit ")
    items = 20
    if choice == "p":
        choice2 = input("What type of gamemode would you wanna play: [f]riends [c]omputer ")
        print()
        if choice2 == "f":
            print("The starting number of items is 20!")
            while items > 0:
                choice3 = int(input("How many items would you like to take: 1-3 "))
                if choice3 == 1:
                    items = items - 1
                elif choice3 == 2:
                    if items > 1: 
                        items = items - 2
                    else: 
                        print("Not enough items left!")
                elif choice3 == 3:
                    if items > 2:
                        items = items - 3
                    else:
                        print("Not enough items left!")
                else:
                    print("That is not an allowed input!")
                    continue
                if items > 0:
                    print()
                    print("The amount of items left is: " + str(items))
                    print()
                if items == 0:
                    print()
                    print("You took the last item, sorry you lose!")
                    print()
        if choice2 == "c":
            print("The starting number of items is 20!")
            while items > 0:
                choice3 = int(input("How many items would you like to take: 1-3 "))
                for i in range(1, 2):
                    if choice3 == 1:
                        items = items - 1
                    elif choice3 == 2:
                        if items > 1: 
                            items = items - 2
                        else: 
                            print("Not enough items left!")
                            break
                    elif choice3 == 3:
                        if items > 2:
                            items = items - 3
                        else:
                            print("Not enough items left!")
                            break
                    elif choice3 != 1 or 2 or 3:
                        print("Not a valid input, try again!")
                        break
                    if items == 0:
                        print()
                        print("You took the last item, sorry you lose!")
                        print()
                        break
                    if items > 0:
                        print()
                        print("Computers turn!")
                        print()
                    if items > 10:
                        randomnum = random.randrange(1, 4)
                        items = items - randomnum
                        print("Computer takes: " + str(randomnum))
                    elif items > 7:
                        items = items - 3
                        print("Computer takes: 3")
                    elif items == 5:
                        items = items - 1
                        print("Computer takes: 1")
                    elif items > 4:
                        items = items - 2
                        print("Computer takes: 2")
                    elif items == 4:
                        items = items - 3
                        print("Computer takes: 3")
                    elif items == 3:
                        items = items - 2
                        print("Computer takes: 2")
                    elif items == 2:
                        items = items - 1
                        print("Computer takes: 1")
                    elif items == 1:
                        items = items - 1
                        print("Computer takes: 1")
                    if items == 0:
                        print("You beat the computer yay!")

                    if items > 0:
                        print()
                        print("The amount of items left is: " + str(items))
                        print()
                


    elif choice == "r":
        print()
        print("Here are the rules!")
        print()
        print("1. You start with 20 items!")
        print()
        print("2. Each player then takes one to 3 items on their turn!")
        print()
        print("3. Once all the items are gone whoever took the last one loses!")
        print()
        print("4. You cannot take more items than are available!")
        print()
    elif choice == "q":
        quitability = False
