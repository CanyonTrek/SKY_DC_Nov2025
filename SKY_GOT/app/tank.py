#! /usr/bin/env python3
# Author: DCameron
# Description: This module defines a Class of Tank for a game of Tanks
""" 
    Tank Class - for a game
"""
import app.vehicle as vehicle

class Tank(vehicle.Vehicle):
    # 2 Components = Attributes/Data + Behaviour/Methods
    def __init__(self, country, model):
        vehicle.Vehicle.__init__(self, country, model)
        self._direction = 0
        self._location = {'x':0, 'y':0, 'z':0}
        self._health = 100
        self._shells = 20
        # No EXPLICIT return as called IMPLICITLY/Auto


    def rotate_left(self, degrees):
        self._direction -= degrees % 360
        return None

    def rotate_right(self, degrees):
        self._direction += degrees % 360
        return None

    def shoot(self):
        self._shells -= 1
        return None

    def take_damage(self, damage):
        self._health -= damage
        return None

    # Create some SPECIAL METHODS
    # Example of OPERATOR overloading
    def __add__(self, other):
        return self._health + other._health

    # Example of DUCK TYPING - Tank can now QUACK like a str!
    def __str__(self):
        return f"Model={self.model}, speed={self._speed}, health={self._health}"

    # Example of GETTER and SETTER methods
    def get_health(self):
        return self._health

    def set_health(self, new_health):
        self._health = new_health
        return None

    # Creates ONE VARIABLE name interface to getter and setter
    # tank_health = property(get_health, set_health)

    @property
    def tank_health(self):
        return self._health

    @tank_health.setter
    def tank_health(self, new_health):
        self._health = new_health
        return None

    def __del__(self):
        print("Boom..boom..boom")
        return None