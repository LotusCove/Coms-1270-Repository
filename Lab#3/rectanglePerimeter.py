# Clara J              9/19/25             Lab C

# Citation: https://www.geeksforgeeks.org/maths/perimeter-of-rectangle/, 7/23/25, 9/17/25

# Description: Making a thing to calculate the perimeter of a rectangle using a function for Lab#3 in Comp 1270
def rectanglePerimeter(val1, val2):
    perimeter = 2 * (val1 + val2)
    return perimeter

def main():
    val1 = int(input("May I have a rectangle width: "))
    val2 = int(input("May I have a rectangle length: "))
    
    perimeter = rectanglePerimeter(val1,val2)
    
    print("The perimeter of your rectangle is: " + str(perimeter))

if __name__ == "__main__":
    main()