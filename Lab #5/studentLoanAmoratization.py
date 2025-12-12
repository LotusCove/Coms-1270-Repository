# Clara J               10/09/2025

# Making a loan table for lab 5 in coms 1270


def studentLoanAmoratization(a, b, c):
    c = c*12
    mb = b/12
    tmp = round(a * ((mb*((1+mb)**c))/(((1+mb)**c)-1)), 2)
    interest = a*mb
    period = "Period"
    tpd = "Total Payment Due"
    ci = "Computed Interest"
    pd = "Principal Due"
    pb = "Principal Balance"
    space = " "
    ts = "    "
    print(period + ts + tpd + ts + ci + ts + pd + ts + pb)
    for i in range(1, int(c)+1):
        print(i, end= "")
        print(space * (len(period) - len(str(i))), end= "")
        print(ts, end = "")
        print(tmp, end= "")
        print(space * (len(tpd) - len(str(tmp))), end= "")
        print(ts, end = "")
        print(round(interest, 2), end= "")
        print(space * (len(ci) - len(str(round(interest, 2)))), end= "")
        print(ts, end = "")
        pda = tmp - interest
        print(round(pda, 2), end= "")
        print(space * (len(pd) - len(str(round(pda, 2)))), end= "")
        print(ts, end = "")
        pba = a - pda
        print(round(pba, 2))
        a = pba
        interest = a*mb




def main():
    principal = float(input("What is the principal amount: "))
    yearlyInterestRate = float(input("What is the interest rate: "))
    numberOfYears = float(input("How many years: "))
    studentLoanAmoratization(principal, yearlyInterestRate, numberOfYears)

if __name__ == "__main__":
    main()