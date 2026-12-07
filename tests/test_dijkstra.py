import unittest
import math

from my_algorithms.dijkstra_implementation import dijkstra, get_path 


class TestDijkstra(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "A": {"B": 4, "C": 2},
            "B": {"A": 4, "C": 1, "D": 5},
            "C": {"A": 2, "B": 1, "D": 8, "E": 10},
            "D": {"B": 5, "C": 8, "E": 2},
            "E": {"C": 10, "D": 2}
        }

    def test_shortest_distances(self):
        distances, _ = dijkstra(self.graph, "A")
        expected = {
            "A": 0,
            "B": 3,
            "C": 2,
            "D": 8,
            "E": 10,
        }

        self.assertEqual(distances, expected)

    def test_shortest_path(self):
        _, previous = dijkstra(self.graph, "A")
        path = get_path(previous, "E", "A")
        expected = ["A", "C", "B", "D", "E"]

        self.assertEqual(path, expected)

    def test_disconnected_graph(self):
        graph = {
            "A": {"B": 2},
            "B": {"A": 2},
            "C": {},
        }

        distances, previous = dijkstra(graph, "A")

        self.assertEqual(distances["C"], math.inf)
        self.assertEqual(get_path(previous, "C", "A"), [])

    def test_shorter_path_replaces_previous_path(self):
        graph = {
            "A": {"B": 10, "C": 1},
            "B": {},
            "C": {"B": 1},
        }

        distances, previous = dijkstra(graph, "A")

        self.assertEqual(distances["B"], 2)
        self.assertEqual(get_path(previous, "B", "A"), ["A", "C", "B"])

    def test_invalid_start_node(self):
        with self.assertRaises(ValueError):
            dijkstra(self.graph, "Z")


if __name__ == "__main__":
    unittest.main()
