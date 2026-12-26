import unittest

from my_algorithms.hash_table_implementation import HashTable 


class TestHashTable(unittest.TestCase):
    def test_init(self):
        hs = HashTable()

        self.assertEqual(hs.size, 0) 
        self.assertEqual(len(hs.storage), 8) 

    def test_custom_capacity(self):
        hs = HashTable(capacity=10)
        
        self.assertEqual(hs.size, 0) 
        self.assertEqual(len(hs.storage), 10) 

    def test_invalid_capacity(self):
        for value in [0, -1]:
            with (
                self.subTest(value=value),
                self.assertRaisesRegex(ValueError, "positive"),
            ):
                hs = HashTable(capacity=value)

    def test_hash_returns_valid_index(self):
        hs = HashTable()

        for key in [10, -5, 100, 0]:
            index = hs._hash(key)

            self.assertGreaterEqual(index, 0)
            self.assertLess(index, len(hs.storage))

    def test_hash_with_string(self):
        hs = HashTable()
        index = hs._hash("hello")

        self.assertIn(index, range(len(hs.storage)))

    def test_put_new_key(self):
        hs = HashTable()
        hs.put("name", "John")
        index = hs._hash("name")

        self.assertEqual(hs.storage[index][0], ("name", "John"))
        self.assertEqual(hs.size, 1)

    def test_put_multiple_keys(self):
        hs = HashTable()
        hs.put("name", "John")
        hs.put("age", 25)
        
        self.assertEqual(hs.size, 2)

    def test_put_update_existing_key(self):
        hs = HashTable()
        hs.put("name", "John")
        hs.put("name", "Bob")

        index = hs._hash("name")
    
        self.assertEqual(hs.storage[index][0], ("name", "Bob"))
        self.assertEqual(hs.size, 1)

    def test_put_collision(self):
        hs = HashTable()
        hs._hash = lambda key: 0

        hs.put("name", "John")
        hs.put("age", 25)

        self.assertEqual(
            hs.storage[0],
            [("name", "John"), ("age", 25)]
        )
        self.assertEqual(hs.size, 2)

    def test_get_existing_key(self):
        hs = HashTable()
        hs.put("name", "John")

        self.assertEqual(hs.get("name"), "John")

    def test_get_missing_key(self):
        hs = HashTable()
        hs.put("name", "John")

        with self.assertRaises(KeyError):
            hs.get("age")

    def test_get_none_value(self):
        hs = HashTable()
        hs.put("name", None)

        self.assertIsNone(hs.get("name"))

    def test_get_collision(self):
        hs = HashTable()
        hs._hash = lambda key: 0

        hs.put("name", "John")
        hs.put("age", 25)

        self.assertEqual(hs.get("name"), "John")

    def test_remove_existing_key(self):
        hs = HashTable()
        hs.put("name", "John")
        removed_value = hs.remove("name")

        self.assertEqual(removed_value, "John")
        self.assertEqual(hs.size, 0)

    def test_remove_missing_key(self):
        hs = HashTable()

        with self.assertRaises(KeyError):
            hs.remove("unknown")

    def test_remove_none_value(self):
        hs = HashTable()
        hs.put("name", None)
        removed_value = hs.remove("name")

        self.assertIsNone(removed_value)
        self.assertEqual(hs.size, 0)

    def test_remove_collision(self):
        hs = HashTable()
        hs._hash = lambda key: 0

        hs.put("name", "John")
        hs.put("age", 25)

        hs.remove("name")

        self.assertEqual(hs.storage[0], [("age", 25)])
        self.assertEqual(hs.get("age"), 25)
        self.assertEqual(hs.size, 1)

    def test_contains_existing_key(self):
        hs = HashTable()
        hs.put("name", "John")

        self.assertTrue(hs.contains("name"))

    def test_contains_missing_key(self):
        hs = HashTable()

        self.assertFalse(hs.contains("unknown"))

    def test_contains_none_value(self):
        hs = HashTable()
        hs.put("name", None)

        self.assertTrue(hs.contains("name"))

    def test_contains_collision(self):
        hs = HashTable()
        hs._hash = lambda key: 0

        hs.put("name", "John")
        hs.put("age", 25)

        self.assertTrue(hs.contains("name"))
        self.assertTrue(hs.contains("age"))

    def test_contains_operator(self):
        hs = HashTable()
        hs.put("name", "John")

        self.assertIn("name", hs)
        self.assertNotIn("age", hs)

    def test_length(self):
        hs = HashTable()
        hs.put("name", "John")

        self.assertEqual(len(hs), 1)

        hs.remove("name")
        self.assertEqual(len(hs), 0)

    def test_load_factor(self):
        hs = HashTable()
        self.assertEqual(hs.load_factor, 0)

        hs.put("name", "John")
        self.assertEqual(hs.load_factor, 0.125)

    def test_resize(self):
        hs = HashTable()
        hs.put("name", "John")
        hs.put("age", 25)
        hs.put("city", "Berlin")

        hs.resize(16)

        self.assertEqual(len(hs.storage), 16)
        self.assertEqual(len(hs), 3)
        self.assertEqual(hs.get("name"), "John")
        self.assertEqual(hs.get("age"), 25)
        self.assertEqual(hs.get("city"), "Berlin")

    def test_resize_empty_hash_table(self):
        hs = HashTable()
        hs.resize(16)

        self.assertEqual(len(hs.storage), 16)
        self.assertEqual(len(hs), 0)

    def test_resize_invalid_capacity(self):
        hs = HashTable()

        for new_capacity in [0, -1]:
            with (
                self.subTest(new_capacity=new_capacity),
                self.assertRaisesRegex(ValueError, "positive"),
            ):
                hs.resize(new_capacity)

    def test_automatic_resize(self):
        hs = HashTable(capacity=4)

        hs.put("a", 1)
        hs.put("b", 2)
        hs.put("c", 3)

        self.assertEqual(len(hs.storage), 4)

        hs.put("d", 4)

        self.assertEqual(len(hs.storage), 8)
        self.assertEqual(len(hs), 4)

    def test_automatic_resize_preserve_entries(self):
        hs = HashTable(capacity=4)

        expected = {
            "name": "John",
            "age": 25,
            "city": "Berlin",
            "country": "Germany",
        }

        for key, value in expected.items():
            hs.put(key, value)

        for key, value in expected.items():
            self.assertEqual(hs.get(key), value)

    def test_update_does_not_trigger_resize(self):
        hs = HashTable(capacity=4)
        
        hs.put("a", 1)
        hs.put("b", 2)
        hs.put("c", 3)

        hs.put("a", 4)

        self.assertEqual(len(hs.storage), 4)
        self.assertEqual(len(hs), 3)
        self.assertEqual(hs.get("a"), 4)


if __name__ == "__main__":
    unittest.main()
