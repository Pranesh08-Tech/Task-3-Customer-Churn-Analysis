from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "customer_churn_sample.csv")
df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

# Data validation
assert df["customer_id"].is_unique
assert df[["tenure_months","contract_type","support_calls_90d","monthly_charges","churn"]].notna().all().all()
assert df["tenure_months"].between(1,72).all()
assert df["monthly_charges"].ge(0).all()
assert set(df["churn"].unique()).issubset({"Yes","No"})

total = len(df)
churned = int((df["churn"] == "Yes").sum())
rate = churned / total * 100
print(f"Total customers: {total}")
print(f"Churned customers: {churned}")
print(f"Overall churn rate: {rate:.1f}%")

segments = ["contract_type","internet_service","payment_method"]
for col in segments:
    result = (df.groupby(col)["churn"].apply(lambda s: (s == "Yes").mean()*100)
                .sort_values(ascending=False).round(1))
    print(f"\\nChurn rate by {col}:\\n{result}")
    result.rename("churn_rate_percent").to_csv(OUT / f"churn_by_{col}.csv")

means = df.groupby("churn")[["tenure_months","support_calls_90d","monthly_usage_gb","monthly_charges"]].mean().round(2)
means.to_csv(OUT / "numeric_comparison_by_churn.csv")
pd.DataFrame({"metric":["Total customers","Churned customers","Churn rate (%)"],
              "value":[total,churned,round(rate,2)]}).to_csv(OUT / "overall_metrics.csv",index=False)

plt.figure(figsize=(7,4))
(df["churn"].value_counts(normalize=True).reindex(["No","Yes"])*100).plot(kind="bar")
plt.title("Customer Churn Distribution"); plt.xlabel("Churn"); plt.ylabel("Customers (%)")
plt.xticks(rotation=0); plt.tight_layout(); plt.savefig(OUT/"churn_distribution.png",dpi=160); plt.close()

for col in segments:
    rates = df.groupby(col)["churn"].apply(lambda s: (s=="Yes").mean()*100).sort_values(ascending=False)
    plt.figure(figsize=(8,4)); rates.plot(kind="bar")
    plt.title(f"Churn Rate by {col.replace('_',' ').title()}")
    plt.xlabel(col.replace("_"," ").title()); plt.ylabel("Churn rate (%)")
    plt.xticks(rotation=20,ha="right"); plt.tight_layout()
    plt.savefig(OUT/f"churn_by_{col}.png",dpi=160); plt.close()

means.T.plot(kind="bar",figsize=(9,5))
plt.title("Average Customer Metrics by Churn Status")
plt.ylabel("Average value (units vary by metric)"); plt.xlabel("Metric")
plt.xticks(rotation=20,ha="right"); plt.tight_layout()
plt.savefig(OUT/"numeric_metrics_by_churn.png",dpi=160); plt.close()
print(f"\\nAnalysis complete. Charts and summary tables saved in: {OUT}")
