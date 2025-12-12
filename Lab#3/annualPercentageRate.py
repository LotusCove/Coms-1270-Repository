# Clara J              9/19/25             Lab C

# Citation: https://helpdeskgeek.com/how-to-calculate-annual-percentage-rate-apr-in-microsoft-excel/, Jake Harfield, 11/3/25, 9/17/25

# Description: Making a thing to calculate apr using a function for Lab #3 in Comp 1270

def annualPercentagerate(val1, val2, val3, val4):
    apr = (((val1 + val2) / val3) / val4) * 100
    return apr

def main():
    valf1 = int(input("What is the interest charges: "))
    valf2 = int(input("What are the fees: "))
    valf3 = int(input("How much is the loan: "))
    valf4 = int(input("How many days is in the lore term: "))
    apr = annualPercentagerate(valf1, valf2, valf3, valf4)
    print("Your APR for this loan is: " + str(apr))

if __name__ == "__main__":
    main()
