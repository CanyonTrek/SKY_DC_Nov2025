#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO trap errors/exceptions
# using the try/except block
"""
    DocString
"""
import sys
import re

def search_pattern(pattern=r"^.{19}$", file=r"f:\labs\words"):
    lines = 0
    try:
        fh_in = open(file, mode="rt")
    except FileNotFoundError as err:
        print(f"Error - {err.args[0]}, {err.args[1]}, {err.filename}", file=sys.stderr)
        sys.exit(1)
    except PermissionError as err:
        print(f"Error - {err.args[0]}, {err.args[1]}, {err.filename}", file=sys.stderr)
        sys.exit(2)
    except Exception as err:
        print(f"Some other error occurred - investigate", file=sys.stderr)
        sys.exit(3)
    else:
        # Executes only when try block succeeds
        for line in fh_in:
            m = re.search(pattern, line)  # Match lines of exactly 19 chars
            if m:
                print(f"Matched {m.group()} on {line.rstrip()} at {m.start()} - {m.end()}")
                lines += 1
        fh_in.close()
    finally:
        # ALWAYS executes
        print("And now for something completely different..")
    return lines


search_pattern()
num_lines = search_pattern(pattern=r"^([A-Z]).*\1$")
print(f"Lines matched = {num_lines}")
