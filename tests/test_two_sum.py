import unittest

from my_algorithms.two_sum_sorted_implementation import two_sum_sorted


class TestTwoSum(unittest.TestCase):
    def test_two_sum_sorted_success_1(self):
        numbers = [1, 2, 4, 6, 8, 9] 
        target = 10
        expected = (1, 9)

        self.assertEqual(two_sum_sorted(numbers, target), expected)

    def test_two_sum_sorted_success_2(self):
        numbers = [0, 2, 4, 6, 8, 9] 
        target = 10
        expected = (2, 8)

        self.assertEqual(two_sum_sorted(numbers, target), expected)

    def test_two_sum_sorted_success_3(self):
        numbers = [0, 3, 4, 6, 8, 9] 
        target = 10
        expected = (4, 6)

        self.assertEqual(two_sum_sorted(numbers, target), expected)

    def test_two_sum_sorted_success_4(self):
        numbers = [0, 1, 4, 6, 8, 9] 
        target = 10
        expected = (1, 9)

        self.assertEqual(two_sum_sorted(numbers, target), expected)

    def test_two_sum_sorted_with_no_element(self):
        numbers = [] 
        target = 10

        self.assertIsNone(two_sum_sorted(numbers, target))

    def test_two_sum_sorted_with_one_element(self):
        numbers = [10] 
        target = 10

        self.assertIsNone(two_sum_sorted(numbers, target))

    def test_two_sum_sorted_with_two_elements(self):
        numbers = [10, 20] 
        target = 10

        self.assertIsNone(two_sum_sorted(numbers, target))

    def test_two_sum_sorted_with_unsorted_array(self):
        numbers = [5, 2, 4, 6, 8, 9] 
        target = 10

        self.assertIsNone(two_sum_sorted(numbers, target))


if __name__ == "__main__":
    unittest.main()
