#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO split and rejoin strings using
# str.split() and str.join() methods.
""" 
    DocString
"""

# Sample line from /etc/passwd on Linux for the root user account.
line = "root:x:0:0:The Super User:/root:/bin/bash"

# I want to MODIFY the string! BUT str are IMMUTABLE!
# split the string into a LIST!
fields = line.split(":") # Returns a LIST of objects - MUTABLE!
fields[4] = "The Administrator"
fields[6] = "/bin/zsh"

line = ":".join(fields) # Returns a NEW string.
print(line)