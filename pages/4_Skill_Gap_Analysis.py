import streamlit as st
import pandas as pd
import os

st.title("🧠 AI Skill Gap Analysis")

st.subheader("Understand Your Skills. Improve Your Future.")

st.write("""
Compare your current skills with industry requirements
and discover what you need to learn for your dream career.
""")

st.divider()

# Load Job Dataset
file_path = os.path.join(
    os.path.dirname(__file__), "..", "data", "jobs.csv"
)

try:
    jobs = pd.read_csv(file_path)

    # Career Selection
    st.header("🎯 Select Your Dream Career")

    job_role = st.selectbox(
        "Choose your target job role:",
        jobs["Job_Role"].dropna().unique().tolist()
    )

    # Student Skills
    st.header("💻 Your Current Skills")

    available_skills = [
        "Python", "SQL", "Machine Learning",
        "Deep Learning", "Java", "HTML",
        "CSS", "JavaScript", "React",
        "Power BI", "Excel", "Django", "Spring Boot"
    ]

    student_skills = st.multiselect(
        "Select the skills you already have:",
        available_skills
    )

    st.divider()

    # Analyze Skills
    if st.button("🔍 Analyze My Skills", use_container_width=True):

        selected_job = jobs[jobs["Job_Role"] == job_role].iloc[0]

        required_skills = [
            skill.strip()
            for skill in selected_job["Required_Skills"].split(",")
        ]

        matched = [
            skill for skill in required_skills
            if skill in student_skills
        ]

        missing = [
            skill for skill in required_skills
            if skill not in student_skills
        ]

        if required_skills:

            score = len(matched) / len(required_skills) * 100

            st.balloons()

            st.header("📊 Your Skill Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Skill Match", f"{score:.1f}%")

            with col2:
                st.metric("Missing Skills", len(missing))

            st.progress(int(score))

            st.divider()

            st.subheader("✅ Skills You Already Have")

            if matched:
                st.success(", ".join(matched))
            else:
                st.info("No matching skills yet. Start learning!")

            st.subheader("📚 Skills You Need to Learn")

            if missing:
                st.warning(", ".join(missing))
            else:
                st.success("Congratulations! You have all the required skills!")

            st.divider()

            st.subheader("🌟 Improvement Plan")

            if score >= 80:
                st.success("Excellent! You are very close to your career goal.")
            elif score >= 50:
                st.info("Good progress! Focus on learning your missing skills.")
            else:
                st.warning("Keep learning! Start with the missing skills one by one.")

            st.write(
                f"You have matched {len(matched)} out of "
                f"{len(required_skills)} required skills for {job_role}."
            )

        else:
            st.warning("No required skills are listed for this job role.")

    st.divider()

    st.info("💡 Tip: Practice your missing skills through projects and real-world experience.")

except FileNotFoundError:
    st.error("jobs.csv not found. Please check your project data folder.")

except Exception as e:
    st.error(f"Something went wrong: {e}")