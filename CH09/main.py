"""
Lab: "Cheapest Route" -- Weighted Graphs and Dijkstra's Algorithm

Part 1: Implement Dijkstra's algorithm.
Part 2: Compare BFS (fewest hops) vs Dijkstra (lowest cost).
Part 3: Demonstrate why negative weights break Dijkstra.
"""

from collections import deque

INFINITY = float("inf")


# ---------------------------------------------------------------------------
# PART 1: Weighted graphs and Dijkstra's algorithm
# ---------------------------------------------------------------------------

def find_lowest_cost_node(costs, processed):
    """
    Return the unprocessed node with the lowest cost.
    Return None if no reachable unprocessed node remains.
    """

    lowest_cost = INFINITY
    lowest_cost_node = None

    for node, cost in costs.items():
        if node not in processed and cost < lowest_cost:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node


def dijkstra(graph, start, finish):
    """
    Run Dijkstra's algorithm on a weighted graph.

    Returns:
        costs: Cheapest known cost to reach each node.
        parents: Previous node in the cheapest known route.
    """

    costs = {}
    parents = {}

    # Initialize every node with infinite cost and no parent.
    for node in graph:
        costs[node] = INFINITY
        parents[node] = None

    # Initialize the starting node's direct neighbors.
    for neighbor, weight in graph[start].items():
        costs[neighbor] = weight
        parents[neighbor] = start

    processed = []

    node = find_lowest_cost_node(costs, processed)

    while node is not None:
        cost = costs[node]
        neighbors = graph[node]

        # Check whether going through this node is cheaper.
        for neighbor, weight in neighbors.items():
            new_cost = cost + weight

            if new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node

        # The processed list prevents finalized nodes from being
        # selected repeatedly. Without it, the algorithm could
        # repeatedly process the same node and fail to terminate.
        processed.append(node)

        node = find_lowest_cost_node(costs, processed)

    return costs, parents


def build_path(parents, start, finish):
    """
    Reconstruct a path by following parent pointers backwards.
    """

    path = []
    node = finish

    while node is not None:
        path.append(node)
        node = parents.get(node)

    path.reverse()

    return path


# Book's warm-up graph
book_graph = {}
book_graph["start"] = {"a": 6, "b": 2}
book_graph["a"] = {"finish": 1}
book_graph["b"] = {"a": 3, "finish": 5}
book_graph["finish"] = {}


# ---------------------------------------------------------------------------
# PART 2: Fewest hops vs. lowest cost
# ---------------------------------------------------------------------------

def bfs_shortest_path(graph, start, finish):
    """
    BFS finds the path with the fewest edges (hops).
    """

    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    while queue:
        node = queue.popleft()

        if node == finish:
            break

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    path = []
    node = finish

    while node is not None:
        path.append(node)
        node = parents.get(node)

    path.reverse()

    return path


# Unweighted San Francisco map
sf_unweighted = {
    "twin_peaks": ["a", "c"],
    "a": ["b"],
    "b": ["golden_gate"],
    "c": ["d"],
    "d": ["e"],
    "e": ["golden_gate"],
    "golden_gate": [],
}


# Weighted San Francisco map
sf_weighted = {
    "twin_peaks": {"a": 10, "c": 3},
    "a": {"b": 10},
    "b": {"golden_gate": 10},
    "c": {"d": 3},
    "d": {"e": 3},
    "e": {"golden_gate": 3},
    "golden_gate": {},
}


# ---------------------------------------------------------------------------
# PART 3: Negative-weight edge breaks Dijkstra
# ---------------------------------------------------------------------------

trade_graph = {
    "start": {"a": 2, "b": 1},
    "a": {"b": -10},
    "b": {"finish": 5},
    "finish": {},
}


# ---------------------------------------------------------------------------
# MAIN DRIVER
# ---------------------------------------------------------------------------

def main():

    print("=== Part 1: Book's Start/A/B/Finish graph ===")

    costs, parents = dijkstra(book_graph, "start", "finish")

    print("Costs:", costs)
    print("Parents:", parents)

    path = build_path(parents, "start", "finish")

    print("Path:", " -> ".join(path))
    print()


    print("=== Part 2: Twin Peaks -> Golden Gate Bridge ===")

    bfs_path = bfs_shortest_path(
        sf_unweighted, "twin_peaks", "golden_gate"
    )

    print("BFS fewest-hops path:", " -> ".join(bfs_path))
    print("BFS hop count:", len(bfs_path) - 1)

    sf_costs, sf_parents = dijkstra(
        sf_weighted, "twin_peaks", "golden_gate"
    )

    dijkstra_path = build_path(
        sf_parents, "twin_peaks", "golden_gate"
    )

    print("Dijkstra lowest-cost path:", " -> ".join(dijkstra_path))
    print("Dijkstra total cost:", sf_costs["golden_gate"])

    # BFS defines shortest as the path with the fewest edges.
    # Dijkstra defines shortest as the path with the lowest total weight.
    # Therefore, the paths can be different even on the same map.

    print()


    print("=== Part 3: Negative-weight edge breaks Dijkstra ===")

    neg_costs, neg_parents = dijkstra(
        trade_graph, "start", "finish"
    )

    print("Costs:", neg_costs)
    print("Parents:", neg_parents)

    neg_path = build_path(
        neg_parents, "start", "finish"
    )

    print("Path:", " -> ".join(neg_path))
    print("Reported cost to finish:", neg_costs["finish"])
    print("True cheapest cost (by hand): 2 + (-10) + 5 = -3")

    # Node "b" gets processed too early because its direct cost from
    # start is 1, which is lower than the cost of reaching node "a".
    # Later, the negative edge from "a" makes the cost of "b" equal -8.
    # However, Dijkstra has already processed "b" and never recalculates
    # the cost of finish using this cheaper route. Negative weights break
    # Dijkstra's assumption that a processed node's cost is final.
    # Bellman-Ford is an algorithm that correctly handles negative weights.

    # Reflection:
    # In real routing software, edge costs can represent travel time,
    # tolls, distance, elevation, or data-transfer latency.
    # Changing the measurement changes the edge weights and therefore
    # can change the cheapest route, even when the algorithm stays the same.


if __name__ == "__main__":
    main()
