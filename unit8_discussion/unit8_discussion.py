"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
- Use a queue to manage traversal order.
- Track visited nodes to prevent revisiting nodes.
- Visit nodes level by level.
- Return the order in which nodes were visited.

    Add comments explaining:
- Why a queue is used.
- Why neighbors are added to the queue.
- How BFS differs from depth-first traversal.
    """

    # Safely handle an empty graph, a missing start node, or a start node with no entry
    if not graph or start not in graph:
        return []

    # Track visited nodes in a set so each node is processed once and cycles/shared links don't loop
    visited = {start}

    # A FIFO queue (deque) is used so nodes are visited in first-in, first-out order—exploring
    # all immediate (level-1) neighbors before moving to level-2 nodes, unlike depth-first traversal
    # (which uses a stack or recursion to follow one branch as deep as possible before backtracking).
    queue = deque([start])
    visit_order = []

    while queue:
        current = queue.popleft()
        visit_order.append(current)

        # Neighbors are added to the back of the queue so they are scheduled for exploration
        # in the order discovered, preserving breadth-first (layer-by-layer) distance from start.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visit_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Nodes represent streaming users/profiles and content items in a recommendation network;
    # undirected edges represent shared viewing preferences or related recommendation links.
    recommendation_graph = {
        "Alex": ["Maya", "Sci-Fi Hub", "Liam"],
        "Maya": ["Alex", "Sci-Fi Hub", "Indie Drama"],
        "Liam": ["Alex", "Sports Night", "Noah"],
        "Sci-Fi Hub": ["Alex", "Maya", "Cyber Odyssey"],
        "Indie Drama": ["Maya", "Quiet Harbor"],
        "Sports Night": ["Liam", "Noah"],
        "Noah": ["Liam", "Sports Night"],
        "Cyber Odyssey": ["Sci-Fi Hub"],
        "Quiet Harbor": ["Indie Drama"],
    }

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")
    for node, neighbors in recommendation_graph.items():
        print(f"  {node} -> {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    # BFS visits "Alex" first (level 0), then immediate neighbors ("Maya", "Sci-Fi Hub", "Liam"
    # at level 1), then unvisited neighbors of those nodes ("Indie Drama", "Cyber Odyssey",
    # "Sports Night", "Noah" at level 2), and finally level-3 nodes ("Quiet Harbor").
    start_node = "Alex"
    initial_order = bfs(recommendation_graph, start_node)

    # Add a new node ("Elena") and connect it to "Alex" and "Quiet Harbor" to show updated reachability
    recommendation_graph["Elena"] = ["Alex", "Quiet Harbor"]
    recommendation_graph["Alex"].append("Elena")
    recommendation_graph["Quiet Harbor"].append("Elena")
    updated_order = bfs(recommendation_graph, start_node)

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")
    print(f"Starting from '{start_node}', initial BFS order: {initial_order}")
    print(f"After adding node 'Elena' and edges to 'Alex' and 'Quiet Harbor':")
    print(f"  Elena -> {recommendation_graph['Elena']}")
    print(f"  Quiet Harbor -> {recommendation_graph['Quiet Harbor']}")
    print(f"  Updated BFS order from '{start_node}': {updated_order}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    # Edge Case 1: Missing start node — bfs safely returns [] without raising a KeyError.
    missing_start = "UnknownUser"
    missing_result = bfs(recommendation_graph, missing_start)

    # Edge Case 2: Disconnected component — starting in an isolated cluster only visits nodes
    # reachable within that connected component and never crosses into disconnected nodes.
    disconnected_graph = {
        "UserA": ["Show1"],
        "Show1": ["UserA"],
        "IsolatedUser": ["IsolatedShow"],
        "IsolatedShow": ["IsolatedUser"],
    }
    disconnected_result = bfs(disconnected_graph, "UserA")

    # Edge Case 3: Empty graph — bfs safely returns [] immediately without errors.
    empty_result = bfs({}, "Alex")

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")
    print(f"1. Missing start node ('{missing_start}'): {missing_result} -> Safely returns empty list.")
    print(
        f"2. Disconnected graph from 'UserA': {disconnected_result} -> "
        "Only visits the connected component ('UserA', 'Show1') and skips isolated nodes."
    )
    print(f"3. Empty graph from 'Alex': {empty_result} -> Safely returns empty list.")


if __name__ == "__main__":
    main()
