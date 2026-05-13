import streamlit as st
import google.generativeai as genai
import requests
import pandas as pd

# --- SETUP ---
# Replace with your free keys
GEMINI_KEY = "YOUR_GEMINI_API_KEY"
FINNHUB_KEY = "YOUR_FINNHUB_API_KEY"

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

st.set_page_config(page_title="Omni-Agent 2026", layout="wide")
st.title("🤖 Omni-Agent: Research, Code & Trade")

# --- SIDEBAR: MODE SELECTION ---
mode = st.sidebar.radio("Choose Your Tool", ["Market Analyst", "App Architect", "Reliable Researcher"])

# --- MODE 1: MARKET ANALYST (Trading & Predictions) ---
if mode == "Market Analyst":
    symbol = st.text_input("Enter Stock/Crypto Symbol (e.g., AAPL or BTC):", "BTC")
    
    # Pull Real Data
    data_url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={FINNHUB_KEY}"
    res = requests.get(data_url).json()
    
    if 'c' in res:
        st.metric(label=f"Current Price ({symbol})", value=f"${res['c']}")
        
        if st.button("Predict Next Movement"):
            # The "Reliable" Prompt
            prompt = f"Analyze the current price of {symbol} (${res['c']}). Using historical patterns and standard financial calculations, what is the 24-hour outlook? List risks first."
            prediction = model.generate_content(prompt)
            st.write(prediction.text)

# --- MODE 2: APP ARCHITECT (Coding) ---
elif mode == "App Architect":
    app_idea = st.text_area("Describe the app you want to build:", "An app that tracks my trucking miles and fuel costs.")
    
    if st.button("Generate Code"):
        coding_prompt = f"Write a complete, single-file Python Streamlit script for: {app_idea}. Include comments explaining each part."
        code_output = model.generate_content(coding_prompt)
        st.code(code_output.text, language='python')

# --- MODE 3: RELIABLE RESEARCHER ---
elif mode == "Reliable Researcher":
    topic = st.text_input("What do you need a deep-dive on?", "How to start a trucking company in California 2026")
    
    if st.button("Research Now"):
        research_prompt = f"Provide a detailed report on {topic}. Only use information from official government (.gov), educational (.edu), or verified news sources. Cite your sources."
        report = model.generate_content(research_prompt)
        st.write(report.text)