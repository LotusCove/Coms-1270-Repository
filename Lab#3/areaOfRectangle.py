# Clara J              9/19/25             Lab C

# Citation: https://www.geeksforgeeks.org/maths/area-of-rectangle/, 7/23/25, 9/17/25

# Description: Making a thing to calculate the area of a rectangle using a function for Lab#3 in Comp 1270
def areaOfRectangle(val1,val2):
    area = val1 * val2
    return area

def main():
    val1 = int(input("May I have a rectangle width: "))
    val2 = int(input("May I have a rectangle length: "))
    area = areaOfRectangle(val1, val2)
    print("The area of you rectangle is: " + str(area))

if __name__ == "__main__":
    main()