
import streamlit as st

st.set_page_config(
    page_title="CareerPulse AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: #f5f5f5;
    color: #000000;
}

.main-title {
    font-size: 55px;
    font-weight: bold;
    text-align: center;
    color: #000000;
}

.subtitle {
    font-size: 22px;
    text-align: center;
    color: #444444;
}

.hero {
    background: #000000;
    padding: 45px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-top: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: white;
    font-size: 18px;
}

.card {
    background: #ffffff;
    color: #111111;
    padding: 30px 20px;
    border: 1px solid #dddddd;
    border-radius: 18px;
    text-align: center;
    min-height: 220px;
    width: 100%;
    box-sizing: border-box;
    box-shadow: 0 5px 20px rgba(0,0,0,0.12);
    margin-bottom: 20px;
}

.card h2 {
    font-size: 35px;
    color: #000000;
}

.card h3 {
    color: #111111;
    font-size: 21px;
}

.card p {
    color: #555555;
    font-size: 16px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #000000;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] button {
    background-color: #222222;
    border-radius: 8px;
}

[data-testid="stSidebar"] button:hover {
    background-color: #444444;
}

h1, h2, h3 {
    color: #000000;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🚀 CareerPulse AI")
st.sidebar.success("Select a page from the navigation menu above.")
st.sidebar.write("Your Future. Your Skills. Your Career.")


# Website Heading
st.markdown(
    '<div class="main-title">🚀 CareerPulse AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Future. Your Skills. Your Career.</div>',
    unsafe_allow_html=True
)


# Hero Section
st.markdown("""
<div class="hero">
    <h1>Discover Your Dream Career</h1>
    <p>
        Explore career opportunities, analyze your skills
        and discover your professional potential.
    </p>
</div>
""", unsafe_allow_html=True)


st.write("")


# Feature Cards
st.header("✨ Explore CareerPulse AI")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h2>🎯</h2>
        <h3>Career Guidance</h3>
        <p>Discover careers that match your skills.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h2>📊</h2>
        <h3>Job Market</h3>
        <p>Explore salary trends and job opportunities.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h2>🧠</h2>
        <h3>Skill Analysis</h3>
        <p>Identify missing skills and improve yourself.</p>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()

st.subheader("🌟 Start Your Career Journey")

st.write(
    "Use the navigation menu on the left to explore "
    "the different features of CareerPulse AI."
)

st.caption("© 2026 CareerPulse AI | Intelligent Career Guidance Platform")
