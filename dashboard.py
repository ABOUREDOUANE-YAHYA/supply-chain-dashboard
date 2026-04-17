import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# --- CONFIG ---
st.set_page_config(page_title="Supply Chain Dashboard", layout="wide", page_icon="📦")

# --- STYLE ---
st.markdown("""
    <style>
    /* Background général */
    .stApp { background-color: #F8F9FC; }

    /* Cards des KPIs */
    [data-testid="metric-container"] {
        background-color: white;
        border: 1px solid #E8ECF0;
        border-radius: 12px;
        padding: 16px 20px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    }

    /* Valeur du KPI */
    [data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: 600;
        color: #1A1A2E;
    }

    /* Label du KPI */
    [data-testid="stMetricLabel"] {
        font-size: 13px;
        color: #6B7280;
        font-weight: 500;
    }

    /* Titres des sections */
    h2, h3 { color: #1A1A2E !important; font-weight: 600 !important; }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #1A1A2E;
    }
    [data-testid="stSidebar"] * { color: white !important; }

    /* Séparateur */
    hr { border-color: #E8ECF0; }
    </style>
""", unsafe_allow_html=True)

# --- LOAD & CACHE ---
@st.cache_data
def load_data():
    df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding="latin-1")
    df.drop(columns=[
        "Customer Email", "Customer Password", "Customer Street",
        "Customer Zipcode", "Order Zipcode", "Product Description",
        "Product Image", "Latitude", "Longitude"
    ], inplace=True)
    df["order date (DateOrders)"] = pd.to_datetime(df["order date (DateOrders)"])
    df["Order Year"] = df["order date (DateOrders)"].dt.year
    df["Order Month"] = df["order date (DateOrders)"].dt.to_period("M").astype(str)
    df["Shipping Delay"] = df["Days for shipping (real)"] - df["Days for shipment (scheduled)"]
    return df

df = load_data()

# --- SIDEBAR FILTERS ---
st.sidebar.title("📦 Filters")

# Filtre Année
years = sorted(df["Order Year"].unique())
selected_years = st.sidebar.multiselect(
    "Year", options=[int(y) for y in years],
    default=[]
)

# Filtre Marché
selected_markets = st.sidebar.multiselect(
    "Market", options=sorted(df["Market"].unique()),
    default=[]
)

# Filtre Shipping Mode
selected_modes = st.sidebar.multiselect(
    "Shipping Mode", options=sorted(df["Shipping Mode"].unique()),
    default=[]
)

# Filtre Segment client
selected_segments = st.sidebar.multiselect(
    "Customer Segment", options=sorted(df["Customer Segment"].unique()),
    default=[]
)

# Filtre Sales range
min_sales = float(df["Sales"].min())
max_sales = float(df["Sales"].max())
sales_range = st.sidebar.slider(
    "Sales per Order ($)",
    min_value=min_sales,
    max_value=max_sales,
    value=(min_sales, max_sales),
    step=10.0
)

# Bouton reset
if st.sidebar.button("🔄 Reset Filters"):
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.caption(f"📊 {len(df):,} total orders in dataset")

# --- APPLIQUER LES FILTRES ---
filtered = df.copy()

if selected_years:
    filtered = filtered[filtered["Order Year"].isin(selected_years)]
if selected_markets:
    filtered = filtered[filtered["Market"].isin(selected_markets)]
if selected_modes:
    filtered = filtered[filtered["Shipping Mode"].isin(selected_modes)]
if selected_segments:
    filtered = filtered[filtered["Customer Segment"].isin(selected_segments)]

filtered = filtered[
    (filtered["Sales"] >= sales_range[0]) &
    (filtered["Sales"] <= sales_range[1])
]

# Vérification si aucun résultat
if len(filtered) == 0:
    st.warning("⚠️ Aucun résultat pour ces filtres. Essaie de les élargir.")
    st.stop()

# --- HEADER ---
st.title("Supply Chain KPI Dashboard")
st.caption(f"Showing {len(filtered):,} orders — DataCo Global Supply Chain")

# --- KPI CARDS ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${filtered['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"${filtered['Order Profit Per Order'].sum():,.0f}")
col3.metric("Late Delivery Rate", f"{filtered['Late_delivery_risk'].mean()*100:.1f}%")
col4.metric("Avg Shipping Delay", f"{filtered['Shipping Delay'].mean():.2f} days")

st.markdown("---")

# --- ROW 1: Sales trend + Market breakdown ---
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Monthly Sales Trend")
    monthly = filtered.groupby("Order Month")["Sales"].sum().reset_index()
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.plot(monthly["Order Month"], monthly["Sales"], color="#378ADD", linewidth=2)
    ax.set_xticks(monthly["Order Month"][::3])
    ax.set_xticklabels(monthly["Order Month"][::3], rotation=45, fontsize=8)
    ax.set_ylabel("Sales ($)")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    st.pyplot(fig)

with col_b:
    st.subheader("Sales by Market")
    market_data = filtered.groupby("Market")["Sales"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.barh(market_data.index, market_data.values, color="#7F77DD")
    ax.set_xlabel("Total Sales ($)")
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    st.pyplot(fig)

# --- ROW 2: Late delivery + Shipping mode ---
col_c, col_d = st.columns(2)

with col_c:
    st.subheader("Late Delivery Rate by Shipping Mode")
    late_by_mode = filtered.groupby("Shipping Mode")["Late_delivery_risk"].mean() * 100
    fig, ax = plt.subplots(figsize=(8, 3))
    bars = ax.bar(late_by_mode.index, late_by_mode.values, color="#E24B4A")
    ax.set_ylabel("Late Rate (%)")
    ax.set_ylim(0, 100)
    for bar, val in zip(bars, late_by_mode.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f"{val:.1f}%", ha="center", fontsize=9)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    st.pyplot(fig)

with col_d:
    st.subheader("Profit by Department")
    dept_profit = filtered.groupby("Department Name")["Order Profit Per Order"].sum().sort_values(ascending=False).head(8)
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.barh(dept_profit.index, dept_profit.values, color="#1D9E75")
    ax.set_xlabel("Total Profit ($)")
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    st.pyplot(fig)
# --- ROW 3: Top 10 produits + Profit margin par catégorie ---
col_e, col_f = st.columns(2)

with col_e:
    st.subheader("Top 10 Produits les Plus Vendus")
    top_products = (
        filtered.groupby("Product Name")["Order Item Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(top_products["Product Name"], top_products["Order Item Quantity"],
            color="#378ADD")
    ax.invert_yaxis()
    ax.set_xlabel("Quantité vendue")
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    st.pyplot(fig)

with col_f:
    st.subheader("Profit Margin par Catégorie")
    cat_profit = (
        filtered.groupby("Category Name")
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Order Profit Per Order", "sum")
        )
        .reset_index()
    )
    cat_profit["Profit Margin (%)"] = (
        cat_profit["Total_Profit"] / cat_profit["Total_Sales"] * 100
    ).round(1)
    cat_profit = cat_profit.sort_values("Profit Margin (%)", ascending=False).head(10)

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.barh(cat_profit["Category Name"], cat_profit["Profit Margin (%)"],
                   color="#1D9E75")
    ax.invert_yaxis()
    ax.set_xlabel("Profit Margin (%)")
    for bar, val in zip(bars, cat_profit["Profit Margin (%)"]):
        ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                f"{val}%", va="center", fontsize=9)
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    st.pyplot(fig)
st.markdown("---")
st.caption("Built by Yahya Abouredouane · Supply Chain Analytics Portfolio Project")