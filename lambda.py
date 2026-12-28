# ALL BELOW VARIABLES ARE FUNCTION
# TRY TO IMPORT THIS FILE AND USE THESE FUNCTIONS
from functools import reduce

sum = lambda a , b: a + b

subtract = lambda a , b: a-b

prod = lambda a , b: a * b

divide = lambda a , b: a / b

sqr= lambda a  : a**2

cube= lambda a  : a**3

sqrt= lambda a  : a**0.5

cubrt= lambda a  : a**(1/3)

def fact(n):
    fact=1
    while n>0:
        fact=fact*n
        n-=1
    print(fact)




