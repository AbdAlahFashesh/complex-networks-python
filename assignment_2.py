# Abd Alah Fashesh 100001721 Assignment 1 - 17.05.2025
import networkx as nx
import matplotlib.pyplot as plt
import random

G = nx.Graph()

# Start with 5 fully connected nodes
G.add_nodes_from(range(5))
for i in range(5):
    for j in range(i + 1, 5):
        G.add_edge(i, j)

next_node = 5

while next_node < 1000:
    degrees = dict(G.degree())
    total = sum(degrees.values())
    nodes = list(G.nodes())
    probs = [degrees[n] / total for n in nodes]

    targets = random.choices(nodes, weights=probs, k=3)
    targets = list(set(targets))  # Ensure unique

    while len(targets) < 3:
        new_target = random.choices(nodes, weights=probs, k=1)[0]
        if new_target not in targets:
            targets.append(new_target)

    G.add_node(next_node)
    for t in targets:
        G.add_edge(next_node, t)

    next_node += 1

print("✅ Done. Nodes:", G.number_of_nodes(), "Edges:", G.number_of_edges())

# Optional: Draw first 100 nodes
sample = G.subgraph(list(G.nodes())[:100])
pos = nx.spring_layout(sample, seed=42)
plt.figure(figsize=(10, 10))
nx.draw(sample, pos, node_size=20, edge_color='gray', with_labels=False)
plt.title("Sample of Preferential Attachment Network")
plt.axis('off')
plt.show()
