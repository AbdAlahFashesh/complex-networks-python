import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

# Step 1: Create Barabási-Albert network
core_nodes = 5
links_per_node = 3
total_nodes = 10000

G = nx.barabasi_albert_graph(total_nodes, links_per_node)

# Step 2: Calculate degree distribution
degree_sequence = [degree for node, degree in G.degree()]
degree_count = Counter(degree_sequence)

degrees = sorted(degree_count.keys())
counts = [degree_count[d] for d in degrees]

# Step 3: Plot degree distribution on log-log scale
plt.figure(figsize=(10, 6))
plt.loglog(degrees, counts, marker='o', linestyle='None', color='blue')
plt.title('Degree Distribution of Barabási-Albert Network')
plt.xlabel('Degree (k)')
plt.ylabel('Number of Nodes with Degree k')
plt.grid(True, which="both", ls="--")
plt.tight_layout()
plt.show()
