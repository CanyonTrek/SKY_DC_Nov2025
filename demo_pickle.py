#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO open, for RANDOM reading, or writing or
# appending to text or binary file using the built-in open() function
"""
    DocString
"""
import pickle
import pprint
import gzip # others include bz2, shutil, tarfile

movies = { 'eric': ['pulp fiction', 'forest gump', 'platoon'],
           'bertwin': ['kill bill', 'hateful 8', 'the firm'],
           'stephan': ['james bond', 'Bourne', 'batman'],
           'donald': ['lotr' ,'the hobbit', 'mission impossible']
}

# Open file handle for WRITING in BYTES mode
# with open(r"f:\labs\projects\SKY_DC_Nov2025\movies.p", mode="wb") as fh_out:
with gzip.open(r"f:\labs\projects\SKY_DC_Nov2025\movies.pgz", mode="wb") as fh_out:
    # pickle.dump(movies, fh_out, protocol=4) # Pickle protocol (0=ascii, 1-5=binary)
    pickle.dump(movies, fh_out, pickle.DEFAULT_PROTOCOL)  # Python 3.14, Default=4
    # pickle.dump(movies, fh_out, pickle.HIGHEST_PROTOCOL)  # Python 3.14, Highest=5

# Open file handle for READING in BYTES mode
# with open(r"f:\labs\projects\SKY_DC_Nov2025\movies.p", mode="rb") as fh_in:
with gzip.open(r"f:\labs\projects\SKY_DC_Nov2025\movies.pgz", mode="rb") as fh_in:
    films = pickle.load(fh_in)


pprint.pprint(movies)
print("-" * 40)
pprint.pprint(films)