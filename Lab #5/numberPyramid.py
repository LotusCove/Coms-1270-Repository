# Clara Jacobs             10/09/2025

# Making a number pyramid for Lab 5

def numberPyramid():
    layers = int(input("How many layers broski: "))
    for i in range(1, layers+1):
        print(" " * (layers - 1), end="")
        for j in range(1, i+1):
            print(j, end=" ")
        print()
        layers = layers - 1



def main():
    numberPyramid()

if __name__ == "__main__":
    main()