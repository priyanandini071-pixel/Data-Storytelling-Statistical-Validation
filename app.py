import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


st.set_page_config(
    page_title="ApexPlanet Data Storytelling",
    layout="wide"
)


st.title(
"📊 ApexPlanet Data Storytelling & Statistical Validation"
)


# Load Dataset

@st.cache_data
def load_data():

    return pd.read_excel(
        "ApexPlanet_DataAnalytics_Dataset (1).xlsx"
    )


df = load_data()



st.success(
"Dataset Loaded Successfully"
)


# Sidebar

menu = st.sidebar.selectbox(
"Select Section",
[
"Business Overview",
"EDA",
"Visualization",
"Hypothesis Testing",
"Conclusion"
]
)



# ------------------------
# Overview
# ------------------------

if menu=="Business Overview":


    st.header(
    "Business Objective"
    )


    st.write(
    """
    The objective of this analysis is to
    identify patterns, trends and
    actionable insights from business data.

    Data analysis helps organizations
    improve decision making and optimize
    business strategies.
    """
    )


    col1,col2,col3=st.columns(3)


    col1.metric(
    "Total Records",
    len(df)
    )


    col2.metric(
    "Columns",
    len(df.columns)
    )


    col3.metric(
    "Missing Values",
    df.isnull().sum().sum()
    )



# ------------------------
# EDA
# ------------------------

elif menu=="EDA":


    st.header(
    "Exploratory Data Analysis"
    )


    st.subheader(
    "Dataset Preview"
    )

    st.dataframe(df)


    st.subheader(
    "Statistics"
    )

    st.write(
    df.describe()
    )


    st.subheader(
    "Missing Data"
    )

    st.write(
    df.isnull().sum()
    )



# ------------------------
# Visualization
# ------------------------

elif menu=="Visualization":


    st.header(
    "Data Visualization"
    )


    numeric=df.select_dtypes(
    include=np.number
    )


    column=st.selectbox(
    "Choose Column",
    numeric.columns
    )


    fig,ax=plt.subplots()


    sns.histplot(
    df[column],
    kde=True,
    ax=ax
    )


    st.pyplot(fig)



    fig,ax=plt.subplots()


    sns.boxplot(
    y=df[column],
    ax=ax
    )


    st.pyplot(fig)



    if len(numeric.columns)>1:


        st.subheader(
        "Correlation"
        )


        fig,ax=plt.subplots(
        figsize=(8,5)
        )


        sns.heatmap(
        numeric.corr(),
        annot=True,
        ax=ax
        )


        st.pyplot(fig)



# ------------------------
# Hypothesis Testing
# ------------------------

elif menu=="Hypothesis Testing":


    st.header(
    "Statistical Validation"
    )


    numeric=df.select_dtypes(
    include=np.number
    )


    col=st.selectbox(
    "Select Numeric Column",
    numeric.columns
    )


    data=df[col].dropna()


    group1=data[:50]

    group2=data[50:100]


    t,p=stats.ttest_ind(
    group1,
    group2
    )


    st.write(
    "T Value:",
    t
    )


    st.write(
    "P Value:",
    p
    )


    if p<0.05:

        st.success(
        "Significant difference found"
        )

    else:

        st.warning(
        "No significant difference"
        )



# ------------------------
# Conclusion
# ------------------------

else:


    st.header(
    "Business Recommendations"
    )


    st.write(
    """
    Key Findings:

    1. Data patterns were identified.
    2. Important variables were analyzed.
    3. Statistical testing validated insights.

    Recommendations:

    • Improve decision making using analytics.
    • Focus on important business factors.
    • Use data driven strategies.
    """
    )