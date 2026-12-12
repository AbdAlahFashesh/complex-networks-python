#Abd Alah Fashesh 100001721 ASSIG 1 17.05.2025

import networkx as nx
import random
import matplotlib.pyplot as plt

int_Nodes = 250
prob = 0.5
rate = 0.0005
steps = 10

G = nx.Graph()
G.add_nodes_from(range(int_Nodes))

for i in G.nodes():
    for j in G.nodes():
        if i < j and random.random() <= prob:
            G.add_edge(i, j, weight=round(random.uniform(0, 1), 3))

current_node_id = int_Nodes

for t in range(1, steps + 1):
    print(f"Time step {t}")
    N = G.number_of_nodes()
    prob_new_node = min(1.0, rate * (N ** 2))  # Cap at 1.0 to avoid errors

    if random.random() < prob_new_node:
        G.add_node(current_node_id)
        for node in G.nodes():
            if node != current_node_id and random.random() < prob:
                G.add_edge(current_node_id, node, weight=round(random.uniform(0, 1), 3))
        current_node_id += 1

pos = nx.spring_layout(G, seed=42)

plt.figure(figsize=(12, 12))
nx.draw_networkx_edges(G, pos, alpha=0.5, width=0.5, edge_color='grey')
nx.draw_networkx_nodes(G, pos, node_size=15, node_color='skyblue')

plt.title('Temporal Snapshot')
plt.axis('off')
plt.show()
