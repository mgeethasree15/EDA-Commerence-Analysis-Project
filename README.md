# Exploratory Data Analysis — E-Commerce Customer Dataset

## Overview
End-to-end EDA on an e-commerce customer dataset to uncover spending patterns, demographic trends, and customer segmentation signals. Built as a fully reproducible Python analysis with automated chart exports.

## Tools & Libraries
- **Python** · Pandas · NumPy · Matplotlib · Seaborn

## Key Analysis Steps
1. **Data Quality Check** — missing value detection, duplicate removal, imputation
2. **Descriptive Statistics** — shape, distributions, summary metrics
3. **Univariate Analysis** — histograms + KDE for Age, Income, Spending Score
4. **Categorical Analysis** — gender split, avg spending by gender
5. **Bivariate Analysis** — Income vs Spending, Age vs Spending scatter plots
6. **Correlation Heatmap** — numeric feature relationships
7. **Age Group Segmentation** — avg spending score across 5 age bands
8. **Income Quartile Analysis** — spending behavior by income tier

## Key Insights
- Customers aged **18–25** show the highest average spending scores
- **Higher income quartiles** do not always correlate with higher spending — mid-income customers often spend more proportionally
- Moderate **negative correlation** between Age and Spending Score
- **Female customers** show slightly higher average spending scores

## How to Run
```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn

# Generate dataset
python generate_data.py

# Run full EDA
python eda_analysis.py
```

## Output Charts
All charts saved to `outputs/`:
| File | Description |
|------|-------------|
| `01_univariate_distribution.png` | Distribution of Age, Income, Spending Score |
| `02_gender_analysis.png` | Gender split + avg spending by gender |
| `03_bivariate_analysis.png` | Income vs Spending, Age vs Spending |
| `04_correlation_heatmap.png` | Feature correlation matrix |
| `05_age_group_spending.png` | Avg spending score by age group |
| `06_income_quartile_spending.png` | Avg spending score by income quartile |

## Project Structure
```
eda_project/
├── data/
│   └── ecommerce_customers.csv
├── outputs/
│   └── (charts generated on run)
├── generate_data.py
├── eda_analysis.py
└── README.md
```
