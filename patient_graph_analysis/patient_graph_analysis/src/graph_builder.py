"""Build a patient-patient relationship graph.

Nodes  : patients (with age, gender, city, diagnoses, doctors)
Edges  : weighted links between two patients based on
         - same family          (weight 2.0)
         - each shared diagnosis (weight 1.0)
         - each shared doctor    (weight 0.5)
"""
from itertools import combinations
import networkx as nx
import pandas as pd

W_FAMILY, W_DIAG, W_DOCTOR = 2.0, 1.0, 0.5


def load_data(data_dir="data"):
    return (pd.read_csv(f"{data_dir}/patients.csv"),
            pd.read_csv(f"{data_dir}/diagnoses.csv"),
            pd.read_csv(f"{data_dir}/visits.csv"))


def _add_link(G, a, b, weight, reason):
    if G.has_edge(a, b):
        G[a][b]["weight"] += weight
        G[a][b]["reasons"].append(reason)
    else:
        G.add_edge(a, b, weight=weight, reasons=[reason])


def build_graph(patients, diagnoses, visits):
    G = nx.Graph()
    diag_map = diagnoses.groupby("patient_id")["diagnosis"].apply(set).to_dict()
    doc_map = visits.groupby("patient_id")["doctor_id"].apply(set).to_dict()

    for _, r in patients.iterrows():
        G.add_node(r.patient_id, name=r["name"], age=int(r.age), gender=r.gender,
                   city=r.city, family_id=r.family_id,
                   diagnoses=diag_map.get(r.patient_id, set()),
                   doctors=doc_map.get(r.patient_id, set()))

    # family links
    for _, grp in patients.groupby("family_id"):
        for a, b in combinations(grp.patient_id, 2):
            _add_link(G, a, b, W_FAMILY, "family")

    # shared diagnosis links
    for d, grp in diagnoses.groupby("diagnosis"):
        for a, b in combinations(grp.patient_id, 2):
            _add_link(G, a, b, W_DIAG, f"diagnosis:{d}")

    # shared doctor links
    for doc, grp in visits.groupby("doctor_id"):
        for a, b in combinations(grp.patient_id, 2):
            _add_link(G, a, b, W_DOCTOR, f"doctor:{doc}")
    return G
