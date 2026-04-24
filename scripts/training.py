import pandas as pd
import numpy as np
import random

np.random.seed(42)

# Load beneficiaries
beneficiaries = pd.read_csv("beneficiaries.csv")

n_training = 30000

training = pd.DataFrame({
    "training_id": range(1, n_training + 1),
    "beneficiary_id": np.random.choice(
        beneficiaries["beneficiary_id"],
        n_training,
        replace=False
    ),
    "training_type": np.random.choice(
        ["Digital Skills", "Business Skills", "Agriculture"],
        n_training,
        p=[0.4, 0.35, 0.25]
    ),
    "attendance_rate": np.random.uniform(50, 100, n_training)
})

# completion based on attendance
training["completion_status"] = training["attendance_rate"].apply(
    lambda x: 1 if x >= 70 else 0
)

# 🆕 ADD TRAINING DATE (VERY IMPORTANT)
training["training_date"] = pd.to_datetime(
    np.random.choice(
        pd.date_range("2025-01-01", "2025-12-31"),
        n_training
    )
)

# SAVE CSV
training.to_csv("training.csv", index=False)

print("Training dataset updated:", training.shape)