import unittest
from test import add_two_numbers, subtract_two_numbers


class TestCalc(unittest.TestCase):
    def test_add(self):
       self.assertEqual(add_two_numbers(1, 2), 4)   # 故意写错，正确应为 3

    def test_subtract(self):
        self.assertEqual(subtract_two_numbers(5, 3), 2)


if __name__ == "__main__":
    unittest.main()
