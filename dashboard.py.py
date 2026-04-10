import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Customer Satisfaction & Engagement Dashboard")

# Load dataset
df = pd.read_csv("customer_satisfaction_output.csv")

# Debug: show columns
# st.write("Columns in dataset:", df.columns.tolist())

# -------------------------------
# Section 1: Customer Overview
# -------------------------------
st.header("Customer Overview")
st.write("Preview of dataset:")
st.write(df.head())

# -------------------------------
# Section 2: User Engagement
# -------------------------------
st.header("User Engagement")
fig1, ax1 = plt.subplots()
df['Engagement_Score'].plot(kind='hist', bins=20, ax=ax1, color='skyblue')
ax1.set_title("Distribution of Engagement Scores")
ax1.set_xlabel("Engagement Score")
st.pyplot(fig1)

# -------------------------------
# Section 3: Experience Analysis
# -------------------------------
st.header("Experience Analysis")
fig2, ax2 = plt.subplots()
df['Experience_Score'].plot(kind='hist', bins=20, ax=ax2, color='orange')
ax2.set_title("Distribution of Experience Scores")
ax2.set_xlabel("Experience Score")
st.pyplot(fig2)

# -------------------------------
# Section 4: Satisfaction Analysis
# -------------------------------
st.header("Satisfaction Analysis")
fig3, ax3 = plt.subplots()
df['Satisfaction_Score'].plot(kind='hist', bins=20, ax=ax3, color='green')
ax3.set_title("Distribution of Satisfaction Scores")
ax3.set_xlabel("Satisfaction Score")
st.pyplot(fig3)

# -------------------------------
# Section 5: Cluster Overview
# -------------------------------
st.header("Cluster Overview")
st.write("Engagement Cluster counts:")
st.write(df['Engagement_Cluster'].value_counts())

st.write("Experience Cluster counts:")
st.write(df['Experience_Cluster'].value_counts())

st.write("Satisfaction Cluster counts:")
st.write(df['Satisfaction_Cluster'].value_counts())
