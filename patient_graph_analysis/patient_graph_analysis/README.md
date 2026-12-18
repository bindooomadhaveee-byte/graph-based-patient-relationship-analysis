# Graph-Based Patient Relationship Analysis

A simple Python project that models patients as a **graph** and analyses how they
are related through family ties, shared diagnoses and shared doctors.

> Uses **synthetic data only**. Do not load real patient data without proper
> anonymisation and compliance (HIPAA / DPDP Act, etc.).

## Graph model
| Element | Meaning |
|---|---|
| Node | A patient (age, gender, city, diagnoses, doctors) |
| Edge | A relationship between two patients |
| Edge weight | family = 2.0, each shared diagnosis = 1.0, each shared doctor = 0.5 |

## Features
- Synthetic data generator (`patients.csv`, `diagnoses.csv`, `visits.csv`)
- Graph construction with NetworkX
- Centrality ranking (weighted degree, degree, betweenness) to find key patients
- Community detection (greedy modularity) with per-community profile
- Similar-patient search (Jaccard similarity on diagnoses)
- Exposure / contact-tracing within N hops
- Shortest relationship path between two patients
- Graph visualisation saved to `output/patient_graph.png`

## Setup & run
```bash
pip install -r requirements.txt
python main.py                      # run full analysis
python main.py --patient P010       # inspect another patient
python main.py --regen --n 80       # regenerate with 80 patients
pytest                              # run tests
```

## Structure
```
main.py                 entry point
src/generate_data.py    synthetic data
src/graph_builder.py    builds the patient graph
src/analysis.py         centrality, communities, similarity, exposure
src/visualize.py        matplotlib drawing
tests/test_graph.py     unit tests
data/  output/          CSV inputs / generated image
```

## Ideas to extend
Use real CSVs with the same columns, add Neo4j storage, add time-based edges,
or train a graph neural network for disease-risk prediction.
