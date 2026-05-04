import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

genders = np.random.choice(["Male", "Female"], n)
ages = np.random.randint(18, 70, n)
incomes = np.random.randint(15, 137, n)

# Spending score influenced by age and income with noise
spending = (
    40
    + (incomes - 15) * 0.25
    - (ages - 18) * 0.3
    + np.where(genders == "Female", 5, 0)
    + np.random.normal(0, 12, n)
).clip(1, 100).astype(int)

df = pd.DataFrame({
    "CustomerID": range(1, n + 1),
    "Gender": genders,
    "Age": ages,
    "Annual Income (k$)": incomes,
    "Spending Score (1-100)": spending,
})

# Introduce ~3% missing values for realism
for col in ["Age", "Annual Income (k$)"]:
    mask = np.random.choice([True, False], n, p=[0.03, 0.97])
    df.loc[mask, col] = np.nan

df.to_csv("data/ecommerce_customers.csv", index=False)
print(f"Dataset saved: {len(df)} rows")
print(df.head())
