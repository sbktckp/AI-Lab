"""
Lab 2, Q2.5  Visualise the route with NetworkX

Idea: Draw the map as a graph and colour a shortest route red. NetworkX finds
it with shortest_path, which is BFS underneath. Several routes are 6 roads
long, so it may pick a different one from 2.1. Saves output/2.5_route.png.

Output
  Route: ['A', 'B', 'G', 'M', 'R', 'S', 'T']
"""
import os
import matplotlib
matplotlib.use("Agg")                # save the file, do not open a window
import matplotlib.pyplot as plt
import networkx as nx

roads = "A-B B-C C-D D-E F-G H-I I-J K-L L-M M-N N-O P-Q Q-R R-S S-T " \
        "A-F B-G C-H D-I E-J F-K G-L H-M I-N J-O K-P L-Q M-R N-S O-T H-N G-M"
g = nx.Graph(r.split("-") for r in roads.split())
pos = {n: (i, 3 - r) for r, row in enumerate(["ABCDE", "FGHIJ", "KLMNO", "PQRST"])
       for i, n in enumerate(row)}

route = nx.shortest_path(g, "A", "T")        # 6 roads, the same length 2.1 finds
print("Route:", route)

os.makedirs("output", exist_ok=True)
nx.draw(g, pos, with_labels=True, node_color="white", edgecolors="black")
nx.draw_networkx_nodes(g, pos, nodelist=route, node_color="#e03131")
nx.draw_networkx_edges(g, pos, edgelist=list(zip(route, route[1:])), edge_color="#e03131", width=3)
plt.savefig("output/2.5_route.png")
