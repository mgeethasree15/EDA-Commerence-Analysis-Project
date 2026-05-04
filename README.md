# Customer Spending Behavior — Exploratory Data Analysis (EDA)

Have you ever wondered what makes a customer spend more? Is it their age? Their income? Their gender?  
This project digs into exactly that — using real-world style customer data to uncover patterns in how people shop and spend.

---

## What This Project Is About

This is an **Exploratory Data Analysis (EDA)** project. EDA is basically the process of looking at a dataset from every angle before jumping to conclusions — cleaning it up, understanding what's in it, and finding patterns that tell a story.

In this project, we analyze **500 e-commerce customers** and explore:
- How old are they, how much do they earn, and how much do they spend?
- Does income actually mean higher spending?
- Which age group spends the most?
- Do male and female customers behave differently?

By the end, we have clear visual answers to all of these questions.

---

## What's Inside This Project

```
eda_project/
├── data/
│   └── ecommerce_customers.csv   ← the dataset we analyze
├── outputs/
│   └── (all charts get saved here when you run the code)
├── generate_data.py              ← creates the dataset
├── eda_analysis.py               ← the main analysis file
└── README.md                     ← you're reading this!
```

---

## The Dataset

The dataset has **500 rows** — one row per customer — with these columns:

| Column | What It Means |
|--------|---------------|
| `CustomerID` | A unique number for each customer |
| `Gender` | Male or Female |
| `Age` | Customer's age (18 to 70) |
| `Annual Income (k$)` | How much they earn per year, in thousands of dollars |
| `Spending Score (1-100)` | A score from 1–100 showing how much/often they spend. Higher = spends more |

> **Note:** The dataset has a small number of missing values on purpose (about 3%) to make it realistic — just like real-world data.

---

## What the Analysis Does — Step by Step

You don't need to be a data expert to follow along. Here's exactly what happens when you run the code:

**Step 1 — Load the data**
The code reads the CSV file and shows you a quick preview of what it looks like.

**Step 2 — Data cleaning**
Before analyzing anything, we fix the data:
- Find and count missing values
- Fill missing ages and incomes with the median (the middle value — more reliable than average)
- Remove any duplicate rows

**Step 3 — Descriptive statistics**
We look at basic numbers: What's the average age? What's the minimum income? What's the highest spending score? This gives a "big picture" feel for the data.

**Step 4 — Univariate analysis** *(looking at one column at a time)*
We plot histograms for Age, Income, and Spending Score to see how they're distributed. Are most customers young or old? Do most earn a lot or a little?

**Step 5 — Gender analysis**
We check how many male vs female customers there are, and whether one group tends to spend more than the other.

**Step 6 — Bivariate analysis** *(looking at two columns together)*
We plot scatter charts to see:
- Does higher income lead to higher spending?
- Do younger people spend more than older people?

**Step 7 — Correlation heatmap**
A heatmap that shows how strongly each variable is related to the others. Think of it like a relationship scorecard between all columns.

**Step 8 — Age group segmentation**
We group customers into age bands (18–25, 26–35, etc.) and compare their average spending scores. Which age group is the biggest spender?

**Step 9 — Income quartile analysis**
We split customers into 4 income groups (low, mid-low, mid-high, high) and see how their spending compares. You might be surprised — higher income doesn't always mean higher spending!

---

## Charts You'll Get

After running the code, 6 charts will be saved in the `outputs/` folder:

| Chart | What It Shows |
|-------|---------------|
| `01_univariate_distribution.png` | Distribution of Age, Income, and Spending Score |
| `02_gender_analysis.png` | Gender split and spending by gender |
| `03_bivariate_analysis.png` | Income vs Spending, Age vs Spending |
| `04_correlation_heatmap.png` | How strongly the variables relate to each other |
| `05_age_group_spending.png` | Average spending score per age group |
| `06_income_quartile_spending.png` | Average spending score per income level |

---

## What We Found (Key Insights)

Here's a summary of the most interesting findings:

- **Young customers (18–25) spend the most** — they have the highest average spending score even though they don't always earn the most
- **Higher income does not always mean higher spending** — mid-income customers often spend a higher proportion of what they earn
- **Age and spending are negatively correlated** — as age goes up, spending tends to go down
- **Female customers** show a slightly higher average spending score than male customers
- **High-income customers (Q4)** do spend the most in absolute terms, but the gap is not as large as you would expect

---

## How to Run This Project

You need **Python** installed on your computer. If you have it, follow these steps:

**Step 1 — Install the required libraries**

Open your terminal and run:
```bash
pip install pandas numpy matplotlib seaborn
```

**Step 2 — Generate the dataset**
```bash
python generate_data.py
```
This creates the `ecommerce_customers.csv` file inside the `data/` folder.

**Step 3 — Run the analysis**
```bash
python eda_analysis.py
```
This will clean the data, print insights in the terminal, and save all 6 charts to the `outputs/` folder.

That's it. The whole thing runs in under a minute.

---

## Tools Used

| Tool | What It's Used For |
|------|--------------------|
| Python | The programming language everything is written in |
| Pandas | Loading, cleaning, and working with the data |
| NumPy | Numerical calculations |
| Matplotlib | Drawing the charts |
| Seaborn | Making the charts look clean and professional |

---

## Who Is This For?

This project is a good reference for:
- Anyone learning data analysis and wanting to see a full EDA from start to finish
- Recruiters or hiring managers who want to see how data is approached and explored
- Anyone curious about what EDA actually looks like in practice

No prior experience needed to read through the code — it is commented clearly so you can follow along line by line.
