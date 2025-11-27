#! /usr/bin/env python3
# Author: DCameron
# Description: This script will demo HOWTO 
""" 
    DocString
"""
import unittest
import Calculator.app.basic as basic

class TestBasic(unittest.TestCase):
    # Examples of TEST CASES METHODS
    def test_add(self):
        self.assertEqual(basic.add(4, 3, 2, 1), 10.0, "Should be 10.0")
        self.assertEqual(basic.add(10, 20), 30.0, "Should be 30.0")
        return None

    def test_mul(self):
        self.assertEqual(basic.mul(4, 3, 2), 24.0, "Should be 24.0")
        return None

    def test_div(self):
        self.assertEqual(basic.div(4, 3), 1.333, "Should be 1.333")
        return None

if __name__ == "__main__":
    unittest.main()
