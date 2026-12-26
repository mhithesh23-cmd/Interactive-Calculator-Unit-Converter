import unittest

from calculator import calculate
from unit_converter import convert_units


class CalculatorTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(10, "+", 5), 15)

    def test_division(self):
        self.assertEqual(calculate(10, "/", 4), 2.5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(5, "/", 0)


class UnitConverterTests(unittest.TestCase):
    def test_kilometres_to_metres(self):
        self.assertEqual(convert_units(5, "length", "km", "m"), 5000)

    def test_kg_to_grams(self):
        self.assertEqual(convert_units(2, "weight", "kg", "g"), 2000)

    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(convert_units(0, "temperature", "c", "f"), 32)

    def test_hours_to_minutes(self):
        self.assertEqual(convert_units(2, "time", "hr", "min"), 120)


if __name__ == "__main__":
    unittest.main()
