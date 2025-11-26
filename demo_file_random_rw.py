#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO open, for RANDOM reading, or writing or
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

# Open file handle for READING in TEXT mode
with open(r"f:\labs\projects\SKY_DC_Nov2025\movies.txt", mode="rt") as fh_in:
    fh_in.seek(90, 0) # Seek forwards 90 chars from SOF
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)} = {text}")

    fh_in.seek(135, 0)  # Seek forwards 135 chars from SOF
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)} = {text}")

print("-" * 60)

# Open file handle for READING in BYTES mode
with open(r"f:\labs\projects\SKY_DC_Nov2025\movies.txt", mode="rb") as fh_in:
    fh_in.seek(-90, 2) # Seek bask 90 bytes from EOF
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)} = {text}")

    fh_in.seek(-80, 1)  # Seek back 80 bytes from Current byte position
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)} = {text}")