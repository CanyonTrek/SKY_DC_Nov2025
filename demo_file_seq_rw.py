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
fh_out = open(r"f:\labs\projects\SKY_DC_Nov2025\movies.txt", mode="wt")

# Iterate through movie keys and write movie info to file
for name in movies.keys():
    print(f"{name} {movies[name]}", end="\n", file=sys.stdout)
    print(f"{name} {movies[name]}", end="\n", file=fh_out)
    # fh_out.write(f"{name} {movies[name]}\n")

# fh_out.flush() # Flush buffers
fh_out.close() # Flush buffers and closes file handle.

print("-" * 60)
# Open file handle for READING in TEXT mode
fh_in = open(r"f:\labs\projects\SKY_DC_Nov2025\movies.txt", mode="rt")

# text = fh_in.read() # Read ENTIRE file into str object. BE CAREFUL of large files
# text = fh_in.read(30) # Read NEXT 30 chars into str object.
# text = fh_in.readline() # Read NEXT LINE into str object.
# lines = fh_in.readlines() # Read ENTIRE file into LIST object. BE CAREFUL of large files
# print(lines)
# print(f"1st Line = {lines[0]}")
# print(f"Last Line = {lines[-1]}")

# Iterate through the filehandle (Iterable - next()/__iter__)
for line in fh_in:
    if "eric" in line:
        print(line, end="")
        break

fh_in.close() # Flush buffers and closes file handle.