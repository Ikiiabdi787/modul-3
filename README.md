# Matdis modul 3
vertex dan teori graf

# Studi kasus
import networkx as nx
import matplotlib.pyplot as plt

G = nx.DiGraph()

G.add_nodes_from(["Rumah", "Cafe", "Kampus"])

G.add_edges_from([
    ("Rumah", "Cafe"),
    ("Cafe", "Kampus"),
    ("Kampus", "Rumah")
])

pos = {
    "Rumah": (0, 1),
    "Cafe": (2, 1),
    "Kampus": (1, 0)
}

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=3000,
    node_color="skyblue",
    font_size=12,
    font_weight="bold",
    arrows=True,
    arrowsize=25,
    edge_color="black",
    width=2
)

plt.title("Graf Perjalanan Rumah - Cafe - Kampus - Rumah")

plt.show ()
