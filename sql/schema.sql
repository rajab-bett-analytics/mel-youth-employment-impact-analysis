-- =========================================
-- MEL YOUTH EMPLOYMENT DATABASE SCHEMA
-- =========================================

-- =========================
-- TABLE: beneficiaries
-- =========================
CREATE TABLE beneficiaries (
    beneficiary_id INT PRIMARY KEY,
    age INT,
    gender VARCHAR(10),
    county VARCHAR(50),
    education_level VARCHAR(50),
    baseline_income INT
);

-- =========================
-- TABLE: training
-- =========================
CREATE TABLE training (
    training_id INT PRIMARY KEY,
    beneficiary_id INT,
    training_type VARCHAR(50),
    attendance_rate FLOAT,
    completion_status INT,
    training_date DATE,
    
    FOREIGN KEY (beneficiary_id) REFERENCES beneficiaries(beneficiary_id)
);

-- =========================
-- TABLE: outcomes
-- =========================
CREATE TABLE outcomes (
    beneficiary_id INT PRIMARY KEY,
    group_type VARCHAR(20),
    baseline_income INT,
    completion_status INT,
    employment_status VARCHAR(20),
    income_after INT,
    job_sector VARCHAR(50),
    
    FOREIGN KEY (beneficiary_id) REFERENCES beneficiaries(beneficiary_id)
);