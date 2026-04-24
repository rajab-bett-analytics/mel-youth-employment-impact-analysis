import pandas as pd
import numpy as np

np.random.seed(42)

# Load data
beneficiaries = pd.read_csv("beneficiaries.csv")
training = pd.read_csv("training.csv")

# -----------------------------
# STEP 1: DEFINE GROUPS
# -----------------------------
trained_ids = training["beneficiary_id"].unique()

not_trained_ids = beneficiaries[
    ~beneficiaries["beneficiary_id"].isin(trained_ids)
]["beneficiary_id"].values

# -----------------------------
# STEP 2: STRATIFIED SAMPLING
# -----------------------------
n_trained = 12000
n_not_trained = 8000

sample_trained = np.random.choice(trained_ids, n_trained, replace=False)
sample_not_trained = np.random.choice(not_trained_ids, n_not_trained, replace=False)

# -----------------------------
# STEP 3: BUILD DATAFRAME
# -----------------------------
df_trained = pd.DataFrame({
    "beneficiary_id": sample_trained,
    "group": "trained"
})

df_not_trained = pd.DataFrame({
    "beneficiary_id": sample_not_trained,
    "group": "not_trained"
})

outcomes = pd.concat([df_trained, df_not_trained], ignore_index=True)

# -----------------------------
# STEP 4: MERGE DATA
# -----------------------------
outcomes = outcomes.merge(
    beneficiaries[["beneficiary_id", "baseline_income"]],
    on="beneficiary_id",
    how="left"
)

# bring training info (VERY IMPORTANT)
outcomes = outcomes.merge(
    training[["beneficiary_id", "completion_status", "training_type"]],
    on="beneficiary_id",
    how="left"
)

# fill missing for control group
outcomes["completion_status"] = outcomes["completion_status"].fillna(0)
outcomes["training_type"] = outcomes["training_type"].fillna("None")

# -----------------------------
# STEP 5: EMPLOYMENT MODEL (WITH TRAINING TYPE EFFECT)
# -----------------------------
def employment_model(row):
    if row["group"] == "trained":
        if row["training_type"] == "Digital Skills":
            return np.random.choice(["Employed", "Unemployed"], p=[0.90, 0.10])
        elif row["training_type"] == "Business Skills":
            return np.random.choice(["Employed", "Unemployed"], p=[0.80, 0.20])
        else:  # Agriculture
            return np.random.choice(["Employed", "Unemployed"], p=[0.70, 0.30])
    else:
        return np.random.choice(["Employed", "Unemployed"], p=[0.35, 0.65])

outcomes["employment_status"] = outcomes.apply(employment_model, axis=1)

# -----------------------------
# STEP 6: INCOME MODEL
# -----------------------------
def income_model(row):
    base = row["baseline_income"]

    if row["group"] == "trained":
        if row["employment_status"] == "Employed":
            return int(base * np.random.uniform(1.6, 2.5))
        else:
            return int(base * np.random.uniform(0.95, 1.1))
    else:
        if row["employment_status"] == "Employed":
            return int(base * np.random.uniform(1.1, 1.5))
        else:
            return int(base * np.random.uniform(0.9, 1.05))

outcomes["income_after"] = outcomes.apply(income_model, axis=1)

# -----------------------------
# STEP 7: JOB SECTOR
# -----------------------------
outcomes["job_sector"] = np.random.choice(
    ["Tech", "Retail", "Agriculture", "Services"],
    len(outcomes)
)

# -----------------------------
# STEP 8: SAVE
# -----------------------------
outcomes.to_csv("outcomes.csv", index=False)

print("Updated MEL dataset created:", outcomes.shape)
print(outcomes["group"].value_counts())