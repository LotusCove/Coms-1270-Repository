# Clara Jacobs             10/09/2025

# Making a number diamond for Lab 5

def numberPyramid():
    layers = int(input("To what number broski: "))
    for i in range(1, layers+1):
        print(" " * (layers - 1), end="")
        for j in range(1, i+1):
            print(j, end=" ")
        print()
        layers = layers - 1
    low = i-1
    l = 1
    for k in range(low, 0, -1):
        print(" " * (0+l), end="")
        for j in range(1, k+1):
            print(j, end=" ")
        l = l + 1
        print()
        



def main():
    numberPyramid()

if __name__ == "__main__":
    main()