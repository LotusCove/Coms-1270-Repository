# Clara J              9/17/25             Lab C

# Citation: https://www.geeksforgeeks.org/maths/area-of-a-circle/, 7/23/25, 9/17/25

# Description: Making a thing to calculate the area of a circle using code for Lab #2 in Comp 1270
import math

val1 = int(input("May I have a circle radius: "))

area = math.pi * (val1 ** 2)

print("The area of your circle is: " + str(area))
