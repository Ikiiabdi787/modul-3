import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

# Tambahkan edge dengan bobot (4 vertex: Kos, Kampus, Tempat Fotokopi, Kafe)
G.add_edge("Kos", "Tempat Fotokopi", weight=4)
G.add_edge("Kos", "Kampus", weight=2)
G.add_edge("Tempat Fotokopi", "Kafe", weight=3)
G.add_edge("Kampus", "Kafe", weight=1)

# 1. Visualisasi Dasar
nx.draw(
    G,
    with_labels=True,
    node_color="lightblue",
    node_size=2200,
    font_size=9
)
plt.show()

# Menentukan posisi simpul
pos = nx.spring_layout(G, seed=42)

# 2. Menggambar graf dengan bobot
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color="lightblue",
    node_size=2500,
    font_size=9
)

# Mengambil dan menampilkan bobot edge
labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels
)

plt.title("Graf Jaringan - Modul 3")
plt.axis("off")
plt.show()

# 3. Visualisasi Komponen Graf secara terpisah
nx.draw_networkx_edges(
    G,
    pos,
    edge_color="gray",
    width=2
)

nx.draw_networkx_nodes(
    G,
    pos,
    node_color="lightblue",
    node_size=2500
)

nx.draw_networkx_labels(
    G,
    pos,
    font_size=9
)

labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels,
    font_color="darkred"
)

plt.title("Visualisasi Komponen Graf")
plt.axis("off")
plt.show()

# 4. Menentukan jalur terpendek dari Kos ke Kafe
sp = nx.shortest_path(
    G,
    source="Kos",
    target="Kafe",
    weight="weight"
)

# Menghitung total bobot jalur
total = nx.shortest_path_length(
    G,
    source="Kos",
    target="Kafe",
    weight="weight"
)

print("Shortest Path:", sp)
print("Total Bobot:", total)

# Membuat daftar edge pada shortest path
path_edges = list(zip(sp[:-1], sp[1:]))

# Memberikan warna berbeda pada edge
edge_colors = [
    "red" if (u, v) in path_edges or (v, u) in path_edges
    else "lightgray"
    for u, v in G.edges()
]

# Mengatur ketebalan edge
edge_widths = [
    4 if (u, v) in path_edges or (v, u) in path_edges
    else 1.5
    for u, v in G.edges()
]

# Menggambar graf akhir
nx.draw(
    G,
    pos,
    edge_color=edge_colors,
    width=edge_widths,
    with_labels=True,
    node_color="lightblue",
    node_size=2500,
    font_size=9
)

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels
)

plt.title("Shortest Path Kos ke Kafe")
plt.axis("off")
plt.show()
