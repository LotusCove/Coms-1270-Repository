# Clara Jacobs            12/11/2025

# Making a way to reverse a string in 2 different ways

def reverseIterative(a):
    result = ""
    for i in range(0, len(a)):
        new = a[-i-1]
        result = result + new
    return result

def reverseRecursive(a):
    pass



def main():
    word = input("What word do you want to reverse? ")
    result1 = reverseIterative(word)
    result2 = reverseRecursive(word)
    print(result1)
    print(result2)

if __name__ == "__main__":
    main()