"""
0.j Graph as an adjacency list

Aim: represent a graph as an adjacency list and print the neighbours of every
node.

Method: a dictionary maps each node to the list of nodes it is joined to.
Printing the neighbours is one loop over the dictionary. The graph here is
undirected, so every edge has to appear in BOTH lists, B in A's list and A in
B's. The program checks that, since a one sided entry is the usual mistake
and turns an undirected graph into a directed one without any error.

An adjacency list stores V + 2E entries for V nodes and E edges, against V*V
for an adjacency matrix, which is why it is the normal choice for the sparse
graphs search problems produce. Lab 2 builds its city map the same way.

The graph is also drawn with NetworkX and saved to output/0.j_graph.png.
"""
import os

import matplotlib

if os.name != "nt" and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx

GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}


def check_undirected(graph):
    for node, neighbours in graph.items():
        for nbr in neighbours:
            if node not in graph.get(nbr, []):
                raise ValueError(f"edge {node}-{nbr} is only listed under {node}")


def main():
    check_undirected(GRAPH)

    print("Neighbours of every node\n")
    for node, neighbours in GRAPH.items():
        print(f"  {node} -> {', '.join(neighbours)}")

    edges = sum(len(n) for n in GRAPH.values()) // 2
    print(f"\nNodes: {len(GRAPH)}   Edges: {edges}")
    print("Degree of each node: " + ", ".join(f"{n}={len(v)}" for n, v in GRAPH.items()))

    G = nx.Graph()
    for node, neighbours in GRAPH.items():
        for nbr in neighbours:
            G.add_edge(node, nbr)

    os.makedirs("output", exist_ok=True)
    plt.figure(figsize=(5, 4))
    nx.draw(G, nx.spring_layout(G, seed=7), with_labels=True,
            node_color="skyblue", node_size=900, font_weight="bold")
    plt.title("Graph from the adjacency list")
    plt.savefig("output/0.j_graph.png", bbox_inches="tight")
    print("\nImage saved to output/0.j_graph.png")
    if matplotlib.get_backend().lower() != "agg":
        plt.show()


if __name__ == "__main__":
    main()
