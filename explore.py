import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- LOAD ---
df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding="latin-1")

# --- FIRST LOOK ---
print("Shape:", df.shape)
print("\nColumns:\n", df.columns.tolist())
print("\nFirst 5 rows:\n", df.head())
print("\nMissing values:\n", df.isnull().sum()[df.isnull().sum() > 0])
print("\nData types:\n", df.dtypes)