"""Every vertex -> every other vertex."""
import math

graph = {
    "A": {"B": 3, "D": 7},
    "B": {"A": 8, "C": 2},
    "C": {"A": 5, "D": 1},
    "D": {}
}


def floyd_warshall(graph):
    # Initialization
    result = {}
    for node in graph:
        result[node] = {}

        for dest in graph:
            if node == dest:
                result[node][dest] = 0
            else:
                result[node][dest] = graph[node].get(dest, math.inf)

    # The outer loop must be 'intermediate' because we complete each stage 
    # before moving to the next one.
    for intermediate in graph:  
        for start in graph:
            for stop in graph:
                if result[start][stop] > result[start][intermediate] + result[intermediate][stop]:
                    result[start][stop] = (
                        result[start][intermediate] + result[intermediate][stop]
                    )

    for node in graph:
        if result[node][node] < 0:
            raise ValueError("graph contains a negative-weight cycle")

    return result


if __name__ == "__main__":
    print("\n", "=" * 10, "Result", "=" * 10)
    distances = floyd_warshall(graph)
    print(distances)
    print()