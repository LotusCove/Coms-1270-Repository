# Clara Jacobs            11/20/2025

# Making a rock paper scissors game to be tested on

import random

def generateComputerMove():
    computerMove = random.randrange(1,3)
    move = ""
    if computerMove == 1:
        move = "scissors"
    elif computerMove == 2:
        move = "paper"
    elif computerMove == 3:
        move = "rock"
    return move

def determineWinner(a, b):
    winner = ""
    if a == "scissors" and b == "paper":
        winner = "scissors"
    elif a == "paper" and b == "rock":
        winner = "paper"
    elif a == "rock" and b == "scissors":
        winner = "rock"
    elif a == "paper" and b == "scissors":
        winner = "scissors"
    elif a == "rock" and b == "paper":
        winner = "paper"
    elif a =="scissors" and b == "rock":
        winner = winner = "rock"
    elif a == "scissors" and b == "scissors":
        winner = "draw"
    elif a == "paper" and b =="paper":
        winner = "draw"
    elif a == "rock" and b == "rock":
        winner = "draw"
    return winner

def playRound(a):
    b = generateComputerMove()
    decision = determineWinner(a,b)
    winner = ""
    if decision == "paper" and a == "paper":
        winner = "Player Wins!"
    elif decision == "scissors" and a == "scissors":
        winner = "Players Wins!"
    elif decision == "rock" and a == "rock":
        winner = "Player Wins!"
    elif decision == "draw":
        winner = "It's a Draw!"
    else:
        winner = "Computer Wins!"
    return winner

def main():
    chooser = True
    while chooser == True:
        rounds = int(input("How many rounds do you want to play: "))
        if rounds % 2 == 0:
            print("It needs to be an odd number!")
        else:
            chooser = False
    playerScore = 0
    computerScore = 0
    for i in range(1, rounds+1):
        decision = input("What move would you like to do? rock, paper, or scissors! ")
        chooser = True
        while chooser == True:
            if decision == "rock":
                chooser = False
            elif decision == "paper":
                chooser = False
            elif decision == "scissors":
                chooser = False
            else:
                print("Invalid Choice!")
                decision = input("What move would you like to do? rock, paper, or scissors! ")
        print("Round " + str(i))
        result = playRound(decision)
        if result == "It's a Draw!":
            print(result)
            playerScore = playerScore + 1
            computerScore = computerScore + 1
        elif result == "Computer Wins!":
            print(result)
            computerScore = computerScore + 1
        elif result == "Player Wins!":
            print(result)
            playerScore = playerScore + 1
        if playerScore == (rounds // 2) + 1:
            print("You beat the computer!")
            break
        elif computerScore == (rounds // 2) + 1:
            print("The Computer beat you! Sorry!")
            break
        


if __name__ == "__main__":
    main()