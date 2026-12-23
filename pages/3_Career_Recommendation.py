import streamlit as st
import pickle
import os

# Page Title
st.title("🎯 AI Career Recommendation")

st.subheader("Discover Your Future Career")

st.write("""
Our Machine Learning model analyzes your technical skills
and predicts a suitable career path for you.
""")

st.divider()

# Load trained model
model_path = os.path.join(os.path.dirname(__file__), "..", "career_model.pkl")
vectorizer_path = os.path.join(os.path.dirname(__file__), "..", "vectorizer.pkl")

try:
    with open(model_path, "rb") as file:
        model = pickle.load(file)

    with open(vectorizer_path, "rb") as file:
        vectorizer = pickle.load(file)

    st.success("🤖 AI Career Prediction Model Loaded Successfully!")

    # Available Skills
    st.header("💻 Select Your Technical Skills")

    skills = [
        "Python", "SQL", "Machine Learning", "Deep Learning",
        "Java", "HTML", "CSS", "JavaScript", "React",
        "Power BI", "Excel", "Django", "Spring Boot"
    ]

    student_skills = st.multiselect(
        "Choose the skills you currently know:",
        skills,
        help="Select multiple skills for your career prediction."
    )

    # Display selected skills
    if student_skills:
        st.write("### Your Selected Skills")
        st.write(" | ".join(student_skills))

    st.divider()

    # Prediction
    if st.button("🚀 Predict My Career", use_container_width=True):

        if student_skills:

            input_text = " ".join(student_skills)

            input_vector = vectorizer.transform([input_text])

            prediction = model.predict(input_vector)

            st.balloons()

            st.success("🎉 Career Prediction Completed!")

            st.markdown("## 🌟 Your Recommended Career")

            st.info(f"### {prediction[0]}")

            st.write(
                "This career is predicted by your trained "
                "Machine Learning model based on your selected skills."
            )

        else:
            st.warning("⚠️ Please select at least one skill.")

    st.divider()

    st.info(
        "💡 Tip: Keep learning new technical skills to improve "
        "your career opportunities."
    )

except FileNotFoundError:
    st.error(
        "Model files not found. Please check whether "
        "career_model.pkl and vectorizer.pkl are in your project folder."
    )

except Exception as e:
    st.error(f"Something went wrong: {e}")