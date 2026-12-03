import matplotlib.pyplot as plt
import pandas as pd

# Exercise 1
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

#Total Revenue by Region, Descending Order
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)
print(region_rev)

# Render Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()
# The South region generated the highest total revenue at $605,454.95

# Exercise 2
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["month"] = df["order_date"].dt.month

monthly_rev = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)
print(monthly_rev)

avg_monthly_rev = monthly_rev["revenue"].mean()
peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
peak_month = int(peak_row["month"])
peak_rev = peak_row["revenue"]
pct_above_avg = ((peak_rev - avg_monthly_rev) / avg_monthly_rev) * 100

print(f"Average monthly revenue: ${avg_monthly_rev:,.2f}")
print(f"Peak month: {peak_month} (${peak_rev:,.2f}, {pct_above_avg:.2f}% above average)")

# Render Line Chart With Markers
plt.figure(figsize=(9, 5))
plt.plot(monthly_rev["month"], monthly_rev["revenue"], marker="o", color="steelblue")
plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()
# December had the highest revenue at $199,684.11, which is 26.48% above the monthly average.