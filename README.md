# Monitoring, Evaluation & Learning (MEL) System for Youth Employment Program

## Overview

This project simulates a Monitoring, Evaluation, and Learning (MEL) system designed to assess the impact of a youth employment program. It demonstrates how data can be structured, analyzed, and interpreted to support evidence-based decision-making in donor-funded programs.

The system evaluates whether participation in training programs leads to improved employment outcomes and income levels, using a quasi-experimental design with treatment and control groups.

---

## Problem Statement

Development programs often invest in skills training to improve employment outcomes, but measuring their real impact remains a challenge. This project addresses the need for structured data systems that can:

* Track program participation
* Measure outcomes over time
* Compare results between beneficiaries and non-beneficiaries
* Generate insights for program improvement and donor reporting

---

## Methodology

### 1. Data Simulation

A synthetic dataset was generated to replicate a real-world youth employment program:

* **50,000 beneficiaries** representing the target population
* **30,000 trained participants** across three training types:

  * Digital Skills
  * Business Skills
  * Agriculture
* **20,000 evaluation sample**, using stratified sampling:

  * 12,000 trained (treatment group)
  * 8,000 not trained (control group)

---

### 2. Evaluation Design

The project applies a **quasi-experimental design**:

* Treatment group: beneficiaries who received training
* Control group: beneficiaries who did not receive training
* Outcomes are compared across groups to estimate program impact

---

### 3. Data Structure

The system is implemented using a relational database in PostgreSQL with three main tables:

* **beneficiaries**: demographic and baseline income data
* **training**: program participation and completion status
* **outcomes**: employment status and income after intervention

---

### 4. Key Indicators

The following MEL indicators were implemented using SQL:

#### a) Employment Rate by Group

Measures overall program impact by comparing employment outcomes between trained and non-trained groups.

#### b) Employment Rate by Training Type

Evaluates effectiveness of different training interventions.

#### c) Employment Rate by Completion Status

Assesses whether completing training improves employment outcomes.

#### d) Average Income Change

Measures economic impact by comparing income before and after intervention.

---

## Key Results

### Employment Impact (Treatment vs Control)

The trained group shows significantly higher employment rates compared to the control group, indicating a strong positive program effect.

### Training Effectiveness

* Digital Skills training produced the highest employment outcomes (~89%)
* Business Skills showed strong performance (~80%)
* Agriculture had comparatively lower outcomes (~69%)

This suggests variation in effectiveness across intervention types.

### Income Impact

Beneficiaries in the trained group experienced higher average income increases compared to those not trained, indicating positive economic impact.

### Program Quality Insight

Completion of training is strongly associated with improved employment outcomes, highlighting the importance of participant engagement.

---

## Results Visualization

### Employment Rate by Program Group
![Employment by Group](screenshots/employment_by_group.png)

### Employment Rate by Training Type
![Training Type Analysis](screenshots/training_type_analysis.png)

### Employment Rate by Completion Status
![Completion Analysis](screenshots/completion_analysis.png)

### Income Impact Analysis
![Income Analysis](screenshots/income_analysis.png)

### Training Trends Over Time
![Training Trends](screenshots/training_trend.png)

## Tools and Technologies

* **Python** (Pandas, NumPy) for data generation and transformation
* **PostgreSQL** for relational data modeling and querying
* **SQL** for MEL indicator analysis and reporting

---

## Project Structure

```
mel-project/
│
├── data/
│   ├── beneficiaries.csv
│   ├── training.csv
│   ├── outcomes.csv
│
├── scripts/
│   ├── generate_beneficiaries.py
│   ├── generate_training.py
│   ├── generate_outcomes.py
│
├── sql/
│   ├── schema.sql
│   ├── mel_queries.sql
│
├── screenshots/
│   ├── employment_by_group.png
│   ├── training_type_analysis.png
│   ├── income_analysis.png
│
└── README.md
```

---

## Key Skills Demonstrated

* Monitoring, Evaluation & Learning (MEL) system design
* Quasi-experimental impact evaluation
* Data modeling and relational database design
* SQL-based KPI development
* Data analysis and interpretation
* Synthetic data generation for realistic simulations

---

## Conclusion

This project demonstrates how data can be used to evaluate the effectiveness of development programs. By combining structured data design, analytical queries, and clear interpretation of results, the system provides a practical example of how MEL frameworks support evidence-based decision-making.

It highlights the importance of comparing treatment and control groups, tracking key indicators, and translating data into actionable insights for program improvement.

---

## Future Improvements

* Integration with Power BI for interactive dashboards
* Addition of cost-effectiveness and ROI analysis
* Inclusion of time-series analysis for longitudinal tracking
* Deployment as a web-based reporting tool

---
