#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo different ways of formatting string data.
""" 
    DocString
"""
# Example of a dict of planets - and their distance to the SUN in gigametres
planets = {'Mercury': 57.91,
           'Venus': 108.2,
           'Earth': 149.597870,
           'Mars': 227.94
}

# Iterate through the dict keys and display planet names and their distance
# using str concatenation and escape chars - UGLY!
for planet in planets.keys():
    print("\t\t" + planet + ": " + str(planets[planet]) + " Gm")

print("-" * 50)
# using str concatenation and str justification methods - OK!
for planet in planets.keys():
    print(planet.rjust(12) + ": " + str(planets[planet]).rjust(12, '.') + " Gm")

print("-" * 50)
# using str.format() method - Good!
for planet in planets.keys():
    print("{0:>12s}: {1:.>12.3f} Gm".format(planet, planets[planet]))

print("-" * 50)
# using f-strings. Introduced from Python 3.5 onwards! - GREAT!
for planet in planets.keys():
    print(f"{planet:>12s}: {planets[planet]:.>12.3f} Gm")