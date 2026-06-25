
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# ---------------------------------
# Semester Files
# ---------------------------------

files = {
    "R23S11": r"C:\Users\Lenovo\Desktop\data_analysis\r23s11.xlsx",
    "R23S12": r"C:\Users\Lenovo\Desktop\data_analysis\r23s12.xlsx",
    "R23S21": r"C:\Users\Lenovo\Desktop\data_analysis\r23s21.xlsx",
    "R23S22": r"C:\Users\Lenovo\Desktop\data_analysis\r23s22.xlsx",
    "R23S31": r"C:\Users\Lenovo\Desktop\data_analysis\r23s31.xlsx",
}

# ---------------------------------
# Sidebar
# ---------------------------------

st.sidebar.header("Filters")

semester = st.sidebar.selectbox(
    "Select Semester",
    list(files.keys())
)

# ---------------------------------
# Load Selected File
# ---------------------------------

df = pd.read_excel(files[semester])

df.columns = df.columns.str.strip()

df["sgpa"] = pd.to_numeric(
    df["sgpa"],
    errors="coerce"
)

# ---------------------------------
# Semester Average SGPA
# ---------------------------------

avg_sgpas = {}

for sem, file in files.items():

    temp_df = pd.read_excel(file)

    temp_df.columns = temp_df.columns.str.strip()

    temp_df["sgpa"] = pd.to_numeric(
        temp_df["sgpa"],
        errors="coerce"
    )

    avg_sgpas[sem] = round(
        temp_df["sgpa"].mean(),
        2
    )

# ---------------------------------
# SGPA Filter
# ---------------------------------

min_sgpa = st.sidebar.slider(
    "Minimum SGPA",
    0.0,
    10.0,
    0.0,
    0.1
)

filtered_df = df[df["sgpa"] >= min_sgpa]

# ---------------------------------
# Statistics
# ---------------------------------

total_students = len(filtered_df)
avg_sgpa = filtered_df["sgpa"].mean()
highest_sgpa = filtered_df["sgpa"].max()
lowest_sgpa = filtered_df["sgpa"].min()

# ---------------------------------
# Dashboard Title
# ---------------------------------

st.header(f"📚 Result Analysis - {semester}")

# ---------------------------------
# KPI Cards
# ---------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric("Students", total_students)
col2.metric("Average SGPA", round(avg_sgpa, 2))
col3.metric("Highest SGPA", highest_sgpa)
col4.metric("Lowest SGPA", lowest_sgpa)

# ---------------------------------
# Tabs
# ---------------------------------

tab1, tab2, tab3, tab4 = st.tabs(
    ["📊 Analysis", "🏆 Toppers", "🔍 Search", "📋 Dataset"]
)

# ---------------------------------
# ANALYSIS TAB
# ---------------------------------

with tab1:

    st.subheader("SGPA Category Distribution")

    categories = {
        "Outstanding": len(filtered_df[filtered_df["sgpa"] >= 9]),
        "Excellent": len(filtered_df[(filtered_df["sgpa"] >= 8) & (filtered_df["sgpa"] < 9)]),
        "Very Good": len(filtered_df[(filtered_df["sgpa"] >= 7) & (filtered_df["sgpa"] < 8)]),
        "Good": len(filtered_df[(filtered_df["sgpa"] >= 6) & (filtered_df["sgpa"] < 7)]),
        "Average": len(filtered_df[filtered_df["sgpa"] < 6])
    }

    c1, c2 = st.columns(2)

    with c1:
        fig, ax = plt.subplots()
        ax.pie(
            categories.values(),
            labels=categories.keys(),
            autopct="%1.1f%%"
        )
        st.pyplot(fig)

    with c2:
        fig, ax = plt.subplots()
        ax.bar(
            categories.keys(),
            categories.values()
        )
        plt.xticks(rotation=20)
        st.pyplot(fig)

    # Histogram

    st.subheader("SGPA Histogram")

    fig, ax = plt.subplots()

    ax.hist(
        filtered_df["sgpa"],
        bins=10
    )

    ax.set_xlabel("SGPA")
    ax.set_ylabel("Students")

    st.pyplot(fig)

    # Subject GP Analysis

    gp_cols = [
        col for col in filtered_df.columns
        if col.startswith("gp")
    ]

    if gp_cols:

        st.subheader(
            "Subject-wise Average Grade Point"
        )

        avg_gp = filtered_df[gp_cols].mean()

        fig, ax = plt.subplots(
            figsize=(8, 4)
        )

        avg_gp.plot(
            kind="bar",
            ax=ax
        )

        st.pyplot(fig)

    # Pass Fail Pie

    st.subheader("Pass vs Fail")

    pass_count = len(
        filtered_df[
            filtered_df["sgpa"] >= 5
        ]
    )

    fail_count = len(
        filtered_df[
            filtered_df["sgpa"] < 5
        ]
    )

    fig, ax = plt.subplots()

    ax.pie(
        [pass_count, fail_count],
        labels=["Pass", "Fail"],
        autopct="%1.1f%%"
    )

    st.pyplot(fig)
    # Semester Trend

    st.subheader(
        "Semester Performance Trend"
    )

    comparison_df = pd.DataFrame({
        "Semester": list(avg_sgpas.keys()),
        "Average SGPA": list(avg_sgpas.values())
    })

    st.line_chart(
        comparison_df.set_index(
            "Semester"
        )
    )
    import seaborn as sns

    st.subheader("Subject Grade Distribution")

    fig, ax = plt.subplots(figsize=(8,4))

    sns.violinplot(
        data=df[gp_cols],
        ax=ax
    )

    st.pyplot(fig)
    st.subheader("Subject Outlier Analysis")

    fig, ax = plt.subplots(figsize=(8,4))

    df[gp_cols].boxplot(ax=ax)

    st.pyplot(fig)
    st.subheader("Subject Correlation Heatmap")

    fig, ax = plt.subplots(figsize=(8,6))

    sns.heatmap(
        df[gp_cols].corr(),
        annot=True,
        cmap='coolwarm'
    )

    st.pyplot(fig)
    import numpy as np
    st.subheader("Overall Subject Performance")

    avg_gp = df[gp_cols].mean()

    labels = avg_gp.index.tolist()
    values = avg_gp.values.tolist()

    values += values[:1]

    angles = np.linspace(
        0,
        2*np.pi,
        len(labels),
        endpoint=False
    ).tolist()

    angles += angles[:1]

    fig = plt.figure(figsize=(6,6))

    ax = plt.subplot(111, polar=True)

    ax.plot(angles, values)
    ax.fill(angles, values, alpha=0.3)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)

    st.pyplot(fig)
    st.subheader("Student Performance Distribution")

    fig, ax = plt.subplots()

    ax.scatter(
        range(len(df)),
        df['sgpa']
    )

    ax.set_xlabel("Student Index")
    ax.set_ylabel("SGPA")

    st.pyplot(fig)
    top10 = df.nlargest(10, 'sgpa')

    st.subheader("Top 10 Students")

    fig, ax = plt.subplots(figsize=(8,5))

    ax.barh(
        top10['name'],
        top10['sgpa']
    )

    ax.set_xlabel("SGPA")

    st.pyplot(fig)
    st.subheader("📊 SGPA Range Analysis")

    # Create SGPA Range column
    df['SGPA Range'] = pd.cut(
        df['sgpa'],
        bins=[0, 5, 6, 7, 8, 9, 10],
        labels=['0-5', '5-6', '6-7', '7-8', '8-9', '9-10'],
        include_lowest=True
    )

    # Count students in each range
    range_counts = df['SGPA Range'].value_counts().sort_index()

    # Plot
    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(
        range_counts.index.astype(str),
        range_counts.values
    )

    ax.set_title("Students Distribution by SGPA Range")
    ax.set_xlabel("SGPA Range")
    ax.set_ylabel("Number of Students")

    # Display values on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width()/2,
            height,
            str(int(height)),
            ha='center',
            va='bottom'
        )

    st.pyplot(fig)
    gp_cols = [col for col in df.columns if col.startswith("gp")]

    selected_subject = st.selectbox(
        "Select Subject",
        gp_cols
    )

    ranges = {
        "Excellent (9-10)": len(df[df[selected_subject] >= 9]),
        "Very Good (8-8.99)": len(df[(df[selected_subject] >= 8) & (df[selected_subject] < 9)]),
        "Good (7-7.99)": len(df[(df[selected_subject] >= 7) & (df[selected_subject] < 8)]),
        "Average (6-6.99)": len(df[(df[selected_subject] >= 6) & (df[selected_subject] < 7)]),
        "Below Average (<6)": len(df[df[selected_subject] < 6])
    }

    fig, ax = plt.subplots(figsize=(7,7))

    ax.pie(
        ranges.values(),
        labels=ranges.keys(),
        autopct='%1.1f%%',
        wedgeprops=dict(width=0.4)
    )

    ax.set_title(f"{selected_subject.upper()} Range Analysis")

    st.pyplot(fig)
# TOPPERS TAB
# ---------------------------------

with tab2:

    if "name" in filtered_df.columns:

        top10 = filtered_df.nlargest(
            10,
            "sgpa"
        )

        st.subheader(
            "Top 10 Students"
        )

        st.dataframe(top10)

# ---------------------------------
# SEARCH TAB
# ---------------------------------

with tab3:

    if "name" in filtered_df.columns:

        student = st.text_input(
            "Enter Student Name"
        )

        if student:

            result = filtered_df[
                filtered_df["name"].str.contains(
                    student,
                    case=False,
                    na=False
                )
            ]

            st.dataframe(result)

# ---------------------------------
# DATASET TAB
# ---------------------------------

with tab4:

    st.dataframe(filtered_df)

