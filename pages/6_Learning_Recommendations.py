import streamlit as st

st.set_page_config(
    page_title="Learning Recommendations",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Learning Recommendations")

st.markdown(
    "Discover useful learning resources and develop skills "
    "to improve your career opportunities."
)

# Learning resources
learning_resources = {
    "Python": "https://www.w3schools.com/python/",
    "SQL": "https://www.w3schools.com/sql/",
    "Machine Learning": "https://www.coursera.org/",
    "Java": "https://www.w3schools.com/java/",
    "HTML": "https://www.w3schools.com/html/",
    "CSS": "https://www.w3schools.com/css/",
    "JavaScript": "https://www.w3schools.com/js/",
    "React": "https://react.dev/learn",
    "Power BI": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/",
    "Excel": "https://support.microsoft.com/excel",
    "Django": "https://docs.djangoproject.com/",
    "Deep Learning": "https://www.deeplearning.ai/",
    "Spring Boot": "https://spring.io/guides"
}

st.subheader("🎯 Choose Your Learning Goals")

st.write(
    "Select the skills you want to develop. "
    "We will recommend learning resources for each skill."
)

selected_skills = st.multiselect(
    "Choose skills you want to learn",
    list(learning_resources.keys())
)

if selected_skills:
    st.info(f"You selected {len(selected_skills)} skill(s).")

if st.button("📚 Show Learning Resources"):

    if selected_skills:

        st.success("Your learning resources are ready!")

        st.subheader("🚀 Recommended Learning Resources")

        for skill in selected_skills:

            with st.container(border=True):

                st.markdown(f"### 📖 {skill}")

                st.markdown(
                    f"[Start Learning {skill}]({learning_resources[skill]})"
                )

    else:
        st.warning("Please select at least one skill.")

st.divider()

st.markdown(
    "💡 **Career Tip:** Learning consistently and practising "
    "your skills through projects can help you become job-ready."
)