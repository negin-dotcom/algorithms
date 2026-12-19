import unittest

from my_algorithms.dynamic_array_implementation import DynamicArray 


class TestDynamicArray(unittest.TestCase):
    def test_initialization(self):
        da = DynamicArray()

        self.assertEqual(da.length(), 0)
        self.assertEqual(da.capacity, 4)

    def test_custom_capacity(self):
        da = DynamicArray(capacity=10)

        self.assertEqual(da.length(), 0)
        self.assertEqual(da.capacity, 10)

    def test_append_one(self):
        da = DynamicArray()

        da.append(10)

        self.assertEqual(da.length(), 1)
        self.assertEqual(da.capacity, 4)
        self.assertEqual(da.get_item(0), 10)

    def test_append_multiple(self):
        da = DynamicArray()

        da.append(10)
        da.append(20)
        da.append(30)

        self.assertEqual(da.length(), 3)
        self.assertEqual(da.capacity, 4)
        self.assertEqual(da.get_item(0), 10)
        self.assertEqual(da.get_item(1), 20)
        self.assertEqual(da.get_item(2), 30)

    def test_append_triggers_resize(self):
        da = DynamicArray(capacity=2)

        da.append(10)
        da.append(20)

        self.assertEqual(da.length(), 2)
        self.assertEqual(da.capacity, 2)

        da.append(30)

        self.assertEqual(da.length(), 3)
        self.assertEqual(da.capacity, 4)   # 2 * 2
        self.assertEqual(da.get_item(2), 30)

    def test_set_item(self):
        da = DynamicArray()

        da.append(10)
        da.set_item(0, 20)

        self.assertEqual(da.get_item(0), 20)

    def test_set_item_invalid_index(self):
        da = DynamicArray()

        with self.assertRaisesRegex(IndexError, "index out of range"):
            da.set_item(0, 10)

    def test_repr(self):
        da = DynamicArray()

        da.append(10)
        da.append(20)

        self.assertEqual(repr(da), "DynamicArray([10, 20])")


if __name__ == "__main__":
    unittest.main()
