"""
SELF-ASSESSMENT REFLECTION:
1. Look at each of your four charts. If someone who had never seen this dataset looked at them for 10 seconds, 
could they state the key finding? If not, what needs to change — the chart type, the labels, or the title?
- Yes, I think someone looking at my four charts for just 10 seconds could easily state the key finding without 
having seen the dataset before. Because I made sure every chart has a clear title, straightforward axis labels, 
and distinct colors so the tallest bar or peak month stands out right away.

2. The capstone requires you to state your findings as numbers with context: 
"Region X drove $Y in revenue, which is Z% above the average." Practice writing that sentence for each of your 
three required charts.
- Q1 (Revenue by Region): The South region drove $605,454.95 in revenue, which is 28.6% above the regional average.
- Q2 (Monthly Revenue Trend): December drove $199,684.11 in revenue, which is 26.5% above the monthly average.
- Q3 (Order Size Distribution): The median order revenue is $144.99 compared to the mean of $409.32 (which is 
182.3% higher than the median), showing a strongly right-skewed distribution where high-value outlier orders 
pull the average up.
3. This lab is the capstone dress rehearsal. What felt difficult or unclear? Note it now — the capstone is a 
longer version of exactly this workflow, and Module 16 gives you dedicated time to finish.
- The trickiest part for me at first was making sure the charts/ folder existed before calling plt.savefig(), 
converting order_date with pd.to_datetime() before extracting .dt.month, and adjusting the figure width on 
Q4 so long category labels like Office Supplies would not overlap. I also realized how important it is to 
call plt.close() after saving each chart so plots do not overlap. Going through this dress rehearsal now gives 
me a clear checklist to follow when working on my full capstone project.
"""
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

# EXERCISE 2
# Business Question: How does total revenue fluctuate across all 12 months?
print("\n---EXERCISE 2---")
df["month"] = df["order_date"].dt.month
monthly_rev = df.groupby("month")["revenue"].sum().reset_index()
print(monthly_rev)
plt.figure(figsize=(10, 5))
plt.plot(
    monthly_rev["month"],
    monthly_rev["revenue"],
    marker="o",
    linewidth=2,
    color="#d95f02",
)
plt.title("Monthly Revenue Trend (Months 1–12)", fontsize=14, fontweight="bold")
plt.xlabel("Month", fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()
peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
peak_month = int(peak_row["month"])
peak_month_rev = peak_row["revenue"]
avg_month_rev = monthly_rev["revenue"].mean()
pct_above_month = ((peak_month_rev - avg_month_rev) / avg_month_rev) * 100
print(
    f"Finding Q2: Month {peak_month} was the peak revenue month with "
    f"${peak_month_rev:,.2f}, which is {pct_above_month:.1f}% above the monthly average."
)
# Business Question 2 Finding: December drove $199,684.11 in revenue, which is 26.5% above the monthly average.

# EXERCISE 3
# Business Question: How are individual order revenue amounts distributed?
print("\n---EXERCISE 3---")
median_rev = df["revenue"].median()
mean_rev = df["revenue"].mean()
pct_diff_skew = ((mean_rev - median_rev) / median_rev) * 100
print(f"Median order revenue: ${median_rev:,.2f}")
print(f"Mean order revenue:   ${mean_rev:,.2f} ({pct_diff_skew:.1f}% above median)")
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#1b9e77", edgecolor="black", alpha=0.85)
plt.axvline(mean_rev, color="red", linestyle="--", linewidth=1.5, label=f"Mean: ${mean_rev:,.2f}")
plt.axvline(median_rev, color="navy", linestyle="-", linewidth=1.5, label=f"Median: ${median_rev:,.2f}")
plt.title("Distribution of Order Revenue", fontsize=14, fontweight="bold")
plt.xlabel("Order Revenue ($)", fontsize=11)
plt.ylabel("Number of Orders", fontsize=11)
plt.legend()
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()
# Write one sentence stating whether the distribution is right-skewed, left-skewed, or approximately symmetric, 
# and what that means for a business analyst choosing between mean and median?
# Because the mean is higher than the median and the right tail extends further, the
# distribution is right-skewed. Therefore, the business analyst should rely on the median as the primary
# measure of typical order size so extreme high-value outliers do not distort expectations.

# Business Question 3 Finding: The median order revenue is $144.99 compared to the mean of $409.32 (which is 
# 182.3% higher than the median), showing a strongly right-skewed distribution where high-value outlier orders 
# pull the average up.

# EXERCISE 4
# Business question that interests me: Which category contributes the largest share of total revenue?
# Chart Justification: A bar chart is ideal for comparing discrete categorical totals
# clearly side by side so differences in revenue contribution stand out immediately.
print("\n---EXERCISE 4---")
cat_col = "category" if "category" in df.columns else (
    "product_category" if "product_category" in df.columns else df.select_dtypes(include="object").columns[1]
)
cat_rev = (
    df.groupby(cat_col)["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)
print(cat_rev)
plt.figure(figsize=(12, 5))
plt.bar(cat_rev[cat_col], cat_rev["revenue"], color="#f37527")
plt.title(f"Total Revenue by {cat_col.replace('_', ' ').title()}", fontsize=14, fontweight="bold")
plt.xlabel(cat_col.replace("_", " ").title(), fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()
# Finding: Electronics leads all product categories with $622,376.87 in total revenue, outperforming 
# second-place Furniture ($404,981.45) by over $217,000.

# EXERCISE 5:
print("\n---EXERCISE 5---")
plt.figure(figsize=(8, 5))
sns.barplot(data=region_rev, x="region", y="revenue", hue="region", palette="Blues_d", legend=False)
plt.title("Total Revenue by Sales Region (Seaborn Version)", fontsize=14, fontweight="bold")
plt.xlabel("Region", fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.tight_layout()
plt.savefig("charts/Exercise 5_q1_revenue_by_region_seaborn.png", dpi=150)
plt.close()
# Observation:
# Seaborn's sns.barplot() reproduces the exact same ranking (South leading at $605,454.95) 
# with cleaner built-in color shading and less styling code than raw Matplotlib.

# EXERCISE 6
# Business Question from lab: Which region has the most orders? Which has the highest average order value 
# (total revenue / order count)?
print("\n---EXERCISE 6---")
region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count"),
    )
    .reset_index()
)
region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary.round(2))
most_orders_reg = region_summary.loc[region_summary["order_count"].idxmax(), "region"]
highest_aov_reg = region_summary.loc[region_summary["avg_order_value"].idxmax(), "region"]
print(f"Most orders region: {most_orders_reg} | Highest AOV region: {highest_aov_reg}")

# Finding: # South has the most orders with 1,465 orders, while North has the highest average order value (AOV) 
# at $454.00 per order.