# Clara Jacobs             12/3/2025

# Making CandyLand in code, with our own rules and creativity, for assignment 6

import random

def draw():
    result = random.randrange(1,8)
    move = ""
    if result == 1:
        move = "B"
    elif result == 2:
        move = "R"
    elif result == 3:
        move = "Y"
    elif result == 4:
        move = "P"
    elif result == 5:
        move = "G"
    elif result == 6:
        move = "O"
    elif result == 7:
        move = "Bomb"
    if move == "Bomb":
        add = ""
        color = random.randrange(1,7)
        if color == 1:
            add = "B"
        elif color == 2:
            add = "R"
        elif color == 3:
            add = "Y"
        elif color == 4:
            add = "P"
        elif color == 5:
            add = "G"
        elif color == 6:
            add = "O"
        move = move + " " + add
    return move

def setBoard():
    boardLine = ""
    repeatClause = 0
    for i in range(1,51):
        result = random.randrange(1,7)
        if repeatClause != result:
            if result == 1:
                move = "B"
            elif result == 2:
                move = "R"
            elif result == 3:
                move = "Y"
            elif result == 4:
                move = "P"
            elif result == 5:
                move = "G"
            elif result == 6:
                move = "O"
            boardLine = boardLine + move + " "
        else:
            i = i-1
            continue
        repeatClause = result
    return boardLine
def move(a, b, c, d): # A = Board, B = Above Board, C = Player, d = Draw
    place = a.find(c)
    bomb = d.find("Bomb")
    if bomb != -1:
        bombColor = d[5]
        for i in range(place, 0, -1):
            if a[i] == bombColor:
                before = " " * (i-1)
                after = " " * (99 - i)
                b = before + c + after 
    else:
        for i in range(place + 1, 99):
            if a[i] == d:
                before = " " * i
                after = " " * (99 - (i+1))
                b = before + c + after
            if a[i] == 99:
                finish = True
    return b, finish

def turn(a):
    card = draw()
    print()
    print(a + " drew a " + card + "!")
        
        


def playGame():
    while True == True:
        print("Welcome to Candy Realm :3!")
        print()
        print("This was made by: Clara Jacobs")
        print("(COMS 1270 1)")
        print()
        print("/////////////////////////////////////////////////////////////////////////////")
        print("Decisions: P for play, I for instrunctions, and Q for quit ;3")
        print()
        choice1 = input("What is your decision? ")
        yip = True
        while yip == True:
            if choice1 == "P":
                yip = False
            elif choice1 == "I":
                yip  = False
            elif choice1 == "Q":
                yip = False
            else:
                print()
                print("Not a valid choice >:(")
                print()
                choice1 = input("What is your decision? ")
        print()
        print("/////////////////////////////////////////////////////////////////////////////")
        if choice1 == "P":
            board = setBoard()
            print()
            print("Heres this games board: " + board)
            print()
            choice2 = int(input("How many players are human: "))
            yep = True
            while yep == True:
                if choice2 != 1:
                    print()
                    choice2 = int(input("How many players are human: "))
                elif choice2 != 2:
                    print()
                    choice2 = int(input("How many players are human: "))
                elif choice2 != 3:
                    print()
                    choice2 = int(input("How many players are human: "))
                elif choice2 != 4:
                    print()
                    choice2 = int(input("How many players are human: "))
                else:
                    yep = False
            robots = 4 - choice2
            humans = choice2
            finish = False
            player1 = 1
            player2 = 2
            player3 = 3
            player4 = 4
            player1Set = ""
            player2Set = ""
            player3Set = ""
            player4Set = ""
            while finish != True:
                print()
                if player1 < robots:
                    choice3 = input("Player 1 what would you like to do: D for draw, Q for quit")
                    nep = True
                    while nep == True:
                        if choice3 == "D":
                            break
                        elif choice3 == "Q":
                            break
                        else: 
                            print()
                            print("Not a valid choice!")
                            choice3 = input("Player 1 what would you like to do: D for draw, Q for quit")
                    if choice3 == "Q":
                        break
                    if choice3 == "D":
                        drawR = turn(player1)
                        player1Set = move(board, player1Set, player1, drawR)
                        print(player1Set)
                        print(player2Set)
                        print(player3Set)
                        print(player4Set)
                        print(board)
                    yesye = input("Press e to continue......")
                    while yesye != "e":
                        print()
                        print("Not a valid choice")
                        yesye = input("Press e to continue......")
                if player2 < robots:
                    choice3 = input("Player 2 what would you like to do: D for draw, Q for quit")
                    nep = True
                    while nep == True:
                        if choice3 == "D":
                            break
                        elif choice3 == "Q":
                            break
                        else: 
                            print()
                            print("Not a valid choice!")
                            choice3 = input("Player 2 what would you like to do: D for draw, Q for quit")
                    if choice3 == "Q":
                        break
                    if choice3 == "D":
                        drawR = turn(player2)
                        player2Set = move(board, player2Set, player2, drawR)
                        print(player1Set)
                        print(player2Set)
                        print(player3Set)
                        print(player4Set)
                        print(board)
                    yesye = input("Press e to continue......")
                    while yesye != "e":
                        print()
                        print("Not a valid choice")
                        yesye = input("Press e to continue......")
                if player3 < robots:
                    choice3 = input("Player 3 what would you like to do: D for draw, Q for quit")
                    nep = True
                    while nep == True:
                        if choice3 == "D":
                            break
                        elif choice3 == "Q":
                            break
                        else: 
                            print()
                            print("Not a valid choice!")
                            choice3 = input("Player 3 what would you like to do: D for draw, Q for quit")
                    if choice3 == "Q":
                        break
                    if choice3 == "D":
                        drawR = turn(player3)
                        player3Set = move(board, player3Set, player3, drawR)
                        print(player1Set)
                        print(player2Set)
                        print(player3Set)
                        print(player4Set)
                        print(board)
                    yesye = input("Press e to continue......")
                    while yesye != "e":
                        print()
                        print("Not a valid choice")
                        yesye = input("Press e to continue......")
                if player4 < robots:
                    choice3 = input("Player 4 what would you like to do: D for draw, Q for quit")
                    nep = True
                    while nep == True:
                        if choice3 == "D":
                            break
                        elif choice3 == "Q":
                            break
                        else: 
                            print()
                            print("Not a valid choice!")
                            choice3 = input("Player 4 what would you like to do: D for draw, Q for quit")
                    if choice3 == "Q":
                        break
                    if choice3 == "D":
                        drawR = turn(player4)
                        player4Set = move(board, player4Set, player4, drawR)
                        print(player1Set)
                        print(player2Set)
                        print(player3Set)
                        print(player4Set)
                        print(board)
                    yesye = input("Press e to continue......")
                    while yesye != "e":
                        print()
                        print("Not a valid choice")
                        yesye = input("Press e to continue......")
                if player2 < robots:
                    drawR = turn(player2)
                    player2Set = move(board, player2Set, player2, drawR)
                    print(player1Set)
                    print(player2Set)
                    print(player3Set)
                    print(player4Set)
                    print(board)
                    yesye = input("Press e to continue......")
                    while yesye != "e":
                        print()
                        print("Not a valid choice")
                        yesye = input("Press e to continue......")
                if player2 < robots:
                    drawR = turn(player2)
                    player2Set = move(board, player2Set, player2, drawR)
                    print(player1Set)
                    print(player2Set)
                    print(player3Set)
                    print(player4Set)
                    print(board)
                    yesye = input("Press e to continue......")
                    while yesye != "e":
                        print()
                        print("Not a valid choice")
                        yesye = input("Press e to continue......")
                if player4 < robots:
                    drawR = turn(player4)
                    player4Set = move(board, player4Set, player4, drawR)
                    print(player1Set)
                    print(player2Set)
                    print(player3Set)
                    print(player4Set)
                    print(board)
                    yesye = input("Press e to continue......")
                    while yesye != "e":
                        print()
                        print("Not a valid choice")
                        yesye = input("Press e to continue......")
                


                    
                

                            
                        
                
            continue 
        elif choice1 =="I":
            print()
            print("Instrunctions below! :3")
            print()
            print("1. There are always 4 players. No matter what, if you don't have enough humans you will play against computers!")
            print("2. Each turn someone draws a card! There are seven things you can draw! Six colors, and a special bomb card! If you draw the", end = "")
            print("   bomb then you go back to the space of whatever color the bomb card is!")
            print("3. Each time you play the board randomizes!")
            print("4. To move forward draw a card, you then move to the next color of that card!")
            print("5. You win by passing 49 different tiles and getting the color of the last tile!")
            print()
            print("/////////////////////////////////////////////////////////////////////////////")
            print
            continue
        elif choice1 == "Q":
            print()
            print("Thanks for playing! :3")
            break

playGame()



        



        
        

        
