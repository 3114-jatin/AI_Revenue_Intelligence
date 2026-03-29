
import streamlit as st
import pandas as pd

from prospect_agent import generate_outreach, score_lead
from deal_agent import detect_deal_risk, recovery_play
from churn_agent import predict_churn
from competitive_agent import generate_battlecard
from crm_service import load_crm_data

st.set_page_config(page_title="AI Revenue Intelligence", layout="wide")

st.title("🚀 AI Revenue Intelligence Platform")

menu = st.sidebar.selectbox(
    "Choose Agent",
    [
        "CRM Dashboard",
        "Prospect Outreach",
        "Deal Intelligence",
        "Revenue Retention",
        "Competitive Intelligence"
    ]
)

# -----------------------------
# CRM DASHBOARD
# -----------------------------

if menu == "CRM Dashboard":
    st.header("📊 CRM Pipeline Dashboard")

    df = load_crm_data()
    st.dataframe(df)

    st.subheader("Deal Stage Distribution")
    st.bar_chart(df["stage"].value_counts())

# -----------------------------
# PROSPECT AGENT
# -----------------------------

if menu == "Prospect Outreach":
    st.header("📧 Prospecting Agent")

    name = st.text_input("Prospect Name")
    company = st.text_input("Company")
    role = st.text_input("Role")

    if st.button("Generate Outreach"):
        score = score_lead(company, role)
        email = generate_outreach(name, company, role)

        st.subheader("Lead Score")
        st.success(score)

        st.subheader("Generated Email")
        st.code(email)

# -----------------------------
# DEAL INTELLIGENCE
# -----------------------------

if menu == "Deal Intelligence":
    st.header("⚠️ Deal Intelligence Agent")

    engagement = st.slider("Engagement Score", 0, 100, 50)
    competitor = st.text_input("Competitor Mentioned")

    if st.button("Analyze Deal"):
        risk = detect_deal_risk(engagement)
        play = recovery_play(competitor)

        st.subheader("Deal Risk")
        st.warning(risk)

        st.subheader("Recovery Strategy")
        st.write(play)

# -----------------------------
# CHURN AGENT
# -----------------------------

if menu == "Revenue Retention":
    st.header("📉 Churn Prediction Agent")

    usage = st.number_input("Usage Score")
    tickets = st.number_input("Support Tickets")
    engagement = st.number_input("Engagement Score")

    if st.button("Predict Churn"):
        result = predict_churn(usage, tickets, engagement)
        st.subheader("Prediction")
        st.write(result)

# -----------------------------
# COMPETITIVE AGENT
# -----------------------------

if menu == "Competitive Intelligence":
    st.header("🏆 Competitive Battlecards")

    competitor = st.text_input("Competitor")

    if st.button("Generate Battlecard"):
        card = generate_battlecard(competitor)
        st.json(card)
