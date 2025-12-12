# Clara Jacobs             10/17/2025

# Making a minmax thing for lab 7 in class


def listcreator():
    inval = ""
    numlist = []
    while inval != "*":
        inval = input("What is one of the numbers: ")
        numlist.append(inval)
    numlist.remove("*")
    return numlist

def findMin(chlist):
    result = chlist[0]
    check = None
    for i in range(0, len(chlist)):
        check = chlist[i]
        if check < result:
            result = check
    return result

def findMax(chlist):
    result = chlist[0]
    check = None
    for i in range(0, len(chlist)):
        check = chlist[i]
        if check > result:
            result = check
    return result


def main():
    a = listcreator()
    for i in range(0, len(a)):
        a[i] = int(a[i])
    min = findMin(a)
    print("The minimum is: " + str(min))
    max = findMax(a)
    print("The maximum is: " + str(max))

if __name__ == "__main__":
    main()