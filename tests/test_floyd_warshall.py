import unittest

from my_algorithms.floyd_warshall_algorithm import floyd_warshall 


class TestFloydWarshall(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "A": {"B": 2, "C": 1},
            "B": {"A": 1, "C": 7},
            "C": {"A": 4, "B": 5}
        }

    def test_negative_weight_raises(self):
        graph = {
            "A": {"B": 1},
            "B": {"C": -2},
            "C": {"A": -2}
        }

        with self.assertRaisesRegex(ValueError, "negative-weight cycle"):
            floyd_warshall(graph)

    def test_positive_weight_is_accepted(self):
        expected = {
            "A": {"A": 0, "B": 2, "C": 1},
            "B": {"A": 1, "B": 0, "C": 2},
            "C": {"A": 4, "B": 5, "C": 0}
        }

        self.assertEqual(floyd_warshall(self.graph), expected)


if __name__ == "__main__":
    unittest.main()
