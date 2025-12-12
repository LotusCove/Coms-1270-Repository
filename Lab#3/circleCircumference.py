# Clara J              9/17/25             Lab C

# Citation: https://www.geeksforgeeks.org/maths/circumference-of-circle/, 7/23/25, 9/17/25

# Description: Making a thing to calculate the circumfrence of a circle using code for Lab #2 in Comp 1270

import math

def circleCircumference(val1):
    circumference = 2 * math.pi * val1
    return circumference

def main():
    val1 = int(input("May I have a circle radius: "))

    circumference = circleCircumference(val1)

    print("The circumference of your circle is: " + str(circumference))

if __name__ == "__main__":
    main()