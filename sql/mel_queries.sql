/*
MEL INDICATOR: Employment Rate by Program Group (Treatment vs Control)
-----------------------------------------------------------------------
Purpose:
- Measures the overall effectiveness of the intervention program
- Compares employment outcomes between trained (treatment) and not trained (control) groups
- Provides causal evidence of program impact

Method:
- Groups beneficiaries by intervention status (group_type)
- Calculates percentage of employed individuals within each group

Use case:
- Core impact evaluation indicator for donor reporting
- Used to determine whether the program improves employment outcomes
*/

SELECT
    group_type,
	COUNT(*) FILTER (WHERE employment_status = 'Employed') * 100.0 / COUNT(*) AS employment_rate
FROM outcomes
GROUP BY group_type;

/*
MEL INDICATOR: Average Income Change by Program Group
------------------------------------------------------
Purpose:
- Measures economic impact of the training program
- Compares income change between trained and not trained groups
- Helps assess whether the intervention improves livelihoods

Method:
- Calculates difference between income after intervention and baseline income
- Aggregates results by group (trained vs not trained)

Use case:
- Donor reporting on economic empowerment
- Cost-benefit and program effectiveness analysis
*/

SELECT
    group_type,
	AVG(income_after - baseline_income) AS avg_income_change
FROM outcomes
GROUP BY group_type;

/*
MEL INDICATOR: Employment Rate by Training Completion Status
------------------------------------------------------------
Purpose:
- Measures the relationship between training completion and employment outcomes
- Helps evaluate whether completing training improves job placement
- Used for donor reporting and program effectiveness analysis

Indicator logic:
- Groups beneficiaries by completion_status (0 = not completed, 1 = completed)
- Calculates employment rate within each group
*/

SELECT 
    completion_status,
	COUNT(*) FILTER (WHERE employment_status = 'Employed') * 100.0 / COUNT(*) AS employment_rate
FROM outcomes
GROUP BY completion_status;

/*
TRAINING OVER TIME ANALYSIS (MEL INDICATOR)
------------------------------------------
Purpose:
- Track number of trainings conducted over time
- Identify program rollout trends
- Support MEL reporting and donor dashboards
*/

SELECT 
    DATE_TRUNC('month', training_date) AS month,
	COUNT(*) AS trainings
FROM training
GROUP BY month
ORDER BY month;

/*
MEL INDICATOR: Employment Rate by Training Type
------------------------------------------------
Purpose:
- Evaluates the effectiveness of different training programs (Digital, Business, Agriculture)
- Measures which training type leads to better employment outcomes
- Supports program optimization and resource allocation decisions

Method:
- Joins training participation data with outcome data
- Groups beneficiaries by training_type
- Calculates employment rate per training category

Use case:
- Donor reporting (program effectiveness comparison)
- Policy decisions (which training to scale up)
*/

SELECT
    t.training_type,
	COUNT(*) FILTER (WHERE o.employment_status = 'Employed') * 100.0 / COUNT(*) AS employment_rate
FROM training t
JOIN outcomes o ON t.beneficiary_id = o.beneficiary_id
GROUP BY t.training_type;

