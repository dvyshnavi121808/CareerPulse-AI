import os
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Job Market Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Job Market Analysis")

st.markdown(
    "Explore job opportunities, salary trends, and experience requirements."
)

# Load job data safely
file_path = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "jobs.csv"
)

try:
    jobs = pd.read_csv(file_path)

    st.success("Job market data loaded successfully!")

    # Salary statistics
    st.subheader("💰 Salary Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Highest Salary",
        f"₹{jobs['Salary'].max():,.0f}"
    )

    col2.metric(
        "Lowest Salary",
        f"₹{jobs['Salary'].min():,.0f}"
    )

    col3.metric(
        "Average Salary",
        f"₹{jobs['Salary'].mean():,.0f}"
    )

    # Available job roles
    st.subheader("💼 Available Job Roles")
    st.dataframe(jobs, use_container_width=True)

    # Salary comparison
    st.subheader("📈 Salary Comparison")

    st.bar_chart(
        jobs.set_index("Job_Role")["Salary"]
    )

    # Experience requirements
    st.subheader("🎓 Experience Requirements")

    st.bar_chart(
        jobs.set_index("Job_Role")["Experience"]
    )

    st.info(
        "💡 Tip: Compare salary and experience requirements "
        "to explore career opportunities that match your goals."
    )

except Exception as e:
    st.error(f"Unable to load job market data: {e}")