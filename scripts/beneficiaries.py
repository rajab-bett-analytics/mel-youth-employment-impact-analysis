import pandas as pd
import numpy as np
import random

np.random.seed(42)

n_beneficiaries = 50000

beneficiaries = pd.DataFrame({
    "beneficiary_id": range(1, n_beneficiaries + 1),
    "age": np.random.randint(18, 36, n_beneficiaries),
    "gender": np.random.choice(["Male", "Female"], n_beneficiaries, p=[0.48, 0.52]),
    "county": np.random.choice(
        ["Nairobi", "Kiambu", "Kisumu", "Mombasa", "Nakuru"], n_beneficiaries
    ),
    "education_level": np.random.choice(
        ["Secondary", "Diploma", "Degree"], n_beneficiaries, p=[0.5, 0.3, 0.2]
    ),
    "baseline_income": np.random.randint(5000, 30000, n_beneficiaries)
})

# SAVE CSV
beneficiaries.to_csv("beneficiaries.csv", index=False)