"""Graph-Based Patient Relationship Analysis - entry point.

Usage:
    python main.py                 # generate data (if missing) and run analysis
    python main.py --patient P001  # also show similar patients / exposure for P001
"""
import argparse
import os
import pandas as pd

from src.generate_data import generate
from src.graph_builder import load_data, build_graph
from src import analysis
from src.visualize import draw_graph


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--patient", default="P001", help="patient id to inspect")
    ap.add_argument("--n", type=int, default=40, help="synthetic patients to generate")
    ap.add_argument("--regen", action="store_true", help="regenerate data")
    args = ap.parse_args()

    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)
    if args.regen or not os.path.exists("data/patients.csv"):
        generate(n_patients=args.n)

    G = build_graph(*load_data())
    pid = args.patient
    if pid not in G:
        raise SystemExit(f"Unknown patient {pid}")

    print("== Graph summary ==")
    for k, v in analysis.graph_summary(G).items():
        print(f"  {k}: {v}")

    print("\n== Most connected patients ==")
    print(pd.DataFrame(analysis.top_central_patients(G),
          columns=["id", "name", "weighted_degree", "degree_c", "betweenness"]).to_string(index=False))

    comms = analysis.detect_communities(G)
    print(f"\n== {len(comms)} communities ==")
    print(pd.DataFrame(analysis.community_profile(G, comms)).to_string(index=False))

    print(f"\n== Patients most similar to {pid} ({G.nodes[pid]['name']}) ==")
    print(pd.DataFrame(analysis.similar_patients(G, pid),
          columns=["id", "name", "jaccard"]).to_string(index=False))

    print(f"\n== Exposure risk if {pid} is infectious (within 2 hops) ==")
    exp = analysis.exposure_risk(G, pid)
    print(f"  {len(exp)} patients at risk: {dict(list(exp.items())[:10])}...")

    print(f"\nGraph image saved to {draw_graph(G, comms)}")


if __name__ == "__main__":
    main()
