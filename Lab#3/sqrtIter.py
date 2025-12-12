# Clara J            9/19/25            Lab C

# Making a program where it gets the square root using a formula, and repeats however many times is inputted



def sqrtIter(x, iterations):
    y = (x + 1)/ 2
    for i in range(iterations):
        y = ((x / y) + y)/ 2
    return y

def main():
    x = int(input("What number are you finding the square root of: "))
    iterations = int(input("How many times do you wish to iterate: "))
    answer = sqrtIter(x, iterations)
    print("The answer is: " + str(answer))

if __name__ == "__main__":
    main()

