import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
G.add_edges_from([("A","B"),("A","C"),("B","C"),("B","D"),("C","E"),("D","E")])
print("Degree centrality:", nx.degree_centrality(G))
pos = nx.spring_layout(G,seed=42)
nx.draw_networkx(G,pos,node_color="skyblue",node_size=1400,edge_color="gray")
plt.title("Example relationship network")
plt.axis("off")
plt.show()
