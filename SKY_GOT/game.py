#! /usr/bin/env python3
# Author: DCameron
# Description: This is an ultra realistic online game with Tanks!
""" 
    GOT - Game of Tanks
"""
import sys
from sys import exc_info

import app.tank as tank


def main():
    # Instantiate/Create 3 new Tank objects
    eric_tank = tank.Tank('German', 'Tiger')
    juan_tank = tank.Tank('American', 'Sherman')
    priya_tank = tank.Tank('British', 'Churchill')

    # And tha game begins..
    eric_tank.accel(63)
    juan_tank.accel(29)

    priya_tank.rotate_left(289)
    priya_tank.accel(34)
    priya_tank.shoot()

    # And success...
    eric_tank.take_damage(64)
    juan_tank.take_damage(27)

    # And now for some Game visuals!
    print(f"Health of Eric's Tank is {eric_tank._health}") # POOR CODE

    # Example of operator overloading
    print(f"Health of Eric's and Juan's Tanks = {eric_tank + juan_tank}")

    print(f"Status of Eric's Tank: {eric_tank}")

    # Eric has received a HEALTH Boost
    # eric_tank._health = 100 # VERY POOR CODE
    # print(f"New health of Eric's Tank is {eric_tank._health}") # POOR CODE

    eric_tank.set_health(101)  # SETTER method :-)
    print(f"New health of Eric's Tank is {eric_tank.get_health()}")  # Getter Method

    eric_tank.tank_health = 102  # Variable with a special property
    print(f"New health of Eric's Tank is {eric_tank.tank_health}")
    return None


# Namespace Trick
if __name__ == "__main__":
    main()
    sys.exit(0)