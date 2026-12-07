import math 
import heapq

graph = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 8, "E": 10},
    "D": {"B": 5, "C": 8, "E": 2},
    "E": {"C": 10, "D": 2}
}

def get_path(previous, node, start):
    if node != start and previous[node] is None:
        return []

    path = []

    while node is not None:
        path.append(node)
        node = previous[node]

    path.reverse()

    return path


def dijkstra(graph, start):
    if start not in graph:
        raise ValueError(f"Starting node '{start}' does not exist")

    # Initialization
    result: dict[str, int | float] = {
        node: 0 if node == start else math.inf
        for node in graph
    }

    queue = []
    heapq.heappush(queue, (0, start))

    previous = {node: None for node in graph}

    while queue:
        current_distance, current_node = heapq.heappop(queue)
        if current_distance > result[current_node]:
            continue
        else:
            for node, weight in graph[current_node].items():
                new_distance = current_distance + weight
                if new_distance < result[node]:
                    result[node] = new_distance
                    previous[node] = current_node
                    heapq.heappush(queue, (new_distance, node))

    return result, previous


if __name__ == "__main__":
    distances, previous = dijkstra(graph, "A")
    print(distances)
    print(get_path(previous, "E", "A"))
