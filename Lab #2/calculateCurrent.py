# Clara J              9/17/25             Lab C

# Citation: https://www.geeksforgeeks.org/electronics-engineering/current-formula/, 7/23/25, 9/17/25

# Description: Making a thing to calculate current using code for Lab #2 in Comp 1270

val1 = int(input("What is the voltage: "))
val2 = int(input("What is the resistance: "))

current = val1 / val2

print("Your current value is: " + str(current))