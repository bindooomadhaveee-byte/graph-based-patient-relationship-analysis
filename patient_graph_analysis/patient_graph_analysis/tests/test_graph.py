import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import pandas as pd
from src.graph_builder import build_graph
from src import analysis


def make():
    patients = pd.DataFrame([
        {"patient_id": "A", "name": "A", "age": 30, "gender": "M", "city": "X", "family_id": "F1"},
        {"patient_id": "B", "name": "B", "age": 32, "gender": "F", "city": "X", "family_id": "F1"},
        {"patient_id": "C", "name": "C", "age": 50, "gender": "M", "city": "Y", "family_id": "F2"},
        {"patient_id": "D", "name": "D", "age": 60, "gender": "F", "city": "Y", "family_id": "F3"},
    ])
    diag = pd.DataFrame([
        {"patient_id": "A", "diagnosis": "Flu"}, {"patient_id": "C", "diagnosis": "Flu"},
        {"patient_id": "B", "diagnosis": "Asthma"}])
    visits = pd.DataFrame([
        {"patient_id": "C", "doctor_id": "D1"}, {"patient_id": "D", "doctor_id": "D1"}])
    return build_graph(patients, diag, visits)


def test_edges_and_weights():
    G = make()
    assert G["A"]["B"]["weight"] == 2.0      # family
    assert G["A"]["C"]["weight"] == 1.0      # shared diagnosis
    assert G["C"]["D"]["weight"] == 0.5      # shared doctor
    assert not G.has_edge("A", "D")


def test_exposure_and_path():
    G = make()
    assert analysis.exposure_risk(G, "A", 1) == {"B": 1, "C": 1}
    assert analysis.exposure_risk(G, "A", 2)["D"] == 2
    assert len(analysis.shortest_relation(G, "A", "D")) == 2


def test_communities_cover_all_nodes():
    G = make()
    comms = analysis.detect_communities(G)
    assert set().union(*comms) == set(G.nodes)
