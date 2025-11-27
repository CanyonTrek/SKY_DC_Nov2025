#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO do define a VARIADIC
# user function that allows VARIABLE number of parameters
"""
    Search program with functions to search for a Regular Expressions
    in one or more files
"""
import re

# Example of a VARIADIC function that allows variable
# number of parameters - captured in a TUPLE!
def search_pattern(pattern=r"^.{19}$", *files):
    """

    :param pattern: str
    :param files: tuple
    :return: int - num of lines matched
    """
    lines = 0
    for file in files:
        fh_in = open(file, mode="rt")

        for line in fh_in:
            m = re.search(pattern, line)  # Match lines of exactly 19 chars
            if m:
                print(f"Matched {m.group()} on {line.rstrip()} at {m.start()} - {m.end()}")
                lines += 1
        fh_in.close()
    return lines


num_lines = search_pattern(r"^([A-Z]).*\1$", r"f:\labs\words", r"f:\labs\words2")
print(f"Lines matched = {num_lines}")

