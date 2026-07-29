import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from scipy import stats


# ==============================
# Folder Creation
# ==============================

os.makedirs("outputs/charts", exist_ok=True)


# ==============================
# Load Dataset
# ==============================

file_path = "ApexPlanet_DataAnalytics_Dataset (1).xlsx"

df = pd.read_excel(file_path)

print("Dataset Loaded")
print(df.head())


# ==============================
# Dataset Overview
# ==============================

plt.figure(figsize=(8,5))

df.count().plot(kind="bar")

plt.title("Dataset Overview")
plt.xlabel("Columns")
plt.ylabel("Number of Records")

plt.tight_layout()

plt.savefig(
    "outputs/charts/01_dataset_overview.png"
)

plt.close()



# ==============================
# Missing Values Analysis
# ==============================

missing = df.isnull().sum()

plt.figure(figsize=(8,5))

missing.plot(kind="bar")

plt.title("Missing Values Analysis")

plt.xlabel("Columns")
plt.ylabel("Missing Count")

plt.tight_layout()

plt.savefig(
    "outputs/charts/02_missing_values_analysis.png"
)

plt.close()



# ==============================
# Numerical Distribution
# ==============================

numeric_columns = df.select_dtypes(
    include="number"
).columns


if len(numeric_columns)>0:

    plt.figure(figsize=(8,5))

    df[numeric_columns[0]].hist()

    plt.title(
        f"Distribution of {numeric_columns[0]}"
    )

    plt.xlabel(
        numeric_columns[0]
    )

    plt.ylabel("Frequency")


    plt.tight_layout()

    plt.savefig(
        "outputs/charts/03_distribution.png"
    )

    plt.close()



# ==============================
# Correlation Heatmap
# ==============================

if len(numeric_columns)>1:

    plt.figure(figsize=(10,6))

    sns.heatmap(
        df[numeric_columns].corr(),
        annot=True
    )

    plt.title(
        "Correlation Heatmap"
    )

    plt.tight_layout()

    plt.savefig(
        "outputs/charts/06_correlation_heatmap.png"
    )

    plt.close()



# ==============================
# Statistical Validation
# T-Test Example
# ==============================

results=[]


if len(numeric_columns)>0:

    data=df[numeric_columns[0]].dropna()


    sample1=data[:len(data)//2]
    sample2=data[len(data)//2:]


    t,p=stats.ttest_ind(
        sample1,
        sample2
    )


    results.append(
        {
        "Test":"Independent T-Test",
        "T_Value":t,
        "P_Value":p,
        "Result":
        "Significant" if p<0.05
        else "Not Significant"
        }
    )



result_df=pd.DataFrame(results)


result_df.to_csv(
    "outputs/hypothesis_results.csv",
    index=False
)



# ==============================
# Cleaned Dataset Export
# ==============================

cleaned=df.drop_duplicates()

cleaned.to_csv(
    "outputs/cleaned_data.csv",
    index=False
)


print("\nAnalysis Completed Successfully")