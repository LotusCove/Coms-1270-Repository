#Clara Jacobs             11/20/2025

#Making test for the my math thinng to see what works and what doesnt!

from myMath import add
from myMath import subtract
from myMath import multiply
from myMath import divide
from myMath import power
from myMath import factorial
from myMath import is_prime
from myMath import sum_of_digits
from myMath import gcd
from myMath import fib
from myMath import lcm
from myMath import square_root
from myMath import abs_diff
from myMath import log
from myMath import mod
from myMath import mean
from myMath import median
from myMath import mode
from myMath import celsius_to_fahrenheit
from myMath import fahrenheit_to_celsius
from myMath import inverse
from myMath import triangular_number

def test_add():
    assert add(1, 2) == 3
    assert add(-1, -1) == -2
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(1, 2) == -1
    assert subtract(-1, -1) == 0
    assert subtract(0, 0) == 0

def test_multiply():
    assert multiply(1, 2) == 2
    assert multiply(-1, -1) == 1
    assert multiply(0, 0) == 0

def test_divide():
    assert divide(2, 1) == 2
    assert divide(-1, -1) == 1
    assert divide(0, 1) == 0

def test_power():
    assert power(1, 2) == 1
    assert power(2, 2) == 4
    assert power(0, 0) == 1

def test_factorial():
    assert factorial(3) == 6
    assert factorial(2) == 3
    assert factorial(4) == 10

def test_prime():
    assert is_prime(3) == True
    assert is_prime(5) == True
    assert is_prime(4) == False

def test_sumDigit():
    assert sum_of_digits(34) == 7
    assert sum_of_digits(64) == 10
    assert sum_of_digits(100) == 1

def test_gcd():
    assert gcd(3, 2) == 1
    assert gcd(6, 4) == 2
    assert gcd(9,27) == 9

def test_fib():
    assert fib(3) == 2
    assert fib(2) == 1
    assert fib(4) == 3

def test_lcm():
    assert lcm(3,4) == 12
    assert lcm(2,4) == 4
    assert lcm(4,5) == 20

def test_squareRoot():
    assert square_root(64) == 8
    assert square_root(9) == 3
    assert square_root(4) == 2

def test_absDiff():
    assert abs_diff(-1, 5) == 6
    assert abs_diff(2, 4) == 2
    assert abs_diff(-2, -4) == 2

def test_log():
    assert log(10, 10) == 1
    assert log(100, 10) == 2
    assert log(8, 2) == 3

def test_mod():
    assert mod(4,2) == 0
    assert mod(3,2) == 1
    assert mod(14,3) == 2

def test_mean():
    list1 = [1,2,3,4]
    list2 = [1,5,4,7]
    list3 = [3,2,1]
    assert mean(list1) == 2.5
    assert mean(list2) == 4.25
    assert mean(list3) == 2

def test_median():
    list1 = [1,2,3,4]
    list2 = [1,5,4,7]
    list3 = [3,2,1]
    assert median(list1) == 2.5
    assert median(list2) == 4.5
    assert median(list3) == 2

def test_mode():
    list1 = [1,2,3,4,1]
    list2 = [1,5,4,7,4]
    list3 = [3,2,1,2]
    assert mode(list1) == 1
    assert mode(list2) == 4
    assert mode(list3) == 2

def test_celToFar():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(20) == 68
    assert celsius_to_fahrenheit(25) == 77

def test_farToCel():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(68) == 20
    assert fahrenheit_to_celsius(77) == 25

def test_inverse():
    assert inverse(2) == 0.5
    assert inverse(4) == 0.25
    assert inverse(5) == 0.2

def test_triangle():
    assert triangular_number(3) == 6
    assert triangular_number(2) == 3
    assert triangular_number(4) == 10

test_add()
test_subtract()
test_multiply()
test_divide()
test_power()
test_prime()
test_factorial()
test_sumDigit()
test_gcd()
test_fib()
test_lcm()
test_squareRoot()
test_absDiff()
test_log()
test_mod()
test_mean()
test_median()
test_mode()
test_celToFar()
test_farToCel()
test_inverse()
test_triangle()












