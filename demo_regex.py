#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO do string testing and
# Pattern matching using Regular Expressions and the re module.
""" 
    DocString
"""
import re
# Open file handle for READING in TEXT mode
fh_in = open(r"f:\labs\words", mode="rt")

# Iterate through the file handle one line at a time..
for line in fh_in:
    # Example of str testing
    # if line.startswith("Y") and line.rstrip("\n").endswith("n") and "town" in line:
    # m = re.search(r"^the", line) # Match lines starting with 'the'
    # m = re.search(r"ing$", line)  # Match lines ending with 'ing'
    # m = re.search(r"^ring$", line)  # Match lines ONLY with 'ring'
    # m = re.search(r"^.ing$", line)  # Match lines of 4 chars ending with 'ing'
    # m = re.search(r"^.ing$", line)  # Match lines of 4 chars ending with 'ing'
    # m = re.search(r"^...................$", line)  # Match lines of EXACTLY 19 chars
    # m = re.search(r"^.{19}$", line)  # Match lines of EXACTLY 19 chars
    # m = re.search(r"^[A-Z]", line)  # Match lines starting with a CAPITAL
    # m = re.search(r"[0-9][0-9]", line)  # Match lines with 2 consecutive digits
    # m = re.search(r"[^0-9][0-9][0-9][^0-9]", line)  # Match lines with ONLY 2 consecutive digits
    # m = re.search(r"[aeiou][aeiou][aeiou]", line)  # Match lines with 4 consecutive vowels
    # m = re.search(r"[aeiou]{5,}", line)  # Match lines with at LEAST 5 consecutive vowels
    # m = re.search(r"\.", line)  # Match lines with a DOT
    # m = re.search(r"[.]", line)  # Match lines with a DOT
    # m = re.search(r"^[A-Z].*[A-Z]$", line)  # Match lines start/end with a CAPITAL
    # m = re.search(r"^[A-Z].{3}[A-Z]$", line)  # Match lines start/end with a CAPITAL
    # m = re.search(r"^(.)(.).\2\1$", line)  # Match lines with 5 char Palindromes
    # m = re.search(r"^([A-Z]).*\1$", line)  # Match lines start/end with SAME CAPITAL
    # m = re.match(r"([A-Z]).*\1$", line)  # match() automatically matches START of LINE
    # m = re.fullmatch(r"^([A-Z]).*\1$\n", line)  # fullmatch MUST MATCH ENTIRE line incl hidden chars
    if m:
        print(f"Matched {m.group()} on {line.rstrip()} at {m.start()} - {m.end()}"
              f" Groupings = {m.groups()}, Group 1 = {m.group(1)}")