import unittest

from my_algorithms.binary_search_tree_implementation import BinarySearchTree 

VALUES: int = [10, 5, 15, 3, 7]

class TestBinarySearchTree(unittest.TestCase):
    def test_insert_root(self):
        bst = BinarySearchTree()
        bst.insert(10)

        self.assertEqual(bst.root.value, 10)
        self.assertIsNone(bst.root.left) 
        self.assertIsNone(bst.root.right) 

    def test_insert_left_and_right(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.insert(5)
        bst.insert(15)

        self.assertEqual(bst.root.value, 10)
        self.assertEqual(bst.root.left.value, 5)
        self.assertEqual(bst.root.right.value, 15)

    def test_insert_duplicate(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.insert(10)

        self.assertEqual(bst.root.value, 10)
        self.assertIsNone(bst.root.left) 
        self.assertIsNone(bst.root.right) 

    def test_search_existing_value(self):
        bst = BinarySearchTree()

        for value in VALUES:
            bst.insert(value)

        target = 7
        node = bst.search(target)

        self.assertIsNotNone(node)
        self.assertEqual(node.value, target)

    def test_search_nonexistent_value(self):
        bst = BinarySearchTree()
        bst.insert(10)

        target = 0
        node = bst.search(target)

        self.assertIsNone(node)

    def test_search_empty_tree(self):
        bst = BinarySearchTree()

        target = 0
        node = bst.search(target)

        self.assertIsNone(node)

    def test_contains_existing_value(self):
        bst = BinarySearchTree()

        for value in VALUES:
            bst.insert(value)

        self.assertTrue(bst.contains(5))

    def test_contains_nonexistent_value(self):
        bst = BinarySearchTree()
        bst.insert(10)

        self.assertFalse(bst.contains(0))

    def test_contains_empty_tree(self):
        bst = BinarySearchTree()

        self.assertFalse(bst.contains(0))

    def test_min_value(self):
        bst = BinarySearchTree()

        for value in VALUES:
            bst.insert(value)

        expected = min(VALUES)
        self.assertEqual(bst.min_value(), expected)

    def test_min_value_empty_tree(self):
        bst = BinarySearchTree()

        with self.assertRaisesRegex(ValueError, "empty"):
            bst.min_value()

    def test_min_value_single_node(self):
        bst = BinarySearchTree()
        bst.insert(10)

        self.assertEqual(bst.min_value(), 10)

    def test_max_value(self):
        bst = BinarySearchTree()

        for value in VALUES:
            bst.insert(value)

        expected = max(VALUES)
        self.assertEqual(bst.max_value(), expected)

    def test_max_value_empty_tree(self):
        bst = BinarySearchTree()

        with self.assertRaisesRegex(ValueError, "empty"):
            bst.max_value()

    def test_max_value_single_node(self):
        bst = BinarySearchTree()
        bst.insert(10)

        self.assertEqual(bst.max_value(), 10)

    def test_inorder(self):
        bst = BinarySearchTree()

        for value in VALUES:
            bst.insert(value)

        expected = [3, 5, 7, 10, 15]
        self.assertEqual(bst.inorder_traversal(), expected)

    def test_inorder_empty_tree(self):
        bst = BinarySearchTree()

        expected = []
        self.assertEqual(bst.inorder_traversal(), expected)

    def test_inorder_single_node(self):
        bst = BinarySearchTree()
        bst.insert(10)

        expected = [10]
        self.assertEqual(bst.inorder_traversal(), expected)

    def test_preorder(self):
        bst = BinarySearchTree()

        for value in VALUES:
            bst.insert(value)

        expected = [10, 5, 3, 7, 15]
        self.assertEqual(bst.preorder_traversal(), expected)

    def test_preorder_empty_tree(self):
        bst = BinarySearchTree()

        expected = []
        self.assertEqual(bst.preorder_traversal(), expected)

    def test_preorder_single_node(self):
        bst = BinarySearchTree()
        bst.insert(10)

        expected = [10]
        self.assertEqual(bst.preorder_traversal(), expected)

    def test_postorder(self):
        bst = BinarySearchTree()

        for value in VALUES:
            bst.insert(value)

        expected = [3, 7, 5, 15, 10]
        self.assertEqual(bst.postorder_traversal(), expected)

    def test_postorder_empty_tree(self):
        bst = BinarySearchTree()

        expected = []
        self.assertEqual(bst.postorder_traversal(), expected)

    def test_postorder_single_node(self):
        bst = BinarySearchTree()
        bst.insert(10)

        expected = [10]
        self.assertEqual(bst.postorder_traversal(), expected)
        

if __name__ == "__main__":
    unittest.main()
