"""Minimum Spanning Tree"""

graph = {
    "A": {"B": 4, "C": 3},
    "B": {"A": 4, "C": 1, "D": 2},
    "C": {"A": 3, "B": 1, "D": 4},
    "D": {"B": 2, "C": 4}
}


class DisjointSet:
    def __init__(self, nodes):
        self.parent = {node: node for node in nodes}
        self.rank = {node: 0 for node in nodes}

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return 


        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b

        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a 

        else:
            self.parent[root_b] = root_a 
            self.rank[root_a] += 1


def convert_graph_into_a_sorted_list_of_unique_edges(graph):
    result = []
    for node in graph:
        for next_node, weight in graph[node].items():

            # "A" < "B" 
            # >>> True

            # "B" < "A"
            # >>> False
            if node < next_node:
                result.append((node, next_node, weight))

    result.sort(key=lambda edge: edge[2])   # sort by the weights

    return result


def kruskal(graph):
    sorted_edges_list = convert_graph_into_a_sorted_list_of_unique_edges(graph)
    disjoint_set = DisjointSet(graph.keys())
    mst = []

    for node_a, node_b, weight in sorted_edges_list:
        if disjoint_set.find(node_a) != disjoint_set.find(node_b):
            mst.append((node_a, node_b, weight))
            disjoint_set.union(node_a, node_b)

            # In a graph with `V` vertices, an MST contains exactly `V - 1` edges.
            if len(mst) == len(graph) - 1:   
                break

    if len(mst) != len(graph) - 1:   
        raise ValueError("graph is disconnected")

    total_weight = sum(weight for _, _, weight in mst)

    return mst, total_weight


if __name__ == "__main__":
    result, total_weight = kruskal(graph)
    print("\n", "=" * 10, "Result", "=" * 10)
    print(result)
    print("\n", "=" * 10, "Total Weight", "=" * 10)
    print(total_weight)