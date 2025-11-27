#! /usr/bin/env python3
# Author: DCameron
# Description: This module defines some BASIC calculator
# functions
""" 
    Basic Calculator App with add, multiply and
    divide functions
"""
import sys

def add(*args):
    """ Return SUM of ALL parameters """
    sum = 0
    for num in args:
        sum += num
    return float(sum)

def mul(*args):
    """ Return PRODUCT of ALL parameters """
    total = 1
    for num in args:
        total *= num
    return float(total)

def div(x, z):
    """ Return QUOTIENT of x divided by z to 3 decimal places """
    return round(x/z, 3)

def main():
    print("********** Basic Calc App ************")
    print(f"4 + 3 + 2 + 1 = {add(4, 3, 2, 1)}")
    print(f"4 * 3 * 2 = {mul(4, 3, 2)}")
    print(f"4 / 3 = {div(4, 3)}")
    print("**************************************")
    return None

# Namespace Trick
if __name__ == "__main__":
    # EXECUTE only if RAN directly as a program
    # IGNORE if imported as a module
    main()
    sys.exit(0) # Explicit EXIT with return code (0=success, 1-255=error)