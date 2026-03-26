import streamlit as st
import os
from dotenv import load_dotenv

# LangChain (latest)
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load env
load_dotenv()

# Page config
st.set_page_config(
    page_title="🎯 AI Mock Interview Portal",
    page_icon="🎤",
    layout="wide"
)

# -------- PREMIUM UI --------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #141E30, #243B55);
}
.title {
    font-size: 42px;
    font-weight: 800;
    background: linear-gradient(90deg, #ff7e5f, #feb47b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.card {
    background: rgba(255,255,255,0.06);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(12px);
    box-shadow: 0px 8px 30px rgba(0,0,0,0.4);
}
.stButton>button {
    background: linear-gradient(90deg, #ff7e5f, #feb47b);
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-weight: bold;
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🎤 AI Mock Interview Practice</div>', unsafe_allow_html=True)

# Sidebar
st.sidebar.header("⚙️ Settings")
difficulty = st.sidebar.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
tone = st.sidebar.selectbox("Interview Style", ["Friendly", "Professional", "Strict"])

# Layout
col1, col2 = st.columns(2)

with col1:
    # st.markdown('<div class="card">', unsafe_allow_html=True)
    job_title = st.text_input("💼 Job Title")
    job_desc = st.text_area("📄 Job Description")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    # st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📋 Interview Q&A")
    output_placeholder = st.empty()
    st.markdown('</div>', unsafe_allow_html=True)

# API Key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("❌ Please set OPENAI_API_KEY in .env file")
    st.stop()

# LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are an expert interviewer and career coach."),
    
    ("human",
     """Generate 5 mock interview questions and high-quality answers.

Job Title: {job_title}
Job Description: {job_desc}

Difficulty: {difficulty}
Interview Style: {tone}

Output format:
1. Question
Answer

2. Question
Answer

...

Make answers strong, structured, and practical.""")
])

# Parser
parser = StrOutputParser()

# Chain
chain = prompt | llm | parser

# Generate
if st.button("🚀 Generate Interview Q&A"):
    if job_title and job_desc:
        with st.spinner("Preparing your mock interview..."):
            try:
                response = chain.invoke({
                    "job_title": job_title,
                    "job_desc": job_desc,
                    "difficulty": difficulty,
                    "tone": tone
                })
                output_placeholder.success(response)
            except Exception as e:
                st.error(f"Error: {str(e)}")
    else:
        st.warning("⚠️ Please fill all fields")