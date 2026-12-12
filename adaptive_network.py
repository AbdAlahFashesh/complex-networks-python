#Abd Alah Fashesh/ 100001721/ 6/11/2025
import networkx as nx
import matplotlib.pyplot as plt
import random
import numpy as np
from collections import Counter

N = 100
T = 700
N_t = 10
G = nx.gnp_random_graph(N, p=0.05)

for u, v in G.edges():
    G[u][v]['weight'] = random.uniform(0.3, 0.8)

for t in range(T):
    edges = list(G.edges(data=True))

    if len(edges) < N_t:
        break

    weights = np.array([attr['weight'] for (_, _, attr) in edges])
    probs = weights / weights.sum()
    chosen_edges = np.random.choice(len(edges), size=N_t, replace=False, p=probs)

    for idx in chosen_edges:
        u, v, data = edges[idx]
        w = data['weight']

        G.remove_edge(u, v)

        new_v = random.choice([node for node in G.nodes if node != u and not G.has_edge(u, node)])
        G.add_edge(u, new_v, weight=w)

degrees = [deg for _, deg in G.degree()]
degree_counts = Counter(degrees)
x, y = zip(*sorted(degree_counts.items()))

plt.figure(figsize=(8, 5))
plt.bar(x, y, color='orange')
plt.xlabel("Degree")
plt.ylabel("Number of Nodes")
plt.title("Degree Distribution after T = 700 time steps")
plt.grid(True)
plt.show()
