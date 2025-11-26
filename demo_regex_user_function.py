#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO do define a RESUABLE
# user function for searching for a Regex in a file
"""
    DocString
"""
import re

def search_pattern(pattern=r"^.{19}$", file=r"f:\labs\words"):
    lines = 0
    fh_in = open(file, mode="rt")

    for line in fh_in:
        m = re.search(pattern, line)  # Match lines of exactly 19 chars
        if m:
            print(f"Matched {m.group()} on {line.rstrip()} at {m.start()} - {m.end()}")
            lines += 1
    fh_in.close()
    return lines


search_pattern()
num_lines = search_pattern(pattern=r"^([A-Z]).*\1$")
print(f"Lines matched = {num_lines}")
