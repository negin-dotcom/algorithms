"""Similar to Dijkstra but can handle negative edge weights."""
import math

graph = {
    "A": {"B": 4, "C": 5},
    "B": {"C": -3, "D": 6},
    "C": {"D": 2, "E": 4},
    "D": {"E": -2},
    "E": {}
}

def bellman_ford(graph, start):
    if start not in graph:
        raise ValueError(f"{start} not in graph")

    result = {
        node: 0 if node == start else math.inf
                for node in graph
    }

    for _ in range(len(graph) - 1):
        for node in graph:
            if result[node] == math.inf:
                continue 

            for next_node, weight in graph[node].items():
                if result[next_node] > result[node] + weight:
                    result[next_node] = result[node] + weight

    # Detect unreachable negative-weight cycles
    for node in graph:
        if result[node] == math.inf:
            continue 

        for next_node, weight in graph[node].items():
            if result[next_node] > result[node] + weight:
                raise ValueError("graph contaons a negative-weight cycle")

    return result



if __name__ == "__main__":
    result = bellman_ford(graph, "A")
    print("\n", "=" * 10, "Result", "=" * 10)
    print(result)
    print()