# Clara J             10/16/25

# Making a palindrome checker for class


import reverseString

def palindromeCheckV1(a):
    b = reverseString.reverseStringV1(a)
    if b == a:
        return "yes"
    else:
        return "hell nah"

def main():
    word = input("May I have a word to check for palindrome: ")
    check = palindromeCheckV1(word)
    print(check)

if __name__ == "__main__":
    main()