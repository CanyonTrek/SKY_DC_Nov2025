#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO create, and grow, and shrink,
# and combine SETS (Unordered Collection with no duplicates) using
# SET OPERATORS (Remember VENN diagrams)
""" 
    DocString
"""

marvel_fans = {'aije', 'juan', 'eric', 'stephan', 'tihomir', 'wolgang', 'donald'}
dc_fans = set() # Create an empty set

# Grow to a set..
dc_fans.add('donald') # <- Parentheses Round Bracket
dc_fans.add('tobias')
dc_fans.add('konrad')

# Shrink a set..
# dc_fans.pop() # Randomly removes an object from the set!
comic_fans = dc_fans.copy() # Copy the set
comic_fans.clear() # Empty set

print(f"Fans of Marvel = {marvel_fans}")
print(f"Fans of DC = {dc_fans}")

print("-" * 60)
# We can COMBINE sets using SET METHODS (Remember VENN diagrams)
print(f"Fans of Marvel or DC = {marvel_fans.union(dc_fans)}")
print(f"Fans of Marvel AND DC = {marvel_fans.intersection(dc_fans)}")
print(f"Fans of ONLY Marvel AND not DC = {marvel_fans.difference(dc_fans)}")
print(f"Fans of EITHER Marvel OR DC = {marvel_fans.symmetric_difference(dc_fans)}")
print("-" * 60)
# We can COMBINE sets using SET OPERATORS (Remember VENN diagrams)
print(f"Fans of Marvel or DC = {marvel_fans | dc_fans}")
print(f"Fans of Marvel AND DC = {marvel_fans & dc_fans}")
print(f"Fans of ONLY Marvel AND not DC = {marvel_fans - dc_fans}")
print(f"Fans of EITHER Marvel OR DC = {marvel_fans ^ dc_fans}")