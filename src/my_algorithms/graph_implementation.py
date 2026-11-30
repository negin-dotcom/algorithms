from my_algorithms.queue_implementation import Queue
from my_algorithms.stack_implementation import Stack


graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D"],
}


def dfs_recursive(graph, start, seen=None):
    if seen is None:
        seen = set()
    seen.add(start)
    print(f"Node -> {start}")
    
    for child in graph[start]:
        if child not in seen:
            dfs_recursive(graph, child, seen)


def dfs_iterative(graph, start):
    seen = set()
    stack = Stack(max_size=len(graph))
    stack.push(start)

    while not stack.is_empty():
        node = stack.pop()
        if node in seen:
            continue 
        seen.add(node)
        print(f"Node -> {node}")

        for child in reversed(graph[node]):
            if child not in seen:
                stack.push(child)


def bfs_recursive(graph, queue, seen):
    if not queue: return 

    while not queue.is_empty():
        node = queue.dequeue()
        print(f"Node -> {node}")
        for child in graph[node]:
            if child not in seen:
                seen.add(child)
                queue.enqueue(child)
        bfs_recursive(graph, queue, seen)


def bfs_iterative(graph, queue, seen):
    while not queue.is_empty():
        node = queue.dequeue()
        print(f"Node -> {node}")

        for child in graph[node]:
            if child not in seen:
                seen.add(child)
                queue.enqueue(child)


if __name__ == "__main__":
    print(f"{'=' * 10} Recursive DFS Result {'=' * 10}")
    dfs_iterative(graph, "A")
    print()

    print(f"{'=' * 10} Iterative DFS Result {'=' * 10}")
    dfs_iterative(graph, "A")
    print()

    print(f"{'=' * 10} Recursive BFS Result {'=' * 10}")
    queue = Queue(max_size=len(graph))
    queue.enqueue("A")
    bfs_recursive(graph, queue, {"A"})
    print()

    print(f"{'=' * 10} Recursive BFS Result {'=' * 10}")
    queue = Queue(max_size=len(graph))
    queue.enqueue("A")
    bfs_iterative(graph, queue, {"A"})
    print()
