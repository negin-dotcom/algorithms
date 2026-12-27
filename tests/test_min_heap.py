import unittest

from my_algorithms.min_heap_implementation import MinHeap


class MinHeapTest(unittest.TestCase):
    def test_insert_into_empty_heap(self):
        min_heap = MinHeap()
        min_heap.insert(5)

        self.assertEqual(min_heap.heap, [5])


    def test_insert_smaller_element(self):
        min_heap = MinHeap()
        min_heap.insert(5)
        min_heap.insert(3)

        self.assertEqual(min_heap.heap, [3, 5]) 

    def test_insert_larger_element(self):
        min_heap = MinHeap()
        min_heap.insert(3)
        min_heap.insert(5)

        self.assertEqual(min_heap.heap, [3, 5])  

    def test_insert_multiple_elements(self):
        min_heap = MinHeap()

        for value in [5, 3, 8, 1, 2]:
            min_heap.insert(value)

        self.assertEqual(min_heap.heap, [1, 2, 8, 5, 3])

    def test_insert_duplicate_values(self):
        min_heap = MinHeap()

        for value in [5, 3, 3]:
            min_heap.insert(value)

        self.assertEqual(min_heap.heap, [3, 5, 3]) 

    def test_insert_negative_values(self):
        min_heap = MinHeap()
        
        for value in [-5, -10, 0]:
            min_heap.insert(value)

        self.assertEqual(min_heap.heap, [-10, -5, 0])

    def test_peek_empty_heap_raises(self):
        min_heap = MinHeap()

        with self.assertRaisesRegex(ValueError, "empty"):
            min_heap.peek()

    def test_peek_heap_with_one_element(self):
        min_heap = MinHeap()
        min_heap.insert(10)

        self.assertEqual(min_heap.peek(), 10)

    def test_peek_heap_with_multiple_elements(self):
        min_heap = MinHeap()
        
        for value in [5, 3, 8, 1, 2]:
            min_heap.insert(value)

        self.assertEqual(min_heap.peek(), 1)

    def test_peek_does_not_remove_element(self):
        min_heap = MinHeap()

        for value in [5, 3, 8]:
            min_heap.insert(value)

        original = min_heap.heap.copy()
        min_heap.peek()

        self.assertEqual(min_heap.heap, original)

    def test_extract_min_from_empty_heap_raises(self):
        min_heap = MinHeap()
        
        with self.assertRaisesRegex(ValueError, "empty"):
            min_heap.extract_min()

    def test_extract_min_from_one_element_heap(self):
        min_heap = MinHeap()
        min_heap.insert(10)

        returned_value = min_heap.extract_min()

        self.assertEqual(returned_value, 10)
        self.assertEqual(min_heap.heap, [])

    def test_extract_min(self):
        min_heap = MinHeap()
                
        for value in [5, 3, 8, 1, 2]:
            min_heap.insert(value)

        returned_value = min_heap.extract_min()
        
        self.assertEqual(returned_value, 1)
        self.assertEqual(min_heap.heap, [2, 3, 8, 5])

    def test_heap_property_after_extract_min(self):
        min_heap = MinHeap()

        for value in [10, 4, 15, 2, 8, 20, 1]:
            min_heap.insert(value)

        min_heap.extract_min()

        for i in range(len(min_heap.heap)):
            left = 2 * i + 1
            right = 2 * i + 2

            if left < len(min_heap.heap):
                self.assertLessEqual(
                    min_heap.heap[i], min_heap.heap[left]
                )

            if right < len(min_heap.heap):
                self.assertLessEqual(
                    min_heap.heap[i], min_heap.heap[right]
                )

    def test_heapify_empty_list(self):
        min_heap = MinHeap()
        min_heap.heapify([])

        self.assertEqual(min_heap.heap, [])

    def test_heapify_one_element(self):
        min_heap = MinHeap()
        min_heap.heapify([10])

        self.assertEqual(min_heap.heap, [10])

    def test_heapify_unordered_values(self):
        min_heap = MinHeap()
        min_heap.heapify([5, 3, 8, 1, 2])

        self.assertEqual(min_heap.heap, [1, 2, 8, 3, 5])

    def test_is_empty_returns_true(self):
        min_heap = MinHeap()

        self.assertTrue(min_heap.is_empty())

    def test_is_empty_returns_false(self):
        min_heap = MinHeap()
        min_heap.insert(10)

        self.assertFalse(min_heap.is_empty())

    def test_length(self):
        min_heap = MinHeap()
        min_heap.insert(10)
        min_heap.insert(5)
        min_heap.insert(2)

        self.assertEqual(len(min_heap), 3)

    def test_clear(self):
        min_heap = MinHeap()
        min_heap.insert(10)
        min_heap.insert(5)
        min_heap.insert(2)

        self.assertEqual(len(min_heap), 3)

        min_heap.clear()

        self.assertEqual(len(min_heap), 0)


if __name__ == "__main__":
    unittest.main()
