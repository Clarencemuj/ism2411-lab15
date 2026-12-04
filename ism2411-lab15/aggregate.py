import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
#Self Reflection Questions
#1: I would say the fourth chart would be the one that people might struggle with initially because it is a scatterplot, and it might be hard to actually find the outleirs despite the fact that it is a scatterplot.
#2: 
#Chart 1:The South region made $605,454.95 in total revenue, which is 28.61% above the combined region average of $470,758.98
#Chart 2: December had the highest revenue at $199,684.11, which is 26.48% above the monthly average of $157,883.43
#Chart 3: "The mean order size of $409.32 is $264.33 above the median order size of $144.99, which is 182.30% higher."

#3: I would say using seaborn is a little unclear because it is a bit newer for me, since we have been using more of the matplotlib. But it is more efficent than matplotlib for some of the charts we did.
# ==============================================================================
# Exercise 1, Chart 1: Total Revenue by Region
# Business Question: Which sales region generates the highest total revenue?
# ==============================================================================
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

# ==============================================================================
# Exercise 2, Chart 2: Monthly Revenue Trend
# Business Question: How does total revenue fluctuate across the months of the year?
# ==============================================================================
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

# ==============================================================================
# Exercise 3, Chart 3: Order Size Distribution
# Business Question: How are individual order revenues distributed, and how does right skew affect mean versus median order size?
# ==============================================================================
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="steelblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()
#The data is skewed to the right, so for a business analyst, the median would be a better measure of the center because the mean is greater than the median because of the higher end of values influencing the average.

# ==============================================================================
# Exercise 4,Chart 4: Order Revenue Outliers
# Business Question: Are there extreme high or low order revenues that stand out as outliers across orders?
# ==============================================================================
print("Max order revenue:", df["revenue"].max())
print("Min order revenue:", df["revenue"].min())

plt.figure(figsize=(8, 5))
plt.scatter(range(len(df)), df["revenue"], alpha=0.5, s=15, color="steelblue")
plt.title("Order Revenue Outliers (Dot Plot)")
plt.xlabel("Order Index")
plt.ylabel("Order Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()
#The question I wanted to answer was what the max and min order revenue was, and I also wanted to visualize the outliers in the data. The max order revenue is $19,999.99 and the min order revenue is $0.00. The dot plot shows that there are a few high-value orders that are outliers compared to the rest of the data.

#Exercise 5 (Applied to Q2)

plt.figure(figsize=(9, 5))
sns.lineplot(
    data=monthly_rev,
    x="month",
    y="revenue",
    marker="o",
    color="darkorange",
)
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
#The difference I observe is that the original q2 monthly trend requires a lot more code than the new q2 monthly trend. Also, the new q2 monthly trend is easier to read as well from an outside perspective.

#Exercise 6

region_summary = df.groupby("region", as_index=False).agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),  
)
region_summary["avg_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary)
#The south has the greater total orders. The west however has the highest average order value.