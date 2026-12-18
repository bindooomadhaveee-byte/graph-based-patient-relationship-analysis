"""Draw the patient graph coloured by community."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx


def draw_graph(G, comms, path="output/patient_graph.png"):
    color_of = {n: i for i, c in enumerate(comms) for n in c}
    colors = [color_of.get(n, 0) for n in G.nodes]
    sizes = [200 + 40 * G.degree(n) for n in G.nodes]
    pos = nx.spring_layout(G, seed=7, weight="weight", k=0.6)

    plt.figure(figsize=(12, 9))
    nx.draw_networkx_edges(G, pos, alpha=0.15)
    nx.draw_networkx_nodes(G, pos, node_color=colors, node_size=sizes,
                           cmap=plt.cm.tab10)
    nx.draw_networkx_labels(G, pos, font_size=7)
    plt.title("Patient Relationship Graph (colour = community)")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    return path
