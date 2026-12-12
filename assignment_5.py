import networkx as nx
import matplotlib.pyplot as plt
import random

N = 100
T = 100
Nt = 10

G = nx.erdos_renyi_graph(N, 0.05)
for u, v in G.edges():
    weight = random.uniform(0.3, 0.8)
    G[u][v]['weight'] = weight

for step in range(T):
    selected_nodes = random.sample(list(G.nodes()), Nt)
    changes = []

    for node in selected_nodes:
        neighbors = list(G.neighbors(node))
        for neighbor in neighbors:
            if G.has_edge(node, neighbor):
                weight = G[node][neighbor]['weight']
                if random.random() < weight:
                    changes.append((node, neighbor, weight))

    for u, v, w in changes:
        if G.has_edge(u, v):
            G.remove_edge(u, v)
            new_node = random.choice([n for n in G.nodes() if n != u and not G.has_edge(u, n)])
            G.add_edge(u, new_node)
            G[u][new_node]['weight'] = w

degrees = [G.degree(n) for n in G.nodes()]
plt.hist(degrees, bins=range(min(degrees), max(degrees)+1), edgecolor='black')
plt.title("Degree Distribution After Network Evolution")
plt.xlabel("Degree")
plt.ylabel("Number of Nodes")
plt.grid(True)
plt.show()
