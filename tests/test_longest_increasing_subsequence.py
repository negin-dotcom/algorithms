import unittest

from my_algorithms.longest_increasing_subsequence import lis 


class TestLongestIncreasingSubsequence(unittest.TestCase):
    def test_lis(self):
        self.assertEqual(lis([]), []) 
        self.assertEqual(lis([1]), [1]) 
        self.assertEqual(lis([1, 1, 1]), [1]) 
        self.assertEqual(lis([1, 2, 3, 4]), [1, 2, 3, 4]) 
        self.assertEqual(lis([4, 2, 3, 1]), [2, 3]) 
        self.assertEqual(lis([10, 9, 2, 5, 3, 7, 101, 18]), [2, 5, 7, 101]) 


if __name__ == "__main__":
    unittest.main()
