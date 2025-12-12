# Clara Jacobs             10/30/25
#
# Making a thing for lab 7 that puts the a number in a list at the end



def listcreator():
    inval = ""
    numlist = []
    while inval != "*":
        inval = input("What is one of the numbers: ")
        numlist.append(inval)
    numlist.remove("*")
    return numlist



def main():
    pass


if __name__ == "__main__":
    main()