import streamlit as st
import sys
import os
import re

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database import add_student

# Page Heading
st.title("👨‍🎓 Student Profile")
st.subheader("Build Your Professional Identity")

st.markdown("""
Complete your profile to receive personalized career recommendations,
skill analysis, and learning opportunities.
""")

st.divider()

# Personal Information
st.header("👤 Personal Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name", placeholder="Enter your full name")

with col2:
    email = st.text_input("Email Address", placeholder="Enter your email")

# Education Information
st.header("🎓 Education Details")

col1, col2 = st.columns(2)

with col1:
    education = st.selectbox(
        "Education",
        ["Select", "B.Tech", "B.Sc", "BCA", "MCA",
         "M.Tech", "MBA", "Other"]
    )

with col2:
    college = st.text_input(
        "College Name",
        placeholder="Enter your college name"
    )

# Skills
st.header("💻 Technical Skills")

skills = st.multiselect(
    "Select Your Skills",
    [
        "Python", "Java", "SQL", "Machine Learning",
        "HTML", "CSS", "JavaScript", "React",
        "Power BI", "Excel"
    ],
    help="Select all the skills you currently have."
)

# Experience
st.header("💼 Experience")

experience = st.selectbox(
    "Select Your Experience",
    [
        "Fresher",
        "Less than 1 year",
        "1-2 years",
        "2-5 years",
        "Above 5 years"
    ]
)

st.divider()

# Save Profile
if st.button("💾 Save My Profile", use_container_width=True):

    if not name.strip() or not email.strip() or education == "Select":
        st.warning("Please fill in your name, email and education.")

    elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
        st.warning("Please enter a valid email address.")

    else:
        try:
            add_student(
                name.strip(),
                email.strip(),
                education,
                college.strip(),
                ", ".join(skills),
                experience
            )

            st.success("🎉 Your profile has been saved successfully!")

            st.balloons()

        except Exception as e:
            st.error(f"Unable to save your profile: {e}")

st.divider()

st.info("🌟 Your career journey starts with a complete student profile!")
