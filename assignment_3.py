# Abd Alah Fashesh / 24.5.2025 / ASSIGNMENT 3

import networkx as nx
import matplotlib.pyplot as plt
import random

# PARAMETERS
n = 100                      # Total number of nodes
m = 3                        # Number of edges to attach from a new node
T = 10000                    # Number of time steps
P_ij = 0.001                 # Probability of disease transmission
P_recover = 0.001            # Probability of recovery
initial_infected_count = 3   # Number of initially infected nodes

# STEP 1: Create the Barabási–Albert network
G = nx.barabasi_albert_graph(n, m)

# STEP 2: Initialize node states
states = {node: 'S' for node in G.nodes()}  
initial_infected = random.sample(list(G.nodes()), initial_infected_count)
for node in initial_infected:
    states[node] = 'I'  # 'I' = Infected

# STEP 3: Simulate disease spread over time
infected_counts = []

for time_step in range(T):
    new_states = states.copy()

    for node in G.nodes():
        if states[node] == 'S':
            for neighbor in G.neighbors(node):
                if states[neighbor] == 'I' and random.random() < P_ij:
                    new_states[node] = 'I'
                    break
        elif states[node] == 'I':
            if random.random() < P_recover:
                new_states[node] = 'S'

    states = new_states
    infected = sum(1 for state in states.values() if state == 'I')
    infected_counts.append(infected)

# STEP 4: Plot infection over time
plt.figure(figsize=(10, 6))
plt.plot(infected_counts, color='red')
plt.title("Spread of Infection in a Barabási–Albert Network")
plt.xlabel("Time Step")
plt.ylabel("Number of Infected Nodes")
plt.grid(True)
plt.tight_layout()
plt.show()
