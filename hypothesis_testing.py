import os
import pandas as pd
import scipy.stats as stats

print("===================================")
print(" ApexPlanet Task 4")
print(" Hypothesis Testing")
print("===================================\n")

# ----------------------------
# Check Dataset
# ----------------------------

file_name = "ApexPlanet_DataAnalytics_Dataset (1).xlsx"

if not os.path.exists(file_name):
    print(f"ERROR: '{file_name}' not found.")
    print("Place the Excel file in the project folder.")
    exit()

# ----------------------------
# Load Dataset
# ----------------------------

try:
    df = pd.read_excel(file_name)
    print("Dataset loaded successfully.\n")
except Exception as e:
    print("Error while reading Excel file:")
    print(e)
    exit()

print("First 5 Rows\n")
print(df.head())

print("\nColumns")
print(df.columns.tolist())

print("\nShape")
print(df.shape)

# ----------------------------
# Descriptive Statistics
# ----------------------------

print("\nDescriptive Statistics\n")
print(df.describe(include="all"))

# ----------------------------
# Numeric Columns
# ----------------------------

numeric = df.select_dtypes(include="number")

if numeric.empty:
    print("\nNo numeric columns found.")
    exit()

print("\nNumeric Columns:")
print(numeric.columns.tolist())

# ----------------------------
# Select Column
# ----------------------------

column = numeric.columns[0]

print(f"\nUsing column: {column}")

values = numeric[column].dropna()

if len(values) < 20:
    print("Not enough numeric values for hypothesis testing.")
    exit()

mid = len(values) // 2

group1 = values.iloc[:mid]
group2 = values.iloc[mid:]

# ----------------------------
# T Test
# ----------------------------

t_value, p_value = stats.ttest_ind(
    group1,
    group2,
    equal_var=False
)

print("\n============================")
print("Independent T-Test Result")
print("============================")

print("T Statistic :", round(t_value,4))
print("P Value     :", round(p_value,4))

alpha = 0.05

if p_value < alpha:
    conclusion = "Reject Null Hypothesis"
else:
    conclusion = "Fail to Reject Null Hypothesis"

print("\nConclusion:")
print(conclusion)

# ----------------------------
# Save Results
# ----------------------------

os.makedirs("outputs", exist_ok=True)

result = pd.DataFrame({
    "Test": ["Independent T-Test"],
    "Column": [column],
    "T Statistic": [t_value],
    "P Value": [p_value],
    "Alpha": [alpha],
    "Conclusion": [conclusion]
})

result.to_csv(
    "outputs/hypothesis_results.csv",
    index=False
)

print("\nResults saved successfully.")
print("outputs/hypothesis_results.csv")