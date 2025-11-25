#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO generate 6 UNIQUE random
# lottery numbers
""" 
    DocString
"""
import random

lotto = [] # Create an empty list

while len(lotto) < 6:
    num = random.randint(1, 50)
    if num not in lotto:
        lotto.append(num)
    else:
        print("Duplicate num =", num)


print("Lottery numbers =", lotto)