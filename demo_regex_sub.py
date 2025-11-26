#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO MATCH and substitute a pattern
# with a string using the re.sub() and re.subn() functions
""" 
    DocString
"""
import re
# Sample line from /etc/passwd on Linux for the root user account
line = r"root:x:0:0:The Super User:/root:/bin/ksh"

line = re.sub(r"[Ss]uper [Uu]ser", r"Administrator", line) # Returns modified str
(line, num) = re.subn(r"ksh$", r"bash", line) # Returns TUPLE (modified str, num changes)

print(f"Modified line = {line} with {num} changes")