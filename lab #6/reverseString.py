#Clara J           10/16/25

# Making a program that uses the reverse command to make a reversed string for class

def reverseStringV1(a):
    a = a[::-1]
    return a

def reverseStringV2(b):
    c = ""
    for char in reversed(b):
        c = c + char
    return c
    
def reverseStringV3(d):
    e = ""
    for i in range(1, len(d) +1):
        e = e + d[-i]
    return e

def reverseStringV4(f):
    g = "" 
    minus = len(f) - 1
    for char in f:
        g = g + f[minus]
        minus = minus - 1
    return g

def reverseStringV5(h):
    length = 1
    i = ""
    while length < len(h) + 1:
        i = i + h[-length]
        length = length + 1
    return i

def main():
    word = input("May I haveve a word: ")
    a = reverseStringV1(word)
    b = reverseStringV2(word)
    c = reverseStringV3(word)
    d = reverseStringV4(word)
    e = reverseStringV5(word)
    print(a)
    print(b)
    print(c)
    print(d)
    print(e)

if __name__ == "__main__":
    main()