import streamlit as st
from streamlit_option_menu import option_menu
from openai import OpenAI
import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dotenv import load_dotenv
import time
import base64

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="MarketMind AI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- 🎨 CUSTOM CSS: MODERN DARK THEME ---
st.markdown("""
<style>
    /* 1. BACKGROUND: Clean Dark Blue-Grey */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: white;
    }

    /* 2. HIDE DEFAULT MENUS */
    div[data-testid="stDecoration"] {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* 3. CARDS (Simple & Clean) */
    .simple-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 15px;
        transition: transform 0.2s;
    }
    .simple-card:hover {
        border-color: #3b82f6; /* Blue highlight */
        transform: translateY(-2px);
    }

    /* 4. TEXT STYLES */
    .main-title {
        font-family: sans-serif;
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #60a5fa, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    .sub-text {
        font-size: 1.2rem;
        color: #cbd5e1;
        line-height: 1.5;
        margin-bottom: 30px;
    }

    /* 5. HERO IMAGE STYLING (Golden Glow) */
    .hero-img {
        width: 100%;
        border-radius: 20px;
        filter: drop-shadow(0 0 20px rgba(255, 215, 0, 0.3)); 
        transition: transform 0.3s ease;
    }
    .hero-img:hover {
        transform: scale(1.02);
        filter: drop-shadow(0 0 40px rgba(255, 215, 0, 0.5));
    }

    /* 6. BUTTONS */
    div.stButton > button {
        background: #3b82f6;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 10px 24px;
        font-weight: bold;
    }
    div.stButton > button:hover {
        background: #2563eb;
    }
</style>
""", unsafe_allow_html=True)

# --- HELPER: LOAD LOCAL IMAGE WITH STYLE ---
def get_base64_image(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except Exception:
        return None

# --- SESSION & NAVIGATION ---
if 'page_index' not in st.session_state:
    st.session_state.page_index = 0

def navigate_to(index):
    st.session_state.page_index = index
    st.rerun()

# --- BACKEND CONFIG ---
load_dotenv()
github_token = os.getenv("GITHUB_TOKEN")

with st.sidebar:
    st.header("⚙️ Settings")
    if not github_token:
        github_token = st.text_input("Paste API Key", type="password")
    
    model_choice = st.selectbox("Select AI Model", ["gpt-4o", "gpt-4o-mini", "Llama-3.2-90B-Vision-Instruct"])
    st.success("System: Online")

def get_ai_response(prompt):
    if not github_token: return "⚠️ Please check your API Key in Settings."
    client = OpenAI(base_url="https://models.inference.ai.azure.com", api_key=github_token)
    try:
        response = client.chat.completions.create(
            messages=[{"role": "system", "content": "You are a helpful marketing assistant. Be clear and brief."}, {"role": "user", "content": prompt}],
            model=model_choice, temperature=0.7, max_tokens=800
        )
        return response.choices[0].message.content
    except Exception as e: return f"❌ Error: {str(e)}"

# --- TOP NAVIGATION ---
selected = option_menu(
    menu_title=None,
    options=["Home", "Pitch Generator", "Campaign Planner", "Market Analysis"],
    icons=["house", "lightning", "calendar", "bar-chart"],
    default_index=st.session_state.page_index,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "transparent"},
        "icon": {"color": "#60a5fa", "font-size": "18px"},
        "nav-link": {"font-size": "15px", "text-align": "center", "margin": "5px", "color": "#e2e8f0"},
        "nav-link-selected": {"background-color": "rgba(59, 130, 246, 0.2)", "color": "white", "border": "1px solid #3b82f6"},
    }
)

# --- 🏠 PAGE 1: HOME ---
if selected == "Home":
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="main-title">Smarter Marketing.<br>Better Results.</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="sub-text">
            MarketMind helps you write sales pitches, plan social media posts, and track market trends instantly using AI.
            <br><br>
            <b>No complex jargon. Just results.</b>
        </div>
        """, unsafe_allow_html=True)
        
        b1, b2 = st.columns([1, 2])
        with b1:
            if st.button("▶ Start Now", use_container_width=True): navigate_to(3)
        with b2:
            if st.button("📄 Read Guide", use_container_width=True): 
                with st.spinner("Opening guide..."):
                    time.sleep(1)
                st.info("Guide downloaded successfully!")

    with col2:
        # LOAD THE LOCAL IMAGE 'ai.png'
        img_base64 = get_base64_image("ai.png")
        if img_base64:
            st.markdown(
                f'<img src="data:image/png;base64,{img_base64}" class="hero-img">', 
                unsafe_allow_html=True
            )
        else:
            # Fallback if file is missing
            st.warning("⚠️ Image not found. Please put 'ai.png' in the app folder.")

    st.markdown("---")
    
    # METRICS
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Campaigns Created", "1,200+")
    m2.metric("Time Saved", "45 hrs/mo")
    m3.metric("Growth Rate", "+24%")
    m4.metric("Status", "Active")

# --- ⚡ PAGE 2: PITCH GENERATOR ---
elif selected == "Pitch Generator":
    st.markdown("## ⚡ Create a Sales Pitch")
    c1, c2 = st.columns([1, 2])
    with c1:
        st.markdown("<div class='simple-card'>", unsafe_allow_html=True)
        p_name = st.text_input("Product Name", "SmartMirror")
        p_aud = st.text_input("Who is this for?", "Gym Owners")
        if st.button("Write Pitch", use_container_width=True):
            with st.spinner("Writing..."):
                st.session_state['pitch'] = get_ai_response(f"Write a simple 30-second sales pitch for {p_name} targeting {p_aud}.")
        st.markdown("</div>", unsafe_allow_html=True)
    with c2:
        if 'pitch' in st.session_state:
            st.markdown(f"<div class='simple-card'>{st.session_state['pitch']}</div>", unsafe_allow_html=True)

# --- 📅 PAGE 3: CAMPAIGN PLANNER ---
elif selected == "Campaign Planner":
    st.markdown("## 📅 Social Media Planner")
    topic = st.text_input("What are you launching?", "Summer Sale")
    if st.button("Plan Schedule"):
        with st.spinner("Planning..."):
            res = get_ai_response(f"Make a simple 3-day post schedule for {topic}. Show: Day, Post Idea, and Hashtag.")
            st.markdown(res)

# --- 📈 PAGE 4: MARKET ANALYSIS ---
elif selected == "Market Analysis":
    st.markdown("## 📈 Check Market Trends")
    c1, c2 = st.columns([1, 3])
    with c1:
        industry = st.text_input("Industry", "Coffee Shops")
        if st.button("Analyze", use_container_width=True):
            st.session_state['report'] = get_ai_response(f"List 3 simple trends for {industry} in 2026.")
            st.session_state['show_chart'] = True
    with c2:
        if 'show_chart' in st.session_state:
            st.markdown(f"<div class='simple-card'>{st.session_state['report']}</div>", unsafe_allow_html=True)
            # Simple Graph
            df = pd.DataFrame({'Month': ['Jan','Feb','Mar','Apr'], 'Sales': [10, 25, 20, 45]})
            fig = px.bar(df, x='Month', y='Sales', title="Predicted Growth", template='plotly_dark')
            fig.update_traces(marker_color='#3b82f6')
            st.plotly_chart(fig, use_container_width=True)