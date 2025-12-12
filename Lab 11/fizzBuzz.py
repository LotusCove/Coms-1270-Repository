# Clara Jacobs            12/11/2025

# Solving the Fizz Buzz problem in python code in 2 ways
# Article Citation: 
# Gautam, S. (n.d.). Fizzbuzz problem. enjoyalgorithms. 
#   https://www.enjoyalgorithms.com/blog/fizz-buzz-problem 

def fizzBuzzModulus(a):
    result = []
    for i in range(1, a+1):
        if i % 7 == 0:
            result.append("Bazz")
        elif (i % 3 == 0) and (i % 5 == 0):
            result.append("Fizzbuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result
        
def fizzBuzzDict(a):
    result = []
    fizzamt = 0
    buzzamt = 0
    bazzamt = 0
    for i in range(1,a+1):
        fizzamt = fizzamt + 1
        buzzamt = buzzamt + 1
        bazzamt = bazzamt + 1
        if bazzamt == 7:
            result.append("Bazz")
            bazzamt = 0
        elif fizzamt == 3 and buzzamt == 5:
            result.append("Fizzbuzz")
            fizzamt = 0
            bazzamt = 0
        elif fizzamt == 3:
            result.append("Fizz")
            fizzamt = 0
        elif buzzamt == 5:
            result.append("Buzz")
            buzzamt = 0
        else:
            result.append(i)
    return result

    

def main():
    num = int(input("What is the number you want to test? "))
    answer1 = fizzBuzzModulus(num)
    answer2 = fizzBuzzDict(num)
    print(answer1)
    print(answer2)

if __name__ == "__main__":
    main()