#! /usr/bin/env python3
# Author: DCameron
# Description: This script will simulate a BASIC calculator APP
""" 
    Basic Calculator App with add, mul, and div functions
"""

def add(x, z):
    """ Return SUM of both parameters as a float """
    return float(x+z)

def mul(x, z):
    """ Return PRODUCT of both parameters as a float """
    return float(x*z)

def div(x, z):
    """ Return Quotient of x divided by z to 3 decimal places """
    return round(x/z, 3)

print(f"4 + 3 = {add(4, 3)}")
print(f"4 * 3 = {mul(4, 3)}")
print(f"4 / 3 = {div(4, 3)}")

l_add = lambda x, z: float(x+z)
print(f"4 + 3 = {l_add(4, 3)}")

print(f"4 + 3 = {(lambda x, z: float(x+z))(4, 3)}")
