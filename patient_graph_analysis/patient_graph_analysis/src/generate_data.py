"""Generate a small synthetic patient dataset (no real patient data)."""
import random
import pandas as pd

DIAGNOSES = ["Diabetes", "Hypertension", "Asthma", "Heart Disease",
             "Arthritis", "Influenza", "Tuberculosis", "Anemia"]
DOCTORS = [f"D{i:02d}" for i in range(1, 9)]
CITIES = ["Hyderabad", "Warangal", "Nizamabad", "Karimnagar"]
FIRST = ["Aarav", "Diya", "Rohan", "Sneha", "Vikram", "Anita", "Kiran", "Meera",
         "Arjun", "Priya", "Rahul", "Lakshmi", "Suresh", "Kavya", "Manoj", "Divya"]
LAST = ["Reddy", "Sharma", "Rao", "Naidu", "Kumar", "Patel", "Singh", "Das"]


def generate(n_patients=40, seed=42, out_dir="data"):
    rnd = random.Random(seed)
    patients, diagnoses, visits = [], [], []
    n_families = max(1, n_patients // 3)

    for i in range(1, n_patients + 1):
        pid = f"P{i:03d}"
        patients.append({
            "patient_id": pid,
            "name": f"{rnd.choice(FIRST)} {rnd.choice(LAST)}",
            "age": rnd.randint(5, 85),
            "gender": rnd.choice(["M", "F"]),
            "city": rnd.choice(CITIES),
            "family_id": f"F{rnd.randint(1, n_families):02d}",
        })
        for d in rnd.sample(DIAGNOSES, rnd.randint(1, 3)):
            diagnoses.append({"patient_id": pid, "diagnosis": d})
        for doc in rnd.sample(DOCTORS, rnd.randint(1, 2)):
            visits.append({"patient_id": pid, "doctor_id": doc})

    pd.DataFrame(patients).to_csv(f"{out_dir}/patients.csv", index=False)
    pd.DataFrame(diagnoses).to_csv(f"{out_dir}/diagnoses.csv", index=False)
    pd.DataFrame(visits).to_csv(f"{out_dir}/visits.csv", index=False)
    return len(patients), len(diagnoses), len(visits)


if __name__ == "__main__":
    print("Generated (patients, diagnoses, visits):", generate())
