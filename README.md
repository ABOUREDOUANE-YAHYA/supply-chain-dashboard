#  Supply Chain KPI Dashboard

> An interactive dashboard analyzing 180,000+ orders from a global supply chain dataset,
> built to identify delivery performance issues, market trends, and product profitability.

---

## Demo

![Dashboard Preview](chart_monthly_sales.png)

---

## Problem Statement

In a global supply chain with 180k+ orders across 5 markets, how can we:
- Identify **why 54.8% of orders are delivered late** ?
- Find which **markets and products** generate the most profit ?
- Track **monthly sales trends** to detect seasonality ?

---

## Key Insights

|          KPI           |           Value          |
|------------------------|--------------------------|
| Total Orders           |         180,519          |
| Late Delivery Rate     |         54.8%            | 
| Best Market by Sales   |      Europe ($10.8M)     |
| Worst Shipping Mode    | First Class (95.3% late) |
| Avg Shipping Delay     |        0.57 days         |

### Findings
- **First Class shipping** has the highest late delivery rate (95.3%) — counterintuitive and worth investigating
- **Standard Class** performs best (38.1% late) despite being the cheapest option
- **Europe and LATAM** dominate sales, together accounting for 57% of total revenue

---

## Tech Stack

| Tool                 |           Usage          |
|----------------------|--------------------------|
| Python               | Data cleaning & analysis |
| pandas               | Data manipulation        |
| matplotlib / seaborn | Data visualization       |
| Streamlit            | Interactive dashboard    |

---

## Project Structure
Supply_Chain_KPI_Dashboard/
├── DataCoSupplyChainDataset.csv   # Raw dataset (not pushed to GitHub)
├── explore.py                     # Initial data exploration
├── clean_analyze.py               # Data cleaning + KPI computation
├── dashboard.py                   # Streamlit dashboard
└── README.md                      # You are here

---

## How to Run

```bash
# 1. Clone the repo
git clone https://github.com/ton-username/supply-chain-dashboard.git
cd supply-chain-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the dashboard
streamlit run dashboard.py
```

---

## Dataset

- **Source:** [DataCo Smart Supply Chain — Kaggle](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
- **Size:** 180,519 rows × 53 columns
- **Period:** 2015 – 2018

---

## Author

**Yahya Abouredouane**
Master IMI — FSTS Settat
[LinkedIn](https://www.linkedin.com/in/yahya-abouredouane-v200420/) · [GitHub](https://github.com/ABOUREDOUANE-YAHYA)