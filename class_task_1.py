import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
G.add_nodes_from([1, 2, 3, 4, 5, 6])

edges = [
    (1, 2),
    (1, 3),
    (1, 4),
    (1, 5),
    (2, 3),
    (2, 4),
    (2, 5),
    (3, 4),
    (4, 5),
    (6, 1),
    (6, 2),
    (6, 3),
    (6, 4),
    (6, 5)
]

G.add_edges_from(edges)

plt.figure(figsize=(8, 6))
nx.draw(
    G,
    with_labels=True,
    node_color='skyblue',
    node_size=1000,
    font_size=14,
    edge_color='gray'
)


plt.title("NODES")
plt.axis('off')
plt.tight_layout()
plt.show()
