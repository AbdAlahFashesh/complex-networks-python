#Abd Alah Fashesh/ 100001721/ 6/6/2025
import networkx as nx
import matplotlib.pyplot as plt

N = 1000
m = 4
G = nx.barabasi_albert_graph(N, m)

centrality = nx.closeness_centrality(G)
centrality_values = list(centrality.values())

plt.hist(centrality_values, bins=20, edgecolor='blue')
plt.xlabel('Closeness Centrality')
plt.ylabel('Number of Nodes')
plt.title('Closeness Centrality Distribution')
plt.grid(True)
plt.show()
