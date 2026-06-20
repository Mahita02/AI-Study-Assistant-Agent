from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import os
from groq import Groq

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="StudyAI — Learn Faster",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;500&display=swap');

* { box-sizing: border-box; }

.stApp {
    background: #080c14;
    color: #e2e8f0;
    font-family: 'Inter', sans-serif;
}

/* ---- SIDEBAR ---- */
[data-testid="stSidebar"] {
    background: #0d1117;
    border-right: 1px solid rgba(99,179,237,0.12);
}

[data-testid="stSidebar"] .block-container {
    padding: 2rem 1.2rem;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 2rem;
}

.sidebar-brand-icon {
    width: 40px;
    height: 40px;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
}

.sidebar-brand-text {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #f8fafc;
}

.sidebar-section-label {
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #475569;
    margin: 1.5rem 0 0.6rem 0;
}

.sidebar-feature {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 12px;
    border-radius: 8px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    margin-bottom: 8px;
    font-size: 0.85rem;
    color: #94a3b8;
}

.sidebar-feature .icon {
    font-size: 1rem;
    width: 22px;
    text-align: center;
}

.sidebar-badge {
    margin-top: 2rem;
    padding: 12px 14px;
    background: linear-gradient(135deg, rgba(59,130,246,0.12), rgba(139,92,246,0.12));
    border: 1px solid rgba(99,102,241,0.25);
    border-radius: 10px;
    font-size: 0.78rem;
    color: #93c5fd;
    text-align: center;
}

/* ---- HERO ---- */
.hero-wrap {
    padding: 3.5rem 0 2rem 0;
    text-align: center;
}

.hero-eyebrow {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #3b82f6;
    background: rgba(59,130,246,0.1);
    border: 1px solid rgba(59,130,246,0.25);
    padding: 5px 14px;
    border-radius: 20px;
    margin-bottom: 1.2rem;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.6rem);
    font-weight: 700;
    line-height: 1.12;
    color: #f1f5f9;
    margin: 0 0 1rem 0;
}

.hero-title span {
    background: linear-gradient(90deg, #3b82f6, #a78bfa, #ec4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-sub {
    font-size: 1.05rem;
    color: #64748b;
    max-width: 480px;
    margin: 0 auto;
    line-height: 1.6;
}

/* ---- DIVIDER ---- */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(99,179,237,0.15), transparent);
    margin: 2rem 0;
}

/* ---- TOPIC CARDS ---- */
.topic-grid-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: #475569;
    margin-bottom: 1rem;
    text-align: center;
}

.topic-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 18px 14px;
    text-align: center;
    transition: all 0.2s ease;
    cursor: default;
}

.topic-card:hover {
    background: rgba(59,130,246,0.08);
    border-color: rgba(59,130,246,0.3);
    transform: translateY(-2px);
}

.topic-card .tc-icon {
    font-size: 1.8rem;
    margin-bottom: 8px;
}

.topic-card .tc-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.9rem;
    font-weight: 600;
    color: #cbd5e1;
}

.topic-card .tc-sub {
    font-size: 0.72rem;
    color: #475569;
    margin-top: 3px;
}

/* ---- FORM CARD ---- */
.form-card {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 2.2rem 2rem;
    max-width: 760px;
    margin: 0 auto;
}

.form-card-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.15rem;
    font-weight: 600;
    color: #e2e8f0;
    margin-bottom: 0.3rem;
}

.form-card-sub {
    font-size: 0.82rem;
    color: #475569;
    margin-bottom: 1.6rem;
}

/* ---- INPUT OVERRIDES ---- */
.stTextInput > label,
.stSelectbox > label {
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    color: #64748b !important;
    margin-bottom: 6px !important;
}

.stTextInput input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    font-size: 0.95rem !important;
    padding: 12px 16px !important;
}

.stTextInput input:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.15) !important;
}

.stSelectbox > div > div {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
}

/* ---- BUTTON ---- */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6) !important;
    color: white !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 24px !important;
    margin-top: 1rem !important;
    cursor: pointer !important;
    letter-spacing: 0.02em !important;
    transition: opacity 0.2s !important;
}

.stButton > button:hover {
    opacity: 0.88 !important;
}

/* ---- RESULTS ---- */
.result-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #f1f5f9;
    margin: 2rem 0 1rem 0;
    display: flex;
    align-items: center;
    gap: 10px;
}

.result-wrap {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    line-height: 1.75;
    font-size: 0.95rem;
    color: #cbd5e1;
}

.result-wrap h1, .result-wrap h2, .result-wrap h3 {
    font-family: 'Space Grotesk', sans-serif;
    color: #e2e8f0;
}

/* ---- DOWNLOAD BUTTON ---- */
.stDownloadButton > button {
    background: rgba(59,130,246,0.12) !important;
    color: #60a5fa !important;
    border: 1px solid rgba(59,130,246,0.3) !important;
    border-radius: 10px !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    padding: 10px 20px !important;
    width: auto !important;
}

/* ---- ALERTS ---- */
.stSuccess {
    background: rgba(16,185,129,0.1) !important;
    border: 1px solid rgba(16,185,129,0.25) !important;
    border-radius: 10px !important;
}

.stWarning {
    background: rgba(245,158,11,0.1) !important;
    border: 1px solid rgba(245,158,11,0.25) !important;
    border-radius: 10px !important;
}

.stError {
    background: rgba(239,68,68,0.1) !important;
    border: 1px solid rgba(239,68,68,0.25) !important;
    border-radius: 10px !important;
}

/* ---- FOOTER ---- */
.footer {
    text-align: center;
    padding: 2.5rem 0 1rem 0;
    color: #334155;
    font-size: 0.78rem;
}

.footer span {
    color: #475569;
}

/* ---- SPINNER ---- */
.stSpinner > div {
    border-top-color: #3b82f6 !important;
}

/* Hide streamlit default elements */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ---------------- GROQ CLIENT ----------------
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-icon">🎓</div>
        <div class="sidebar-brand-text">StudyAI</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section-label">What it generates</div>', unsafe_allow_html=True)

    for icon, label in [
        ("📄", "Concise topic notes"),
        ("🎯", "Key points to remember"),
        ("❓", "5 quiz questions & answers"),
        ("⚡", "Quick revision summary"),
    ]:
        st.markdown(f"""
        <div class="sidebar-feature">
            <span class="icon">{icon}</span>
            <span>{label}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-badge">
        ⚡ Powered by Groq + Llama 3.3 70B<br>
        <span style="color:#64748b;font-size:0.72rem;">Ultra-fast AI inference</span>
    </div>
    """, unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown("""
<div class="hero-wrap">
    <div class="hero-eyebrow">AI-Powered Study Tool</div>
    <h1 class="hero-title">Learn anything.<br><span>Understand everything.</span></h1>
    <p class="hero-sub">Enter any topic and get structured notes, key points, quizzes, and a revision summary — in seconds.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- TOPIC CARDS ----------------
st.markdown('<div class="topic-grid-title">Popular Topics</div>', unsafe_allow_html=True)

topics = [
    ("💾", "DBMS", "Databases & SQL"),
    ("⚙️", "OS", "Operating Systems"),
    ("🌐", "Networks", "Computer Networks"),
    ("☕", "Java", "OOP & Core Java"),
    ("🐍", "Python", "Scripting & ML"),
    ("🔐", "Security", "Cybersecurity"),
]

cols = st.columns(6)
for i, (icon, name, sub) in enumerate(topics):
    with cols[i]:
        st.markdown(f"""
        <div class="topic-card">
            <div class="tc-icon">{icon}</div>
            <div class="tc-name">{name}</div>
            <div class="tc-sub">{sub}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ---------------- FORM ----------------
st.markdown("""
<div class="form-card">
    <div class="form-card-title">Generate Study Material</div>
    <div class="form-card-sub">Type a topic below and pick your level — the rest is handled.</div>
</div>
""", unsafe_allow_html=True)

# Use columns to center the form
_, center, _ = st.columns([1, 2, 1])

with center:
    topic = st.text_input(
        "Topic",
        placeholder="e.g. DBMS, Operating Systems, Java, Python..."
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    generate = st.button("Generate Study Material →")

# ---------------- GENERATE ----------------
if generate:
    if topic.strip() == "":
        st.warning("Enter a topic to get started.")
    else:
        with st.spinner("Generating your study material..."):
            prompt = f"""
You are an expert educator. Explain "{topic}" at a {difficulty} level for a student.

Structure your response clearly with these four sections:

## 📄 Short Notes
Concise explanation covering the core concepts.

## 🎯 Important Points
A focused list of the most essential things to remember.

## ❓ Quiz Questions
5 questions with clearly marked answers to test understanding.

## ⚡ Quick Revision Summary
A brief 3–5 sentence recap of everything above.

Keep the tone clear and educational. Avoid unnecessary filler.
"""
            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}]
                )
                result = response.choices[0].message.content

                st.success("Study material ready.")

                st.markdown('<div class="result-header">📚 Your Study Material</div>', unsafe_allow_html=True)

                with st.container():
                    st.markdown(f'<div class="result-wrap">', unsafe_allow_html=True)
                    st.markdown(result)
                    st.markdown('</div>', unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

                st.download_button(
                    label="📥 Download as .txt",
                    data=result,
                    file_name=f"{topic.replace(' ', '_')}_notes.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Something went wrong. Please try again. ({e})")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    Built by <span>Rachumallu Mahita</span> · StudyAI
</div>
""", unsafe_allow_html=True)