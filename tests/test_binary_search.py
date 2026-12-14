import unittest

from my_algorithms.binary_search_implementation import binary_search_iterative, binary_search_recursive 


class TestBinarySearch(unittest.TestCase):
    def test_binary_search_in_empty_list(self):
        numbers = []
        target = 10
        low = 0
        high = len(numbers) - 1

        expected = -1 
        self.assertEqual(
            binary_search_iterative(numbers, target), expected
        )
        self.assertEqual(
            binary_search_recursive(numbers, target, low, high), expected
        )

    def test_binary_search_with_one_element_and_target_at_first(self):
        numbers = [10]
        target = 10
        low = 0
        high = len(numbers) - 1

        expected = 0 
        self.assertEqual(
            binary_search_iterative(numbers, target), expected
        )
        self.assertEqual(
            binary_search_recursive(numbers, target, low, high), expected
        )

    def test_binary_search_with_one_element_and_target_at_end(self):
        numbers = [1, 10]
        target = 10
        low = 0
        high = len(numbers) - 1

        expected = 1 
        self.assertEqual(
            binary_search_iterative(numbers, target), expected
        )
        self.assertEqual(
            binary_search_recursive(numbers, target, low, high), expected
        )

    def test_binary_search_with_target_in_middle(self):
        numbers = [1, 2, 10, 20, 30]
        target = 10
        low = 0
        high = len(numbers) - 1

        expected = 2 
        self.assertEqual(
            binary_search_iterative(numbers, target), expected
        )
        self.assertEqual(
            binary_search_recursive(numbers, target, low, high), expected
        )

    def test_binary_search_with_missing_target(self):
        numbers = [1, 2, 10, 20, 30]
        target = 50
        low = 0
        high = len(numbers) - 1

        expected = -1 
        self.assertEqual(
            binary_search_iterative(numbers, target), expected
        )
        self.assertEqual(
            binary_search_recursive(numbers, target, low, high), expected
        )


if __name__ == "__main__":
    unittest.main()
