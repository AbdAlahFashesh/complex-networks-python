import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

# Schritt 1: Erzeuge ein Erdo̱s-Rényi-Netzwerk
G = nx.erdos_renyi_graph(n=100, p=0.5)

# Schritt 2: Berechne die Gradverteilung
degree_sequence = [degree for node, degree in G.degree()]
degree_count = Counter(degree_sequence)

# Daten für das Plot vorbereiten
degrees = sorted(degree_count.keys())
counts = [degree_count[d] for d in degrees]

# Schritt 3: Gradverteilung plotten
plt.figure(figsize=(8, 6))
plt.bar(degrees, counts, width=0.80, color='skyblue')
plt.title("Degree Distribution of Erdo̱s-Rényi Graph (n=100, p=0.5)")
plt.xlabel("Degree (k)")
plt.ylabel("Number of Nodes")
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()
