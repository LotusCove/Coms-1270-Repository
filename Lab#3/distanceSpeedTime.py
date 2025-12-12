# Clara J              9/19/25             Lab C

# Citation: https://www.geeksforgeeks.org/aptitude/speed-time-distance/, 7/23/25, 9/17/25

# Description: Making a thing to calculate mph using given numbers using a function for Lab#3 in Comp 1270
def distanceSpeedTime(val1 , val2):
    distance = val1 * val2
    return distance

def main():
    val1 = int(input("How fast was it going: "))
    val2 = int(input("How long did it take: "))

    distance = distanceSpeedTime(val1,val2)

    print("It traveled this many meters: " + str(distance))

if __name__ == "__main__":
    main()