# Clara J             09/28/2025

# Making a calculator with a gambling function for assignment 2 in the class COMS 1270

import random

print("Lucky Calculator!")
print()
print("Created by: Clara Jacobs")
print("[COMS 1270 1]")
print()
print("<------------------------->")
print()
decision1 = input("What type of calculation do you wish to do? (c)alculate, (l)ucky number, (q)uit: ")
if decision1 == "c":
    print()
    print("<------------------------->")
    print()
    decision2 = input("What type of calculation do you wanna do? +, -, *, /, //, %, **: ")
    if decision2 == "+":
        int1 = int(input("What is the first interger: "))
        int2 = int(input("What is the second interger: "))
        answer = int1 + int2
        print("The answer to your calculation is:", str(answer))
    elif decision2 == "-":
        int1 = int(input("What is the first interger: "))
        int2 = int(input("What is the second interger: "))
        answer = int1 - int2
        print("The answer to your calculation is:", str(answer))
    elif decision2 == "*":
        int1 = int(input("What is the first interger: "))
        int2 = int(input("What is the second interger: "))
        answer = int1 * int2
        print("The answer to your calculation is:", str(answer))
    elif decision2 == "/":
        int1 = int(input("What is the first interger: "))
        int2 = int(input("What is the second interger: "))
        if int2 == 0:
            print("The second interger in this calculation cannot be zero, sorry!")
        else:
            answer = int1 / int2
            print("The answer to your calculation is:", str(answer))
    elif decision2 == "//":
        int1 = int(input("What is the first interger: "))
        int2 = int(input("What is the second interger: "))
        if int2 == 0:
            print("The second interger in this calculation cannot be zero, sorry!")
        else:
            answer = int1 // int2
            print("The answer to your calculation is:", str(answer))
    elif decision2 == "%":
        int1 = int(input("What is the first interger: "))
        int2 = int(input("What is the second interger: "))
        if int2 == 0:
            print("The second interger in this calculation cannot be zero, sorry!")
        else:
            answer = int1 % int2
            print("The answer to your calculation is:", str(answer))
    elif decision2 == "**":
        int1 = int(input("What is the first interger: "))
        int2 = int(input("What is the second interger: "))
        answer = int1 ** int2
        print("The answer to your calculation is:", str(answer))
    else:
        print("Please input a proper calculation perameter as listed above!")
elif decision1 == "l":
    print()
    print("Gambling Time!!")
    print()
    int1 = int(input("What is the smallest amount: "))
    int2 = int(input("What is the largest amount: "))
    luckynum = random.randrange(int1, int2 + 1)
    print("Your lucky number this time is:", str(luckynum))
elif decision1 == "q":
    print()
    print("<------------------------->")
    print()
    print("Goooodbyeeeeee!!!!!")
else:
    print("Can you try that again? I did not understand your input.")