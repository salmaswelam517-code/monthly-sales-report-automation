import pandas as pd
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df=pd.read_csv("sales_data.csv",sep=";")

print(df.shape)
print(df.info())
print(df.head())

df["Order Date"]=pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
df=df.drop_duplicates()
print("rows is empty")
print(df.isnull().sum())


total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
orders_count = df["Order ID"].nunique()

top_products = (
    df.groupby("Category")["Sales"].sum()
    .sort_values(ascending=False)
    .head(5)
)

df["Day"] = df["Order Date"].dt.day_name()
best_day = df.groupby("Day")["Sales"].sum().idxmax()

df["Month"] = df["Order Date"].dt.to_period("M")
monthly = df.groupby("Month")["Sales"].sum()
last_two = monthly.tail(2)
change_pct = (last_two.iloc[1] - last_two.iloc[0]) / last_two.iloc[0] * 100

print("Total Sales:", round(total_sales, 2))
print("Total Profit", round(total_profit, 2))
print("Number Of Orders:", orders_count)
print("top 5 best-selling categories:")
print(top_products)
print("best_day:", best_day)


last_date = df["Order Date"].max()
current_period = pd.Period(last_date, freq="M")

if last_date.day < last_date.days_in_month:
    monthly = monthly[monthly.index < current_period]

last_two = monthly.tail(2)
change_pct = (last_two.iloc[1] - last_two.iloc[0]) / last_two.iloc[0] * 100
print(" change from the previous month: %.1f%%"  % change_pct)



report = {
    "total_sales": round(float(total_sales), 2),
    "total_profit": round(float(total_profit), 2),
    "orders_count": int(orders_count),
    "top_categories": {k: round(float(v), 2) for k, v in top_products.items()},
    "best_day": best_day,
    "monthly_change_pct": round(float(change_pct), 1),
}

with open("report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)


plt.figure(figsize=(10, 5))
monthly.plot(kind="line", marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.close()


plt.figure(figsize=(8, 5))
top_products.plot(kind="bar")
plt.title("Top 5 Categories by Sales")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("top_categories.png")
plt.close()

print("Saved: report.json, monthly_sales.png, top_categories.png")