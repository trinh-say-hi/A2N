"""Unit tests cho MyBigNumber.sum."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from my_big_number import MyBigNumber  


class TestMyBigNumberSum(unittest.TestCase):
    def test_example_from_spec(self):
        self.assertEqual(MyBigNumber.sum("1234", "897"), "2131")

    def test_no_carry(self):
        self.assertEqual(MyBigNumber.sum("123", "456"), "579")

    def test_with_carry(self):
        self.assertEqual(MyBigNumber.sum("99", "1"), "100")

    def test_all_nines(self):
        self.assertEqual(MyBigNumber.sum("999", "999"), "1998")

    def test_different_lengths(self):
        self.assertEqual(MyBigNumber.sum("1", "9999"), "10000")
        self.assertEqual(MyBigNumber.sum("9999", "1"), "10000")

    def test_zero(self):
        self.assertEqual(MyBigNumber.sum("0", "0"), "0")
        self.assertEqual(MyBigNumber.sum("0", "12345"), "12345")
        self.assertEqual(MyBigNumber.sum("12345", "0"), "12345")

    def test_single_digit(self):
        self.assertEqual(MyBigNumber.sum("5", "7"), "12")

    def test_very_big_numbers(self):
        a = "12345678901234567890"
        b = "98765432109876543210"
        self.assertEqual(MyBigNumber.sum(a, b), "111111111011111111100")




if __name__ == "__main__":
    unittest.main()
