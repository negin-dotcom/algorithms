import unittest

from my_algorithms.fibonacci_memoization_implementation import fibonacci_memoization


class TestFibonacciMemoization(unittest.TestCase):
    def test_fibonacci_memoization_with_zero(self):
        n = 0
        expected = 0
        self.assertEqual(fibonacci_memoization(n), expected)

    def test_fibonacci_memoization_with_one(self):
        n = 1
        expected = 1
        self.assertEqual(fibonacci_memoization(n), expected)

    def test_fibonacci_memoization_with_five(self):
        n = 5
        expected = 5
        self.assertEqual(fibonacci_memoization(n), expected)

    def test_fibonacci_memoization_with_ten(self):
        n = 10
        expected = 55
        self.assertEqual(fibonacci_memoization(n), expected)

    def test_fibonacci_memoization_with_negative_value(self):
        n = -1
        with self.assertRaisesRegex(ValueError, "non-negative"):
            fibonacci_memoization(n)


if __name__ == "__main__":
    unittest.main()
