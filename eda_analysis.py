# ============================================================
# Exploratory Data Analysis — E-Commerce Customer Dataset
# Author: Geethasree Manikonda
# Tools: Python · Pandas · NumPy · Matplotlib · Seaborn
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# ── Style ────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({"figure.dpi": 120, "figure.figsize": (10, 5)})

# ── 1. LOAD DATA ─────────────────────────────────────────────
df = pd.read_csv("data/ecommerce_customers.csv")
print("Shape:", df.shape)
print("\nColumn Types:\n", df.dtypes)
print("\nFirst 5 rows:\n", df.head())

# ── 2. DATA QUALITY CHECK ─────────────────────────────────────
print("\n=== Missing Values ===")
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
print(pd.DataFrame({"missing": missing, "pct": missing_pct})[missing > 0])

print("\n=== Duplicates:", df.duplicated().sum(), "===")

# Drop duplicates
df = df.drop_duplicates()

# Fill or drop missing values
df["Age"].fillna(df["Age"].median(), inplace=True)
df["Annual Income (k$)"].fillna(df["Annual Income (k$)"].median(), inplace=True)
df.dropna(inplace=True)

print("\nCleaned shape:", df.shape)

# ── 3. DESCRIPTIVE STATISTICS ─────────────────────────────────
print("\n=== Descriptive Statistics ===")
print(df.describe().round(2))

# ── 4. UNIVARIATE ANALYSIS ────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Univariate Analysis — Key Numeric Features", fontsize=14, fontweight="bold")

for ax, col in zip(axes, ["Age", "Annual Income (k$)", "Spending Score (1-100)"]):
    sns.histplot(df[col], bins=25, kde=True, ax=ax, color="#4C72B0")
    ax.set_title(col)
    ax.set_xlabel("")

plt.tight_layout()
plt.savefig("outputs/01_univariate_distribution.png")
plt.close()
print("Saved: 01_univariate_distribution.png")

# ── 5. CATEGORICAL ANALYSIS ───────────────────────────────────
if "Gender" in df.columns:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle("Gender Distribution & Avg Spending Score", fontsize=13, fontweight="bold")

    gender_counts = df["Gender"].value_counts()
    axes[0].pie(gender_counts, labels=gender_counts.index, autopct="%1.1f%%",
                colors=["#4C72B0", "#DD8452"], startangle=90)
    axes[0].set_title("Gender Split")

    gender_spending = df.groupby("Gender")["Spending Score (1-100)"].mean().sort_values()
    sns.barplot(x=gender_spending.index, y=gender_spending.values, ax=axes[1],
                palette=["#4C72B0", "#DD8452"])
    axes[1].set_title("Avg Spending Score by Gender")
    axes[1].set_ylabel("Avg Spending Score")

    plt.tight_layout()
    plt.savefig("outputs/02_gender_analysis.png")
    plt.close()
    print("Saved: 02_gender_analysis.png")

# ── 6. BIVARIATE ANALYSIS ─────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Bivariate Analysis", fontsize=13, fontweight="bold")

sns.scatterplot(data=df, x="Annual Income (k$)", y="Spending Score (1-100)",
                hue="Gender" if "Gender" in df.columns else None,
                alpha=0.7, ax=axes[0])
axes[0].set_title("Income vs Spending Score")

sns.scatterplot(data=df, x="Age", y="Spending Score (1-100)",
                hue="Gender" if "Gender" in df.columns else None,
                alpha=0.7, ax=axes[1])
axes[1].set_title("Age vs Spending Score")

plt.tight_layout()
plt.savefig("outputs/03_bivariate_analysis.png")
plt.close()
print("Saved: 03_bivariate_analysis.png")

# ── 7. CORRELATION HEATMAP ────────────────────────────────────
numeric_df = df.select_dtypes(include=np.number)
corr = numeric_df.corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            square=True, linewidths=0.5, cbar_kws={"shrink": 0.8})
plt.title("Correlation Heatmap", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/04_correlation_heatmap.png")
plt.close()
print("Saved: 04_correlation_heatmap.png")

# ── 8. AGE GROUP SEGMENTATION ─────────────────────────────────
bins = [18, 25, 35, 45, 55, 70]
labels = ["18–25", "26–35", "36–45", "46–55", "55+"]
df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)

age_spending = df.groupby("Age Group")["Spending Score (1-100)"].mean().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(data=age_spending, x="Age Group", y="Spending Score (1-100)", palette="Blues_d")
plt.title("Average Spending Score by Age Group", fontsize=13, fontweight="bold")
plt.ylabel("Avg Spending Score")
plt.xlabel("Age Group")
plt.tight_layout()
plt.savefig("outputs/05_age_group_spending.png")
plt.close()
print("Saved: 05_age_group_spending.png")

# ── 9. INCOME QUARTILE ANALYSIS ───────────────────────────────
df["Income Quartile"] = pd.qcut(df["Annual Income (k$)"], q=4,
                                 labels=["Q1 Low", "Q2 Mid-Low", "Q3 Mid-High", "Q4 High"])

income_spending = df.groupby("Income Quartile")["Spending Score (1-100)"].mean().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(data=income_spending, x="Income Quartile", y="Spending Score (1-100)",
            palette="OrRd")
plt.title("Avg Spending Score by Income Quartile", fontsize=13, fontweight="bold")
plt.ylabel("Avg Spending Score")
plt.xlabel("Income Quartile")
plt.tight_layout()
plt.savefig("outputs/06_income_quartile_spending.png")
plt.close()
print("Saved: 06_income_quartile_spending.png")

# ── 10. KEY INSIGHTS SUMMARY ──────────────────────────────────
print("\n" + "="*55)
print("KEY INSIGHTS")
print("="*55)
print(f"  Total customers analyzed : {len(df):,}")
print(f"  Avg Age                  : {df['Age'].mean():.1f} years")
print(f"  Avg Annual Income        : ${df['Annual Income (k$)'].mean():.1f}k")
print(f"  Avg Spending Score       : {df['Spending Score (1-100)'].mean():.1f}/100")

if "Gender" in df.columns:
    top_gender = df.groupby("Gender")["Spending Score (1-100)"].mean().idxmax()
    print(f"  Higher avg spending      : {top_gender}")

top_age = age_spending.loc[age_spending["Spending Score (1-100)"].idxmax(), "Age Group"]
print(f"  Highest spending age grp : {top_age}")
top_income = income_spending.loc[income_spending["Spending Score (1-100)"].idxmax(), "Income Quartile"]
print(f"  Highest spending income  : {top_income}")
print("="*55)
print("\nAll charts saved to outputs/")
