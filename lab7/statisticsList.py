# Clara J              10/17/2025

# Making a statistics checker for class

import random

def generateInput():
    numlist = []
    empty = 0
    a = random.randrange(200,500)
    b = random.randrange(200,500)
    while b < a:
        a = random.randrange(200,500)
        b = random.randrange(200,500)
    for i in range(a, b):
        empty = random.randint(1, 2000)
        numlist.append(empty)
    return numlist

def findMean(chlist):
    empty = 0
    for i in range(0, len(chlist)):
        empty = empty + chlist[i]
    empty = empty / (len(chlist) - 1)
    return empty


def findMedian(chlist):
    checkabove = 0
    checkbelow = 0
    median = 0
    check = None
    for i in range(0, len(chlist)):
        if i > 0:
            if i < len(chlist) - 1:
                checkabove = chlist[i+1]
            checkbelow = chlist[i-1]
            check = chlist[i]
            if checkbelow < check < checkabove:
                median = check
    return median

def main():
    a = generateInput()
    check = findMean(a)
    check2 = findMedian(a)
    print("The mean is: {0} The median is: {1}".format(check, check2))

if __name__ == "__main__":
    main()