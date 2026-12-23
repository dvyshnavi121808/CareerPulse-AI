import streamlit as st

st.set_page_config(
    page_title="CareerPulse AI",
    page_icon="🚀",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

.hero {
    padding: 45px 30px;
    border-radius: 18px;
    background: linear-gradient(120deg, #14213d, #2563eb);
    color: white;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 42px;
}

.hero p {
    color: #e0e7ff;
    font-size: 18px;
}

.feature-card {
    background: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #e2e8f0;
    min-height: 180px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

# Welcome Banner
st.markdown("""
<div class="hero">
    <h1>🚀 Welcome to CareerPulse AI</h1>
    <p>Your Smart Career Guidance Platform</p>
    <p>Discover your potential. Build your skills. Shape your future.</p>
</div>
""", unsafe_allow_html=True)

st.header("✨ Explore Your Career Opportunities")

st.write("""
CareerPulse AI helps students discover suitable career paths,
understand industry demands, analyze skills, and prepare for the future.
""")

# Feature Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h2>🎯</h2>
        <h3>Career Guidance</h3>
        <p>Discover careers that match your interests and skills.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h2>📊</h2>
        <h3>Job Market</h3>
        <p>Explore salary trends and employment opportunities.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h2>🧠</h2>
        <h3>Skill Analysis</h3>
        <p>Identify skill gaps and discover ways to improve.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.success("🌟 Your future starts here. Explore the navigation menu to begin!")