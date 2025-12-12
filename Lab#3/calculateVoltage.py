# Clara J              9/19/25             Lab C

# Citation: https://www.geeksforgeeks.org/electrical-engineering/what-is-voltage/, 7/23/25, 9/17/25

# Description: Making a thing to calculate the voltage of a thing using a function for Lab#3 in Comp 1270

def calculateVoltage(val1, val2):
    voltage = val1 * val2
    return voltage

def main():
    val1 = int(input("What is the value of the current: "))
    val2 = int(input("What is the resistance value: "))
    voltage =  calculateVoltage(val1, val2)

    print("Your voltage is: " + str(voltage))

if __name__ == "__main__":
    main()
