# Clara J              9/17/25             Lab C

# Citation: https://www.geeksforgeeks.org/physics/electrical-resistance/, 7/23/25, 9/17/25

# Description: Making a thing to calculate reistance using code for Lab #2 in Comp 1270

val1 = int(input("What is the voltage: "))
val2 = int(input("What is the current: "))

resistance = val1 / val2

print("Your resistance value is: " + str(resistance))