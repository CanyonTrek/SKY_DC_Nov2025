#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO 
""" 
    DocString
"""

def get_numbers():
    """ Return a collection of numbers """
    numbers = []
    for x in range(0, 10):
        numbers.append(x)
    return numbers

def generate_numbers():
    """ Yield on object at a time from a collection """
    for x in range(0, 10):
        yield x

# for z in get_numbers():
for z in generate_numbers():
    print(z)

print("-" * 20)
# Alternatively, we could use a generator function with
# a while loop
gen = generate_numbers()
while True:
    num = next(gen, -1)
    if num != -1:
        print(num)
    else:
        break

print("Done")

# Alternatively, we could just manually request NEXT yielded value..
gen = generate_numbers()
num1 = next(gen)
num2 = next(gen)
num3 = next(gen)
print(num1, num2, num3)


