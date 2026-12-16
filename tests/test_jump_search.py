import unittest

from my_algorithms.jump_search_implementation import jump_search 


class TestJumpSearch(unittest.TestCase):
    def setUp(self):
        self.numbers = [10, 20, 30, 40, 50, 60, 70]

    def test_jump_search_with_empty_array(self):
        numbers = []
        target = 10
        expected = -1 
        self.assertEqual(jump_search(numbers, target), expected)

    def test_jump_search_with_one_element(self):
        numbers = [10]
        target = 10
        expected = 0
        self.assertEqual(jump_search(numbers, target), expected)

    def test_jump_search_with_one_element_but_target_not_found(self):
        numbers = [10]
        target = 20
        expected = -1
        self.assertEqual(jump_search(numbers, target), expected)

    def test_jump_search_with_target_not_in_numbers(self):
        target = 100
        expected = -1
        self.assertEqual(jump_search(self.numbers, target), expected)

    def test_jump_search_with_target_in_numbers(self):
        target = 40
        expected = 3
        self.assertEqual(jump_search(self.numbers, target), expected)

    def test_jump_search_with_target_at_beginning(self):
        target = 10
        expected = 0
        self.assertEqual(jump_search(self.numbers, target), expected)

    def test_jump_search_with_target_at_beginning(self):
        target = 70
        expected = 6
        self.assertEqual(jump_search(self.numbers, target), expected)

    def test_jump_search_with_target_smaller_than_all_elements(self):
        target = 5
        expected = -1
        self.assertEqual(jump_search(self.numbers, target), expected)


if __name__ == "__main__":
    unittest.main()
