# Clara Jacobs            10/17/25

# Making a palindrome checker for class

def listcreator():
    inval = ""
    numlist = []
    while inval != "*":
        inval = input("What is one of the words: ")
        numlist.append(inval)
    numlist.remove("*")
    return numlist

def palindromeList(chlist):
    result = ""
    for i in range(1, len(chlist)):
        if chlist[i-1] == chlist[-i]:
            continue
        else:
            result = "No"
            break
    if result != "No":
        result = "Yes"
    return result



def main():
    a = listcreator()
    yon = palindromeList(a)
    print("Is it a palindrome: " + yon)

if __name__ == "__main__":
    main()
