#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO create, and grow, and shrink
# dictionaries (UNORDERED Collection with Unique Keys).
# NOTE: From Python 3.6, dict keys are INSERTION ORDER!
""" 
    DocString
"""
import pprint

# Example of a Multi-dimensional dict of lists..
movies = { 'eric': ['pulp fiction', 'forest gump', 'platoon'],
           'bertwin': ['kill bill', 'hateful 8', 'the firm'],
           'stephan': ['james bond', 'Bourne', 'batman']
}

# Grow a dict..
movies['donald'] = ['lotr' ,'the hobbit', 'mission impossible']
movies['isla'] = ['brave', 'moana', 'aliens']

# Some dict methods..
# movies.clear() # Empty dict
# films = movies.copy() # Copy dict
movies.pop('stephan') # Remove key+value
movies.popitem() # Remove LAST INSERTED key+value

# Access keys and/or values?
print(f"Eric's favourite movie is {movies['eric'][0]}")
print(f"Eric's favourite movie is {movies.get('eric')[0]}")
pprint.pprint(movies)

# Another way of ITERATING through a dict is using
# an ITERATOR for loop plus the .keys() method
for name in movies.keys():
    print(f"{name} likes {movies[name]}")

# an ITERATOR for loop plus the .values() method
for films in movies.values():
    print(f"Recommended films = {films}")

# ITERATE through KEYS+VALUES using for loop plus the .items() method
for (name, films) in movies.items():
    print(f"{name} loves the films {films}")

