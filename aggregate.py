import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid")
os.makedirs("charts", exist_ok=True)
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
# EXERCISE 1
# Business Question: Which sales region generates the highest total revenue?
print("\n---EXERCISE 1---")
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)
print(region_rev)
plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="#2b5c8f")
plt.title("Total Revenue by Sales Region", fontsize=14, fontweight="bold")
plt.xlabel("Region", fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()
top_region = region_rev.iloc[0]["region"]
top_region_rev = region_rev.iloc[0]["revenue"]
avg_region_rev = region_rev["revenue"].mean()
pct_above_reg = ((top_region_rev - avg_region_rev) / avg_region_rev) * 100
print(
    f"Finding Q1: {top_region} drove ${top_region_rev:,.2f} in total revenue, "
    f"which is {pct_above_reg:.1f}% above the regional average."
)
# Business Question 1 Finding: The South region drove $605,454.95 in revenue, 
# which is 28.6% above the regional average.