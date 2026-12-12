import networkx as nx
import random
import matplotlib.pyplot as plt

G = nx.Graph()

right_group = [1, 2, 3, 4, 5]
for i in range(len(right_group)):
    for j in range(i + 1, len(right_group)):
        G.add_edge(right_group[i], right_group[j])

left_group = [6, 7, 8, 9, 10]
for i in range(len(left_group)):
    for j in range(i + 1, len(left_group)):
        G.add_edge(left_group[i], left_group[j])

cross_links = set()
while len(cross_links) < 5:
    u = random.choice(left_group)
    v = random.choice(right_group)
    if not G.has_edge(u, v):
        G.add_edge(u, v)
        cross_links.add((u, v))

for u, v in G.edges():
    G[u][v]['weight'] = round(random.uniform(0.2, 0.8), 3)

# Define position layout
pos = nx.spring_layout(G)

# Draw the graph
plt.figure(figsize=(10, 6))
nx.draw(
    G, pos, with_labels=True,
    node_color='lightblue', node_size=1000,
    font_weight='bold', edge_color='gray'
)

# Draw edge weights
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)

plt.title("Board Layout Graph with Components 1–5 (Right) and 6–10 (Left)", fontsize=13)
plt.axis('off')
plt.tight_layout()
plt.show()
