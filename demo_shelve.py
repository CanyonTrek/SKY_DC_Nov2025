#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO open, for RANDOM reading, or writing or
# appending to text or binary file using the built-in open() function
"""
    DocString
"""

import shelve

movies = { 'eric': ['pulp fiction', 'forest gump', 'platoon'],
           'bertwin': ['kill bill', 'hateful 8', 'the firm'],
           'stephan': ['james bond', 'Bourne', 'batman'],
}

tv_series = { 'eric': ['outlander', 'fallout'],
              'bertwin': ['star trek', 'cagney and lacey'],
              'stephan': ['walking dead', 'reacher']
}

books = { 'eric': 'Python for dummies',
          'bertwin': 'Java for dummies',
          'stephan': 'Etiquette in Saunas'
}

with shelve.open(r"f:\labs\projects\SKY_DC_Nov2025\movies") as db:
    db['movies'] = movies
    db['tv_series'] = tv_series
    db['books'] = books

with shelve.open(r"f:\labs\projects\SKY_DC_Nov2025\movies") as db:
    print(f"Eric's favourite movie is {db['movies']['eric'][0]}")
    print(f"Bertwin's favourite tv series is {db['tv_series']['bertwin'][0]}")
    print(f"Stephan's favourite book is {db['books']['stephan']}")


