"""Unit tests for calculator.py using Python's unittest framework."""
import unittest

from calculator import add, subtract, multiply


class TestAdd(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

    def test_with_zero(self):
        self.assertEqual(add(0, 7), 7)

    def test_floats(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)


class TestSubtract(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_negative_result(self):
        self.assertEqual(subtract(3, 5), -2)

    def test_with_zero(self):
        self.assertEqual(subtract(7, 0), 7)

class TestMultiply(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(multiply(4, 3), 12)

    def test_by_zero(self):
        self.assertEqual(multiply(9, 0), 0)

    def test_negative_numbers(self):
        self.assertEqual(multiply(-4, 3), -12)
        self.assertEqual(multiply(-4, -3), 12)


if __name__ == "__main__":
    unittest.main()
