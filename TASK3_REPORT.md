# VirtualWorks Internship – Task 3: Customer Churn Analysis

## Dataset disclosure
This project uses a **synthetic practice dataset generated for demonstration** because no official Task 3 dataset was provided. It is not VirtualWorks customer data and must not be represented as company-provided data. Confirm that a self-created dataset is acceptable before submitting. If an official dataset is later supplied, rerun the analysis using it.

## Objective
Analyze customer characteristics and behavior to identify patterns associated with subscription cancellation and recommend practical retention actions.

## Tools
- Python
- Pandas
- Matplotlib
- Jupyter Notebook

## Dataset overview
- Records: 500
- Fields: 11
- Churned customers: 136
- Customers retained: 364
- Overall churn rate: **27.2%**

The sample includes tenure, contract type, internet service, payment method, support calls in the previous 90 days, monthly data usage, monthly charges, discount status, signup date, and churn label.

## Key findings from this synthetic sample

### Churn rate by contract type
contract_type
Month-to-month    42.8
One year           9.4
Two year           7.7

Month-to-month customers have the highest observed churn rate in this sample (42.8%); one- and two-year contract groups have lower observed rates. This is an association in the generated data, not proof that contract type causes churn.

### Churn rate by internet service
internet_service
Fiber optic    30.6
No internet    26.3
DSL            22.7

### Churn rate by payment method
payment_method
Electronic check    31.1
Mailed check        28.7
Credit card         24.6
Bank transfer       23.2

Electronic-check customers show the highest observed churn rate among payment groups in this sample (31.1%).

### Average customer metrics by churn status
       tenure_months  support_calls_90d  monthly_usage_gb  monthly_charges
churn                                                                     
No              36.7                1.2              87.5             74.1
Yes             35.8                1.4              86.6             73.8

Use these averages as descriptive comparisons. They do not establish causality or predict an individual customer's behavior.

## Recommendations
1. **Engage month-to-month customers:** offer helpful onboarding, check-ins, and optional longer-term plans without pressuring customers.
2. **Improve support experience:** review recurring support issues and follow up after multiple support contacts.
3. **Review payment friction:** make alternative payment methods easy to understand and update.
4. **Monitor customer engagement:** identify sustained drops in usage and offer relevant assistance.
5. **Track retention outcomes:** compare churn rates by cohort and segment over time after any intervention.

## Method
1. Loaded the CSV into Pandas.
2. Checked record count, unique customer IDs, required fields, allowed churn labels, plausible tenure, and non-negative monthly charges.
3. Calculated overall churn rate.
4. Compared churn rates across contract, internet service, and payment method groups.
5. Compared average tenure, support calls, monthly usage, and monthly charges by churn label.
6. Exported summary tables and generated charts.

## Limitations
- The data is synthetic and designed for practice; its patterns are illustrative only.
- The sample is not representative of any real company or customer population.
- Segment differences should not be treated as causal effects.
- No predictive machine-learning model is included; this task focuses on exploratory analysis and actionable interpretation.

## Project files
- `customer_churn_sample.csv` – synthetic dataset
- `analyze_churn.py` – reproducible analysis script
- `Task3_Customer_Churn_Analysis.ipynb` – notebook version
- `outputs/` – charts and CSV summary tables
- `TASK3_REPORT.md` – this report

## Before submission
Ask the VirtualWorks coordinator whether synthetic data is permitted. If it is not, request the official dataset and rerun this same workflow before submitting.
