import networkx as nx
import matplotlib.pyplot as plt
import random

m = 15
n = 5
split_row = 6
red_per_component = 5

G = nx.Graph()

for i in range(m):
    for j in range(n):
        node = i * n + j
        G.add_node(node)


        if j < n - 1:
            G.add_edge(node, node + 1)


        if i < m - 1 and i != split_row:
            G.add_edge(node, node + n)


        if i < m - 1 and j < n - 1 and i != split_row:
            G.add_edge(node, node + n + 1)


component1_nodes = [i * n + j for i in range(split_row + 1) for j in range(n)]
component2_nodes = [i * n + j for i in range(split_row + 1, m) for j in range(n)]

red_nodes_c1 = random.sample(component1_nodes, red_per_component)
red_nodes_c2 = random.sample(component2_nodes, red_per_component)
red_nodes = red_nodes_c1 + red_nodes_c2


connector_edges = list(zip(red_nodes_c1[:5], red_nodes_c2[:5]))
for u, v in connector_edges:
    G.add_edge(u, v)

pos = {}
for i in range(m):
    for j in range(n):
        node = i * n + j
        pos[node] = (j + 0.5 * i, -i)

node_colors = ['red' if node in red_nodes else 'lightblue' for node in G.nodes]
plt.figure(figsize=(15, 6))
normal_edges = [e for e in G.edges if e not in connector_edges]
nx.draw_networkx_edges(G, pos, edgelist=normal_edges, edge_color='gray')
nx.draw_networkx_edges(G, pos, edgelist=connector_edges, edge_color='red', style='dashed', width=2)
nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=450)
nx.draw_networkx_labels(G, pos, font_size=7, font_weight='bold')

plt.title("Two Slanted Lattices with Impurities and Red-Red Connections", fontsize=13)
plt.axis('off')
plt.tight_layout()
plt.show()

