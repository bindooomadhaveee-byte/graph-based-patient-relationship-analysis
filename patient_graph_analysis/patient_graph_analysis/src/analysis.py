"""Graph analysis functions for the patient network."""
import networkx as nx
from networkx.algorithms import community


def top_central_patients(G, k=5):
    """Rank patients by weighted degree, degree and betweenness centrality."""
    deg = nx.degree_centrality(G)
    btw = nx.betweenness_centrality(G, weight=None)
    strength = dict(G.degree(weight="weight"))
    rows = [(n, G.nodes[n]["name"], round(strength[n], 1),
             round(deg[n], 3), round(btw[n], 3)) for n in G.nodes]
    rows.sort(key=lambda r: r[2], reverse=True)
    return rows[:k]


def detect_communities(G):
    """Greedy modularity communities -> list of sets of patient ids."""
    comms = community.greedy_modularity_communities(G, weight="weight")
    return [set(c) for c in comms]


def community_profile(G, comms):
    """Most common diagnosis and average age for each community."""
    out = []
    for i, c in enumerate(comms):
        counts = {}
        for n in c:
            for d in G.nodes[n]["diagnoses"]:
                counts[d] = counts.get(d, 0) + 1
        top = max(counts, key=counts.get) if counts else "-"
        avg_age = sum(G.nodes[n]["age"] for n in c) / len(c)
        out.append({"community": i, "size": len(c),
                    "top_diagnosis": top, "avg_age": round(avg_age, 1)})
    return out


def similar_patients(G, pid, k=5):
    """Jaccard similarity on diagnoses between pid and its neighbours."""
    base = G.nodes[pid]["diagnoses"]
    scores = []
    for n in G.neighbors(pid):
        other = G.nodes[n]["diagnoses"]
        union = base | other
        j = len(base & other) / len(union) if union else 0.0
        scores.append((n, G.nodes[n]["name"], round(j, 2)))
    scores.sort(key=lambda s: s[2], reverse=True)
    return scores[:k]


def exposure_risk(G, source, max_hops=2):
    """Patients within `max_hops` of an infected patient (contact tracing)."""
    lengths = nx.single_source_shortest_path_length(G, source, cutoff=max_hops)
    lengths.pop(source, None)
    return dict(sorted(lengths.items(), key=lambda x: x[1]))


def shortest_relation(G, a, b):
    """Shortest connection path between two patients, with reasons."""
    try:
        path = nx.shortest_path(G, a, b)
    except nx.NetworkXNoPath:
        return None
    return [(path[i], path[i + 1], G[path[i]][path[i + 1]]["reasons"])
            for i in range(len(path) - 1)]


def graph_summary(G):
    return {"patients": G.number_of_nodes(), "relationships": G.number_of_edges(),
            "density": round(nx.density(G), 3),
            "connected_components": nx.number_connected_components(G)}
