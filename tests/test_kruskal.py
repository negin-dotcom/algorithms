import unittest

from my_algorithms.kruskal_implementation import kruskal


class TestKruskal(unittest.TestCase):
    def test_kruskal_returns_minimum_spanning_tree(self):
        graph = {
            "A": {"B": 4, "C": 3},
            "B": {"A": 4, "C": 1, "D": 2},
            "C": {"A": 3, "B": 1, "D": 4},
            "D": {"B": 2, "C": 4}
        }

        mst, total_weight = kruskal(graph)

        expected = [("B", "C", 1), ("B", "D", 2), ("A", "C", 3)]

        self.assertEqual(mst, expected)
        self.assertEqual(total_weight, 6)

    def test_kruskal_with_disconnected_graph(self):
        graph = {
            "A": {"B": 4},
            "B": {"A": 4},
            "C": {"D": 2},
            "D": {"C": 2}
        }

        with self.assertRaisesRegex(ValueError, "disconnected"):
            kruskal(graph)
