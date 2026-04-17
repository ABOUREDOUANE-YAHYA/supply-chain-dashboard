import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- LOAD ---
df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding="latin-1")

# --- CLEAN ---
# Drop useless columns
df.drop(columns=[
    "Customer Email", "Customer Password", "Customer Street",
    "Customer Zipcode", "Order Zipcode", "Product Description",
    "Product Image", "Latitude", "Longitude"
], inplace=True)

# Fix date columns
df["order date (DateOrders)"] = pd.to_datetime(df["order date (DateOrders)"])
df["shipping date (DateOrders)"] = pd.to_datetime(df["shipping date (DateOrders)"])

# Extract year & month for grouping
df["Order Year"] = df["order date (DateOrders)"].dt.year
df["Order Month"] = df["order date (DateOrders)"].dt.to_period("M").astype(str)

print("Clean shape:", df.shape)
print("Years in data:", sorted(df["Order Year"].unique()))

# --- KPI 1: Late delivery rate ---
late_rate = df["Late_delivery_risk"].mean() * 100
print(f"\nLate delivery rate: {late_rate:.1f}%")

# --- KPI 2: Average shipping delay (real vs scheduled) ---
df["Shipping Delay"] = df["Days for shipping (real)"] - df["Days for shipment (scheduled)"]
print(f"Avg shipping delay: {df['Shipping Delay'].mean():.2f} days")

# --- KPI 3: Total sales & profit by market ---
market_summary = df.groupby("Market").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Order Profit Per Order", "sum"),
    Num_Orders=("Order Id", "nunique")
).round(2).sort_values("Total_Sales", ascending=False)
print("\nSales & Profit by Market:\n", market_summary)

# --- KPI 4: On-time delivery rate by Shipping Mode ---
ontime = df.groupby("Shipping Mode")["Late_delivery_risk"].agg(
    Late_Rate=lambda x: round(x.mean() * 100, 1),
    Total_Orders="count"
)
print("\nOn-time performance by Shipping Mode:\n", ontime)

# --- CHART 1: Monthly sales trend ---
monthly = df.groupby("Order Month")["Sales"].sum().reset_index()
plt.figure(figsize=(14, 4))
plt.plot(monthly["Order Month"], monthly["Sales"], color="#378ADD", linewidth=2)
plt.xticks(monthly["Order Month"][::3], rotation=45)
plt.title("Monthly Sales Trend")
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig("chart_monthly_sales.png", dpi=150)
plt.show()
print("Chart saved!")

# --- CHART 2: Late delivery rate by shipping mode ---
plt.figure(figsize=(7, 4))
sns.barplot(data=df, x="Shipping Mode", y="Late_delivery_risk",
            estimator=lambda x: x.mean()*100, color="#7F77DD")
plt.ylabel("Late Delivery Rate (%)")
plt.title("Late Delivery Rate by Shipping Mode")
plt.tight_layout()
plt.savefig("chart_late_delivery.png", dpi=150)
plt.show()
print("Done!")