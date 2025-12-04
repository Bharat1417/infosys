
# Infosys_FitPulse - Fixed VS Code file
# Handles missing Customer_ID, different column name variants, and avoids chained-assignment warnings.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

# ---------- Config: change if needed ----------
DATA_PATH = r"D:\infosys\health_dataset.csv"   # your file path
OUT_DIR = "./outputs_fixed"
os.makedirs(OUT_DIR, exist_ok=True)

# ---------- Load data ----------
df = pd.read_csv(DATA_PATH)
print("Loaded:", DATA_PATH)
#print(df.head())
print(df.to_string())
# ---------- Normalize column names (lowercase keys) ----------
# Create a mapping based on common variants in your CSV
col_map = {}
for c in df.columns:
    lc = c.strip().lower()
    if lc in ["customer_id", "customer id", "cust_id", "custid", "customerid"]:
        col_map[c] = "Customer_ID"
    elif lc in ["gender", "sex"]:
        col_map[c] = "gender"
    elif "pulse" in lc and "rate" in lc:
        col_map[c] = "pulse_Rate"
    elif lc in ["pulse_rate", "pulse-rate", "pulse"]:
        col_map[c] = "pulse_Rate"
    elif "heart" in lc and ("beat" in lc or "bpm" in lc):
        col_map[c] = "heart_beat_per_minute"
    elif lc in ["heart_beat_per_minute", "heart_beat", "heart beat per minute", "heartbeat", "heart_rate", "heart rate"]:
        col_map[c] = "heart_beat_per_minute"
    elif "step" in lc:
        col_map[c] = "steps"
    elif "calor" in lc:
        col_map[c] = "calories"
    elif "blood" in lc and "oxygen" in lc:
        col_map[c] = "blood_oxygen"
    elif "sleep" in lc:
        col_map[c] = "sleep_hours"
    else:
        # keep other columns as-is
        col_map[c] = c.strip()

df = df.rename(columns=col_map)
print("\nColumns after normalization:\n", df.columns.tolist())

# ---------- Handle Customer_ID missing values ----------
# If Customer_ID column exists but has missing values, fill them with a stable string id.
if "Customer_ID" in df.columns:
    mask = df["Customer_ID"].isna() | (df["Customer_ID"].astype(str).str.strip() == "")
    if mask.any():
        # create replacement ids like CUST_0, CUST_1... for missing rows
        replacements = ["CUST_"+str(i) for i in df.index[mask]]
        df.loc[mask, "Customer_ID"] = replacements
    # ensure Customer_ID is string type
    df["Customer_ID"] = df["Customer_ID"].astype(str)
else:
    # If no Customer_ID column, create one from the index
    df.insert(0, "Customer_ID", ["CUST_"+str(i) for i in df.index])

# ---------- Convert numeric columns safely and fill missing with median ----------
numeric_candidates = ["pulse_Rate", "heart_beat_per_minute", "steps", "calories", "blood_oxygen", "sleep_hours"]
for col in numeric_candidates:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        median_val = float(df[col].median(skipna=True))
        df[col] = df[col].fillna(median_val)  # assign back, avoid inplace on views

# ---------- Standardize gender values and fill missing ----------
if "gender" in df.columns:
    # strip and capitalize first letter
    df["gender"] = df["gender"].astype(str).str.strip().replace({"nan":"Unknown", "": "Unknown"})
    # normalize common values
    df["gender"] = df["gender"].replace({"M":"Male", "F":"Female", "m":"Male", "f":"Female"})
    df["gender"] = df["gender"].fillna("Unknown")
else:
    df["gender"] = "Unknown"

print("\nAfter cleaning preview:\n", df.head())

# ---------- Basic info ----------
print("\nData info:")
print(df.info())

# ---------- Plots: Use try/except to avoid crashes if columns missing ----------
sns.set(style="whitegrid")

# 1) Line plot: heart_beat_per_minute vs Customer_ID
try:
    plt.figure(figsize=(10,4))
    # Use a numeric x-axis for plotting order but label ticks with Customer_ID for readability
    x_numeric = np.arange(len(df))
    y = df["heart_beat_per_minute"]
    plt.plot(x_numeric, y, marker='o', linewidth=1)
    plt.xticks(ticks=x_numeric, labels=df["Customer_ID"], rotation=45, fontsize=8)
    plt.title("Heart Beat Per Minute for Each Customer")
    plt.xlabel("Customer ID")
    plt.ylabel("Heart Beat Per Minute")
    plt.tight_layout()
    out = os.path.join(OUT_DIR, "line_heartbeat.png")
    plt.savefig(out, dpi=300, bbox_inches="tight")
    print("Saved line plot ->", out)
    plt.show()
except Exception as e:
    print("Line plot error:", e)

# 2) Bar plot: average heart_beat_per_minute by gender
try:
    if "gender" in df.columns and "heart_beat_per_minute" in df.columns:
        plt.figure(figsize=(7,4))
        agg = df.groupby("gender", as_index=False)["heart_beat_per_minute"].mean()
        sns.barplot(data=agg, x="gender", y="heart_beat_per_minute", palette="Set2")
        plt.title("Average Heart Beat per Gender")
        out = os.path.join(OUT_DIR, "bar_avg_heartbeat_gender.png")
        plt.savefig(out, dpi=300, bbox_inches="tight")
        print("Saved bar plot ->", out)
        plt.show()
except Exception as e:
    print("Bar plot error:", e)

# 3) Pie chart: gender distribution
try:
    if "gender" in df.columns:
        plt.figure(figsize=(6,6))
        counts = df["gender"].value_counts()
        plt.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90)
        plt.title("Gender Distribution")
        out = os.path.join(OUT_DIR, "pie_gender_distribution.png")
        plt.savefig(out, dpi=300, bbox_inches="tight")
        print("Saved pie chart ->", out)
        plt.show()
except Exception as e:
    print("Pie chart error:", e)

# 4) Scatter: pulse_Rate vs heart_beat_per_minute colored by gender
try:
    if ("pulse_Rate" in df.columns) and ("heart_beat_per_minute" in df.columns):
        plt.figure(figsize=(8,5))
        sns.scatterplot(data=df, x="heart_beat_per_minute", y="pulse_Rate", hue="gender", s=100, edgecolor="k")
        plt.title("Pulse Rate vs Heart Beat Per Minute")
        out = os.path.join(OUT_DIR, "scatter_pulse_vs_heartbeat.png")
        plt.savefig(out, dpi=300, bbox_inches="tight")
        print("Saved scatter chart ->", out)
        plt.show()
except Exception as e:
    print("Scatter plot error:", e)

# 5) Correlation heatmap
try:
    numeric = df.select_dtypes(include=[np.number])
    if numeric.shape[1] >= 2:
        plt.figure(figsize=(8,6))
        corr = numeric.corr()
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", square=True)
        plt.title("Correlation Heatmap (numeric columns)")
        out = os.path.join(OUT_DIR, "correlation_heatmap.png")
        plt.savefig(out, dpi=300, bbox_inches="tight")
        print("Saved correlation heatmap ->", out)
        plt.show()
except Exception as e:
    print("Heatmap error:", e)

# 6) Interactive Plotly scatter (optional)
try:
    if ("pulse_Rate" in df.columns) and ("heart_beat_per_minute" in df.columns):
        fig = px.scatter(df, x="heart_beat_per_minute", y="pulse_Rate", color="gender",
                         hover_data=["Customer_ID"], title="Pulse vs Heart (interactive)")
        fig.show()
except Exception as e:
    print("Plotly error:", e)

# ---------- Save cleaned dataset ----------
cleaned_path = os.path.join(OUT_DIR, "health_dataset_cleaned.csv")
df.to_csv(cleaned_path, index=False)
print("Saved cleaned dataset ->", cleaned_path)
