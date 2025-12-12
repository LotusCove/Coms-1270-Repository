# Clara J              9/19/25             Lab C

# Citation: https://www.geeksforgeeks.org/physics/electrical-resistance/, 7/23/25, 9/17/25

# Description: Making a thing to calculate reistance using a function for Lab#3 in Comp 1270
def calculateResistance(val1, val2):
    resistance = val1 / val2
    return resistance

def main():
    val1 = int(input("What is the voltage: "))
    val2 = int(input("What is the current: "))
    resistance = calculateResistance(val1, val2)

    print("Your resistance value is: " + str(resistance))

if __name__ == "__main__":
    main()