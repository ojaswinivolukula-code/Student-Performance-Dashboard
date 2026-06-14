import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.markdown("""
# 🎓 Student Performance Analytics Dashboard
### Interactive Data Analysis using Python, Pandas, Matplotlib & Streamlit
""")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("data/StudentsPerformance.csv")

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.title("📊 Dashboard Filters")
st.sidebar.markdown("---")

gender = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + list(df["gender"].unique())
)

education = st.sidebar.selectbox(
    "Parental Education",
    ["All"] + list(df["parental level of education"].unique())
)

lunch = st.sidebar.selectbox(
    "Lunch Type",
    ["All"] + list(df["lunch"].unique())
)

# -----------------------------
# Apply Filters
# -----------------------------
filtered_df = df.copy()

if gender != "All":
    filtered_df = filtered_df[
        filtered_df["gender"] == gender
    ]

if education != "All":
    filtered_df = filtered_df[
        filtered_df["parental level of education"] == education
    ]

if lunch != "All":
    filtered_df = filtered_df[
        filtered_df["lunch"] == lunch
    ]

# -----------------------------
# KPI Metrics
# -----------------------------
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Students",
    len(filtered_df)
)

col2.metric(
    "Avg Math Score",
    round(filtered_df["math score"].mean(), 2)
)

col3.metric(
    "Avg Reading Score",
    round(filtered_df["reading score"].mean(), 2)
)

col4.metric(
    "Avg Writing Score",
    round(filtered_df["writing score"].mean(), 2)
)

st.divider()

# -----------------------------
# Math Score Distribution
# -----------------------------
st.subheader("📈 Math Score Distribution")

fig1, ax1 = plt.subplots(figsize=(8, 4))

ax1.hist(
    filtered_df["math score"],
    bins=10
)

ax1.set_xlabel("Math Score")
ax1.set_ylabel("Number of Students")
ax1.set_title("Distribution of Math Scores")

st.pyplot(fig1)

# -----------------------------
# Average Scores by Gender
# -----------------------------
st.subheader("👨‍🎓 Average Scores by Gender")

avg_scores = filtered_df.groupby(
    "gender"
)[["math score", "reading score", "writing score"]].mean()

st.dataframe(avg_scores)

fig2, ax2 = plt.subplots(figsize=(8, 4))

avg_scores.plot(
    kind="bar",
    ax=ax2
)

ax2.set_ylabel("Average Score")
ax2.set_title("Average Scores by Gender")

st.pyplot(fig2)

# -----------------------------
# Subject-wise Average Scores
# -----------------------------
st.subheader("📚 Subject-wise Average Scores")

subject_avg = filtered_df[
    ["math score", "reading score", "writing score"]
].mean()

fig3, ax3 = plt.subplots(figsize=(6, 4))

subject_avg.plot(
    kind="bar",
    ax=ax3
)

ax3.set_ylabel("Average Score")
ax3.set_title("Average Score per Subject")

st.pyplot(fig3)

# -----------------------------
# Correlation Heatmap
# -----------------------------
st.subheader("🔥 Score Correlation Heatmap")

fig4, ax4 = plt.subplots(figsize=(6, 4))

sns.heatmap(
    filtered_df[
        ["math score", "reading score", "writing score"]
    ].corr(),
    annot=True,
    cmap="Blues",
    ax=ax4
)

st.pyplot(fig4)

# -----------------------------
# Top Students
# -----------------------------
st.subheader("🏆 Top 10 Students (Math Score)")

top_students = filtered_df.sort_values(
    by="math score",
    ascending=False
).head(10)

st.dataframe(top_students)

# -----------------------------
# Dataset Preview
# -----------------------------
st.subheader("📋 Dataset Preview")

st.dataframe(filtered_df.head(20))

# -----------------------------
# Download Filtered Data
# -----------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv,
    file_name="filtered_students.csv",
    mime="text/csv"
)