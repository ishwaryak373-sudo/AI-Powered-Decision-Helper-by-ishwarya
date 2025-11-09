# Filename: ai_decision_helper.py
import streamlit as st
import pandas as pd
import pickle
import random
from datetime import date

# -------------------------------
# Data Persistence
# -------------------------------
DATA_FILE = "decision_data.pkl"

def load_data():
    try:
        with open(DATA_FILE, "rb") as f:
            return pickle.load(f)
    except:
        return {"decisions": []}

def save_data(data):
    with open(DATA_FILE, "wb") as f:
        pickle.dump(data, f)

data = load_data()

# -------------------------------
# App Settings
# -------------------------------
st.set_page_config(page_title="AI-Powered Decision Helper", layout="wide")
st.title("🤖 AI-Powered Decision Helper")

# Sidebar Theme
theme = st.sidebar.radio("Theme", ["Light", "Dark"])
if theme == "Dark":
    st.markdown(
        """
        <style>
        .main {background-color: #0E1117; color: white;}
        .stButton>button {background-color:#4CAF50; color:white;}
        </style>
        """, unsafe_allow_html=True
    )

# -------------------------------
# Section 1: Decision Input
# -------------------------------
st.header("📝 Enter a Decision")
decision_title = st.text_input("Decision Title / Dilemma")
options_text = st.text_area("Enter options separated by commas (e.g., Option1, Option2, Option3)")

if st.button("Analyze Decision"):
    if decision_title and options_text:
        options = [o.strip() for o in options_text.split(',') if o.strip()]
        decision_entry = {"title": decision_title, "options": []}
        for opt in options:
            pros = st.text_area(f"Pros for {opt}", key=f"pros_{opt}")
            cons = st.text_area(f"Cons for {opt}", key=f"cons_{opt}")
            score = len(pros.split()) - len(cons.split())  # Simple scoring
            decision_entry["options"].append({"option": opt, "pros": pros, "cons": cons, "score": score})
        decision_entry["options"].sort(key=lambda x: x["score"], reverse=True)
        data["decisions"].append({"date": date.today().strftime("%Y-%m-%d"), **decision_entry})
        save_data(data)
        st.success("Decision analyzed and saved!")

# -------------------------------
# Section 2: Decision Results Visualization
# -------------------------------
st.header("📊 Decision Map / Ranking")
if data["decisions"]:
    latest = data["decisions"][-1]
    st.subheader(f"Decision: {latest['title']}")
    df = pd.DataFrame(latest["options"])
    st.table(df[["option", "score"]])
    st.bar_chart(df.set_index("option")["score"])

# -------------------------------
# Section 3: Past Decisions Tracker
# -------------------------------
st.header("📂 Past Decisions")
if data["decisions"]:
    for d in data["decisions"][::-1]:
        st.write(f"**{d['date']} - {d['title']}**")
        df_past = pd.DataFrame(d["options"])
        st.table(df_past[["option", "score"]])

# -------------------------------
# Section 4: Motivational / Decision Tips
# -------------------------------
st.header("💡 Daily Decision Tips")
tips = [
    "Break complex choices into smaller steps.",
    "Weigh pros and cons carefully.",
    "Consider long-term impact, not just short-term gains.",
    "Don't rush; give yourself time to think clearly.",
    "Trust your experience and intuition."
]
st.info(random.choice(tips))
