#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO 
""" 
    DocString
"""
import sys
import app.basic as basic
# import app.adv as adv

# from app.basic import add, mul, div
from app.adv import power, mod, sqrt



def main():
    menu = """
        Menu Options
        ------------
        1. Display Basic Calc examples
        2. Display Adv Calc examples
        q=quit
    """
    while True:
        print(menu)
        option = input("Enter option (1-2,q=quit): ")

        if option == "1":
            print(f"15 + 14 + 13 = {basic.add(15, 14, 13)}")
            print(f"15 * 14 * 13 = {basic.mul(15, 14, 13)}")
            print(f"15 / 14 = {basic.div(15, 14)}")
        elif option == "2":
            print(f"15**2 = {power(15, 2)}")
            print(f"15 % 2 = {mod(15, 2)}")
            print(f"\N{square root}15 = {sqrt(15)}")
        elif option == "q":
            break
        else:
            print("invalid option")
    return None

# Namespace Trick
if __name__ == "__main__":
    # EXECUTE only if RAN directly as a program
    # IGNORE if imported as a module
    main()
    sys.exit(0)
