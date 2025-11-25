#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO ITERATE through SEQUENCES
# (str/tuple/list/dict/set) using an ITERATOR for loop.
""" 
    DocString
"""
import sys
#             0        1         2       3         4         5          6
students = ['eric', 'daniel', 'nisha', 'ajie', 'tihomir', 'tobias', 'bertwin']

# Iterate through the LIST using an ITERATOR for loop..
for name in students:
    print(name, end="\n")

# Iterate through the LIST and MODIFY each object
# using an ITERATOR for loop and index
idx = 0
for name in students:
    print(name.upper(), end="\n")
    students[idx] = name.upper()
    idx += 1
print("Students =", students)

# Iterate through the LIST and MODIFY each object
# using an ITERATOR for loop and built-in enumerate() function
for (idx, name) in enumerate(students):
    if idx not in (2, 3, 4):
        print(name.title(), end="\n")
        students[idx] = name.title()
print("Students =", students)


print("Done")
try:
    sys.exit(66) # Explicit EXIT from program with ERROR CODE (0=success, 1-255=error code)
except SystemExit:
    print("Exiting program..")
    sys.exit(0)

# sys.exit("Goodbye") # Explicit EXIT from program with EXPR (sent to stderr, and exit=1)