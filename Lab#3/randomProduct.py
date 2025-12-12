# Clara J             9/19/25            Lab C

# Making a random function that rolls a d6 however many times is needed

import random

def randomProduct(a, b, c):
    start = 1
    for i in range(a):
        randomrange = random.randrange(b, c + 1)
        start = start*randomrange
    return start

def main():
    a = int(input("May I have an interger: "))
    b = int(input("May I have another interger: "))
    c = int(input("May I have a final interger: "))

    answer = randomProduct(a, b, c)

    print("The answer is: " + str(answer))

if __name__ == "__main__":
    main()