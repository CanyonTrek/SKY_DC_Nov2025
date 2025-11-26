#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO define, name and call a
# user function with optional parameters, default values and optional
# return value.
""" 
    DocString
"""
# Example of a user function with optional parameter
# passing and default values. Enforce name parameters using *,
# And Annotations (Embedded comment with datatype preference) NOT ENFORCED!
def say_hello(greeting:str="Ol\N{latin small letter a with acute}", recipient:str="amigos")->None:
    if not isinstance(recipient, str): return "Strings only"
    message = f"{greeting} {recipient}"
    print(message)
    return None

say_hello("hello", "my friends") # Positional parameter passing
say_hello(greeting="hallo", recipient="mein freunde") # Named parameter passing
say_hello("bonjour", recipient="mes amis") # Mixed parameter (positional->named)
say_hello("ciao", "amici")
ret_message = say_hello("hola", ['tobias', 'ajie', 'daniel'])
say_hello()

print(f"Message returned is {ret_message}")
print(f"Annotations for say_hello = {say_hello.__annotations__}")



