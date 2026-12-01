
import unittest
from app import multiply


class TestMultiplication(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(multiply(10, 5), 100)

    def test_zero_multiplication(self):
        self.assertEqual(multiply(10, 0), 0)


if __name__ == "__main__":
    unittest.main()

