import os
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Admin Dashboard")

st.markdown(
    "Welcome to the CareerPulse AI Administration Panel."
)

# Load job data
file_path = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "jobs.csv"
)

try:
    jobs = pd.read_csv(file_path)

    st.success("Dashboard data loaded successfully!")

    # Dashboard statistics
    st.subheader("📊 Job Market Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Job Roles",
        len(jobs)
    )

    col2.metric(
        "Average Salary",
        f"₹{jobs['Salary'].mean():,.0f}"
    )

    col3.metric(
        "Average Experience",
        f"{jobs['Experience'].mean():.1f} Years"
    )

    st.divider()

    # Job records
    st.subheader("💼 Job Records")

    st.dataframe(
        jobs,
        use_container_width=True
    )

    # Salary chart
    st.subheader("📈 Salary Overview")

    st.bar_chart(
        jobs.set_index("Job_Role")["Salary"]
    )

    # Experience chart
    st.subheader("🎓 Experience Requirements")

    st.bar_chart(
        jobs.set_index("Job_Role")["Experience"]
    )

    st.info(
        "Admin Tip: Use this dashboard to monitor job roles, "
        "salary information, and experience requirements."
    )

except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")