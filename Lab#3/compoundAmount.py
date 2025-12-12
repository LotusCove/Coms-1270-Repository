# Clara J              9/19/25             Lab C

# Citation: https://www.geeksforgeeks.org/maths/compound-interest-formula/, 7/23/25, 9/17/25

# Description: Making a thing to calculate compound interest loans using a function for Lab#3 in Comp 1270

def compoundAmount(val1, val2, val3, val4):
    final_amount = val1 * (1 + (val2/100) / val3)**(val3* val4)
    return final_amount

def main():
    val1 = int(input("What is the principal amount: "))
    val2 = int(input("What is the interest rate: "))
    val3 = int(input("How many times does it compound: "))
    val4 = int(input("How many years: "))

    final_amount = compoundAmount(val1, val2, val3, val4)

    print("Your compound loan amount after " + str(val4) + " years is: " + str(final_amount))

if __name__ == "__main__":
    main()