import unittest

from my_algorithms.linear_search_implementation import linear_search


class TestLinearSearch(unittest.TestCase):
    def setUp(self):
        self.numbers = [10, 20, 30]

    def test_element_exists_and_index_is_returned(self):
        target = 20
        expected = 1
        self.assertEqual(linear_search(self.numbers, target), expected)

    def test_element_exists_at_beginning_and_index_is_returned(self):
        target = 10
        expected = 0
        self.assertEqual(linear_search(self.numbers, target), expected)

    def test_element_exists_at_end_and_index_is_returned(self):
        target = 30
        expected = 2
        self.assertEqual(linear_search(self.numbers, target), expected)

    def test_element_is_missing(self):
        target = 40
        expected = -1
        self.assertEqual(linear_search(self.numbers, target), expected)

    def test_empty_list(self):
        target = 10
        expected = -1 
        self.assertEqual(linear_search([], target), expected)

    def test_duplicate_elements(self):
        numbers = [10, 20, 20, 30]
        target = 20
        expected = 1
        self.assertEqual(linear_search(numbers, target), expected)


if __name__ == "__main__":
    unittest.main()
