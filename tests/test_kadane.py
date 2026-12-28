import unittest

from my_algorithms.kadane_implementation import kadane


class TestKadane(unittest.TestCase):
    def test_kadane_with_empty_numbers(self):
        with self.assertRaisesRegex(ValueError, "numbers cannot be empty"):
            kadane([])

    def test_kadane_success(self):
        self.assertEqual(
            kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 
            (6, [4, -1, 2, 1])
        )

        self.assertEqual(kadane([-5, 4, -2, 3]), (5, [4, -2, 3]))

        self.assertEqual(kadane([-2, -1, 0, -3]), (0, [0]))

        self.assertEqual(kadane([1]), (1, [1]))

        self.assertEqual(kadane([-1]), (-1, [-1]))


if __name__ == "__main__":
    unittest.main()
