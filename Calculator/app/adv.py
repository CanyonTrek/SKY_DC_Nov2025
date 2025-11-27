#! /usr/bin/env python3
# Author: DCameron
# Description: This module defines some Advanced calculator
# functions
"""
    Advanced Calculator App with power, modulus and
    square root functions
"""
import sys

def power(x, z):
    """ Return POWER of x to z as a float """
    return float(x**z)

def mod(x, z):
    """ Return REMAINDER of x divided by z as a float """
    return float(x % z)

def sqrt(x):
    """ Return of x as a float """
    return float(x**0.5)

def main():
    print("------------ Adv Calc App ------------")
    print(f"9 ** 8 = {power(9, 8)}")
    print(f"9 % 8 = {mod(9, 8)}")
    print(f"\N{square root}9 = {sqrt(9)}")
    print("--------------------------------------")
    return None

# Namespace Trick
if __name__ == "__main__":
    # EXECUTE only if RAN directly as a program
    # IGNORE if imported as a module
    main()
    sys.exit(0) # Explicit EXIT with return code (0=success, 1-255=error)

