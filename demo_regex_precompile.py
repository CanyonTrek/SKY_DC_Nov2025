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

reobj = re.compile(r"^.{19}$", flags=re.IGNORECASE) # PRECOMPILE pattern only ONCE!

for line in fh_in:
    # m = re.search(r"^.{19}$", line)  # Match lines of exactly 19 chars
    m = reobj.search(line)  # Match lines of exactly 19 chars
    if m:
        print(f"Matched {m.group()} on {line.rstrip()} at {m.start()} - {m.end()}")