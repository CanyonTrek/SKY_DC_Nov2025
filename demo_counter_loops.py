#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO repeat a BLOCK of
# commands a specific numbers of times using a COUNTER loop.
""" 
    DocString
"""

count = 0 # 1.Initialise START counter
while count < 10: # 2.Test counter is less then STOP
    print(count)
    count += 1 # 3.Increment/STEP counter

# Alternatively, we could use a FOR loop plus the built-in
# range(start, stop, step) function
for num in range(0, 10, 1):
    print(num)

# range(start, stop, step=1) function
for num in range(0, 10):
    print(num)

# range(start=0, stop, step=1) function
for num in range(10):
    print(num)