#! /usr/bin/env python3
# Author: DCameron
# Description: This script will display the ENTIRE unicode charset from
# char position 0 to 65536.
""" 
    DocString
"""
currencies = {"pound": "\n{pound sign}",
              "euro": "\n{euro sign}",
}

for pos in range(0, 65536):
    try:
        print(chr(pos), end=" ")
        if pos % 16 == 0:
            print()
    except UnicodeEncodeError:
        print(" ")
