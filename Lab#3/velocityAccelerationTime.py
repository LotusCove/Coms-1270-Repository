# Clara J              9/19/25             Lab C

# Citation: https://byjus.com/physics/velocity/, none given, 9/17/25

# Description: Making a thing to the final velocity of something using a function for Lab#3 in Comp 1270
def velocityAccelerationTime(val1, val2, val3):
    true_velocity = val1 + (val2 * val3)
    return true_velocity

def main():
    val1 = int(input("May I have the intial belocity in mps: "))
    val2 = int(input("What was the acceleration in mps squared: "))
    val3 = int(input("How long was it moving(in seconds): "))

    true_velocity = velocityAccelerationTime(val1,val2,val3)

    print("Your velocity at the end was: " + str(true_velocity))

if __name__ == "__main__":
    main()