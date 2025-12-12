# Clara J              9/17/25             Lab C

# Citation: https://helpdeskgeek.com/how-to-calculate-annual-percentage-rate-apr-in-microsoft-excel/, Jake Harfield, 11/3/25, 9/17/25

# Description: Making a thing to calculate apr using code for Lab #2 in Comp 1270

val1 = int(input("What is the interest charges: "))
val2 = int(input("What are the fees: "))
val3 = int(input("How much is the loan: "))
val4 = int(input("How many days is in the lore term: "))

apr = (((val1 + val2) / val3) / val4) * 100

print("Your APR for this loan is: " + str(apr))
