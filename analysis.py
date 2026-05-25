import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv("data/employees.csv")

print("=== FIRST 5 ROWS ===")
print(df.head())

print("\n=== SHAPE ===")
print(df.shape)  # while didnt we use () here?

print("\n=== COLUNN NAMES ===")
print(df.columns.tolist())

print("\n=== DATA TYPES ===")
print(df.dtypes)

print("\n=== BASIC STATS ===")
print(df.describe())

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())


# ── Phase 2: Cleaning ───────────────────────────────
# Step 1 — standardise column names
df.columns = df.columns.str.lower().str.strip()
print("\n=== COLUMN NAMES FIXED ===")
print(df.columns.tolist())


# Step 2 — fix ALL CAPS names
df["name"] = df["name"].str.title()
print("\n=== FIRST 5 NAMES AFTER FIX ===")

# Step 3 — fix leading whitespace in location
print("\n=== BEFORE LOCATION FIX ===")
print(df["location"].value_counts())

df["location"] = df["location"].str.strip()

print("\n=== AFTER LOCATION FIX ===")
print(df["location"].value_counts())

# Step 4 — handle missing values
print("\n=== MISSING VALUES BEFORE FIX ===")
print(df[["age", "salary", "performancerating"]].isnull().sum())

df["age"] = df["age"].fillna(df["age"].median())
df["salary"] = df["salary"].fillna(df["salary"].median())
df["performancerating"] = df["performancerating"].fillna(
    df["performancerating"].median()
)

print("\n=== MISSING VALUES AFTER FIX ===")
print(df[["age", "salary", "performancerating"]].isnull().sum())

# Step 5 — remove duplicates
print("\n=== SHAPE BEFORE DUPLICATE REMOVAL ===")
print(df.shape)

print("\n=== DUPLICATE ROWS ===")
print(df[df.duplicated()])

df = df.drop_duplicates()

print("\n=== SHAPE AFTER DUPLICATE REMOVAL ===")
print(df.shape)

df.to_csv("data/employees_cleaned.csv", index=False)
print("\n=== CLEANED DATASET SAVED TO data ===")
print("saved to data/employees_cleaned.csv")
print(f"final shape:{df.shape}")


# ── Phase 3: Exploratory Analysis ───────────────────
# load clean data
df = pd.read_csv("data/employees_cleaned.csv")

# Q1 — headcount per department
print("\n=== HEADCOUNT PER DEPARTMENT ===")
print(df["department"].value_counts())

# Q2 — average salary by department
print("\n==== AVERAGE SALARY PER DEPARTMENT ====")
print(df.groupby("department")["salary"].mean().sort_values(ascending=False).round(0))

print("\n=== Q3: AVERAGE PERFORMANCE RATING BY DEPARTMENT ===")
print(
    df.groupby("department")["performancerating"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

# Q4 — employee status breakdown
print("\n=== EMPLOYEE STATUS BREAKDOWN ===")
counts = df["status"].value_counts()
percentages = (df["status"].value_counts(normalize=True) * 100).round(1)
summary = pd.DataFrame({"Count": counts, "Percentage": percentages})
print(summary)

# Q5 — top 5 highest paid employees
print("\n=== TOP 5 HIGHEST PAID EMPLOYEES ===")
top5 = (
    df[["name", "department", "role", "salary"]]
    .sort_values("salary", ascending=False)
    .head()
)
print(top5)


# ── Phase 4: Visualisation ───────────────────────────
headcount = df["department"].value_counts()

plt.figure(figsize=(8, 5))
sns.barplot(x=headcount.index, y=headcount.values, color="skyblue")
plt.title("Headcount per Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("charts/headcount_by_department.png")
plt.close()
print("\n===Chart 1 saved====")

# Chart 2 — average salary by department

avg_salary = (
    df.groupby("department")["salary"].mean().sort_values(ascending=False).round(0)
)
plt.figure(figsize=(8, 5))
sns.barplot(x=avg_salary.index, y=avg_salary.values, color="salmon")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.savefig("charts/avg_salary_by_department.png")
plt.close()
print("\n===Chart 2 saved====")

# chart 3 — performance rating distribution

performance_counts = (
    df.groupby("department")["performancerating"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)
plt.figure(figsize=(8, 5))
sns.barplot(x=performance_counts.index, y=performance_counts.values, color="lightgreen")
plt.title("Average Performance Rating by Department")
plt.xlabel("Department")
plt.ylabel("Average Performance Rating")
plt.tight_layout()
plt.savefig("charts/performance_by_department.png")
plt.close()
print("\n===Chart 3 saved====")

# Chart 4 — salary distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["salary"], bins=20, kde=True, color="orchid")
plt.title("Salary Distribution")
plt.xlabel("Salary (in naira)")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("charts/salary_distribution.png")
plt.close()
print("\n===Chart 4 saved====")


# ── Phase 5: Insight Report ──────────────────────────
report = f"""
=====================================================
EMPLOYEE DATA ANALYSIS REPORT 
   EMPLOYEE DATA ANALYSIS REPORT
   Genrated by: Olabamiji Nicholas Ifedayo
=======================================================

DATASET OVERVIEW
-----------------
Total employees: {len(df)}
Total columns: {df.shape[1]}
Data Status: Cleaned and verified!

CLEANING SUMMARY
----------------
- Standardised all column names to lowercase
- Fixed 7 ALL CAPS employee names to Title Case
- Removed leading whitespace from 8 location entries
- Filled 7 missing age values with median
- Filled 6 missing salary values with median
- Filled 13 missing performance ratings with median
- Removed 4 duplicate rows



HEADCOUNT BY DEPARTMENT
------------------------
{df["department"].value_counts().to_string()}

AVERAGE SALARY BY DEPARTMENT (₦)
----------------------------------
{df.groupby("department")["salary"].mean().sort_values(ascending=False).round(0).to_string()}

AVERAGE PERFORMANCE RATING BY DEPARTMENT
------------------------------------------
{df.groupby("department")["performancerating"].mean().sort_values(ascending=False).round(2).to_string()}

EMPLOYEE STATUS BREAKDOWN
--------------------------
{df["status"].value_counts().to_string()}

TOP 5 HIGHEST PAID EMPLOYEES
------------------------------
{df[["name","department","role","salary"]].sort_values("salary", ascending=False).head().to_string()}

KEY INSIGHTS
-------------
1. Operations is the largest department ({df[df["department"] == "Operations"].shape[0]} employees)
   and also the highest paying (avg ₦{df.groupby("department")["salary"].mean()["Operations"]:,.0f})

2. Admin has the highest average performance rating
   ({df.groupby("department")["performancerating"].mean()["Admin"]:.2f} out of 5.0)

3. Finance has the lowest performance rating
   ({df.groupby("department")["performancerating"].mean()["Finance"]:.2f} out of 5.0)
   despite being the third highest paying department

4. {df[df["status"] == "Active"].shape[0]} employees ({df[df["status"] == "Active"].shape[0] / len(df) * 100:.1f}%) are currently active
   {df[df["status"] == "Resigned"].shape[0]} employees ({df[df["status"] == "Resigned"].shape[0] / len(df) * 100:.1f}%) have resigned
   {df[df["status"] == "Terminated"].shape[0]} employees ({df[df["status"] == "Terminated"].shape[0] / len(df) * 100:.1f}%) were terminated
   Total attrition rate: {(df[df["status"] != "Active"].shape[0] / len(df) * 100):.1f}%

5. Highest paid employee is a Receptionist (flag for HR review)
   {df.loc[df["salary"].idxmax(), "name"]} — ₦{df["salary"].max():,.0f}

RECOMMENDATIONS
----------------
1. Investigate HR and Finance underperformance relative to pay
2. Review Receptionist salary anomaly flagged in top 5 earners
3. Address 37.5% attrition rate — exit interview data recommended
4. Consider performance improvement plans for Sales and HR departments


================================================
   END OF REPORT
================================================


"""

with open("report.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("Report saved to report.txt")
