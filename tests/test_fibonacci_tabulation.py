import unittest

from my_algorithms.fibonacci_tabulation_implementation import fibonacci_tabulation, fibonacci_tabulation_optimized 


class FibonacciTabulationTest(unittest.TestCase):
    def test_n_equals_zero(self):
        n = 0
        expected = 0
        self.assertEqual(fibonacci_tabulation(n), expected) 

    def test_n_equals_one(self):
        n = 1
        expected = 1
        self.assertEqual(fibonacci_tabulation(n), expected) 

    def test_n_greater_than_one(self):
        n = 7
        expected = 13
        self.assertEqual(fibonacci_tabulation(n), expected) 

    def test_negative_n_raises(self):
        n = -1
        with self.assertRaisesRegex(ValueError, "non-negative"):
            fibonacci_tabulation(n)

    def test_large_n(self):
        n = 30
        expected = 832_040
        self.assertEqual(fibonacci_tabulation(n), expected) 


class FibonacciTabulationOptimizedTest(unittest.TestCase):
    def test_n_equals_zero(self):
        n = 0
        expected = 0
        self.assertEqual(fibonacci_tabulation_optimized(n), expected) 

    def test_n_equals_one(self):
        n = 1
        expected = 1
        self.assertEqual(fibonacci_tabulation_optimized(n), expected) 

    def test_n_greater_than_one(self):
        n = 7
        expected = 13
        self.assertEqual(fibonacci_tabulation_optimized(n), expected) 

    def test_negative_n_raises(self):
        n = -1
        with self.assertRaisesRegex(ValueError, "non-negative"):
            fibonacci_tabulation_optimized(n)

    def test_large_n(self):
        n = 30
        expected = 832_040
        self.assertEqual(fibonacci_tabulation_optimized(n), expected)
        

if __name__ == "__main__":
    unittest.main()
