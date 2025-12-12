# Clara J              9/19/25             Lab C

# Citation: https://www.geeksforgeeks.org/maths/area-of-a-circle/, 7/23/25, 9/17/25

# Description: Making a thing to calculate the area of a circle using a function for Lab #3 in Comp 1270
import math
def areaOfCircle(val1):
    area = math.pi * (val1 ** 2)
    return area
def main():
    val1 = int(input("May I have a circle radius: "))
    area = areaOfCircle(val1)
    print("The area of your circle is: " + str(area))

if __name__ == "__main__":
    main()