import networkx as nx
import matplotlib.pyplot as plt
import random
N = 100
m = 3
initial_infected = 3
T = 10000
p_infect = 0.001
p_recover = 0.001
G = nx.barabasi_albert_graph(N, m )

states = ['Healthy'] * N

infected = random.sample(range(N), 3)
for i in infected:
    states[i] = 'ill'
history = []

for _ in range(T):
    new_states = states[:]
    for i in range(N):
        if states[i] == 'ill':
            for j in G.neighbors(i):
                if states[j] == 'Healthy' and random.random() < p_infect:
                    new_states[j] = 'ill'
            if random.random() < p_recover:
                new_states[i] = 'Healthy'
    states = new_states
    history.append(states.count('ill'))

plt.plot(history)
plt.xlabel('Time step')
plt.ylabel('Number of infected')
plt.show()