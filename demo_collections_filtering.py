#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO COPY and optionally FILTER
# collections using several different means.
""" 
    DocString
"""
students = ['vaishnavi', 'wolfgang', 'konrad', 'eric', 'ajie', 'tobias', 'juan', 'nisha', 'eric']

# ITERATE through the SOURCE list and COPY + FILTER to a destination collection
# 1. Using an ITERATOR loop + source, if condition (filtering), an expression
wee_names = []
for name in students: # 1.For loop + source
    if len(name) <= 5: # 2.If condition (optional filtering)
        wee_names.append(name.upper()) # 3.Expression
print(f"1.Short names = {wee_names}")

# 2. Using an ITERATOR loop + source, user function (filtering), an expression
def filter_names(name):
    """ Return True if length of name is < 5 chars """
    if len(name) <= 5:
        return True
    else:
        return False

wee_names = []
for name in students:
    if filter_names(name):
        wee_names.append(name.upper())
print(f"2.Short names = {wee_names}")

# 3. Using built-in filter() function + source, user function (filtering)
wee_names = list(filter(filter_names, students))
print(f"3.Short names = {wee_names}")

# 4. Using built-in filter() function + source, lambda function (filtering)
wee_names = list(filter(lambda name: len(name) <= 5, students))
print(f"4.Short names = {wee_names}")

# 5. Using LIST COMPREHENSION: expression, for loop + source, optional condition (filtering)
wee_names = [ name.upper() for name in students if len(name) <= 5 ]
print(f"5.Short names = {wee_names}")

# 5.1 Using LIST COMPREHENSION: expression, for loop + source, optional condition (filtering)
wee_names = [ (name.upper(), len(name)) for name in students if len(name) <= 5 ]
print(f"5.1 Short names = {wee_names}")

# 5.2 Using DICT COMPREHENSION: expression, for loop + source, optional condition (filtering)
# EXTRA FREE FILTERING - dict keys ARE UNIQUE
wee_names = { name.upper(): len(name) for name in students if len(name) <= 5 }
print(f"5.2 Short names = {wee_names}")

# 5.3 Using SET COMPREHENSION: expression, for loop + source, optional condition (filtering)
# EXTRA FREE FILTERING - set values ARE UNIQUE
wee_names = { name.upper() for name in students if len(name) <= 5 }
print(f"5.3 Short names = {wee_names}")









