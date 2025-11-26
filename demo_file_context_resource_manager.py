#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO open, for reading, or writing or
# appending to text or binary file using the built-in open() function
"""
    DocString
"""
import re
import sys
movies = { 'eric': ['pulp fiction', 'forest gump', 'platoon'],
           'bertwin': ['kill bill', 'hateful 8', 'the firm'],
           'stephan': ['james bond', 'Bourne', 'batman'],
           'donald': ['lotr' ,'the hobbit', 'mission impossible']
}

# Open file handle for WRITING in TEXT mode
with open(r"f:\labs\projects\SKY_DC_Nov2025\movies.txt", mode="wt") as fh_out:
    for name in movies.keys():
        print(f"{name} {movies[name]}", end="\n", file=sys.stdout)
        print(f"{name} {movies[name]}", end="\n", file=fh_out)
    # End of Block, file handle auto closed

print("-" * 60)

# Open file handle for READING in TEXT mode
with open(r"f:\labs\projects\SKY_DC_Nov2025\movies.txt", mode="rt") as fh_in:
    for line in fh_in:
        print(line, end="")
    # End of block, file handle auto closed

