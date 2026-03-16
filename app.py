import streamlit as st
import json
import time

from src.analysis.analyze_complaint import analyze_complaint
from src.orchestration.customer_memory import load_customer
from src.orchestration.pipeline import show_pipeline
from src.orchestration.transcript_loader import load_transcripts
from src.agents.action_agent import run_agent
from src.orchestration.analytics import load_analytics, update_analytics

st.set_page_config(page_title="AI Customer Support Agent", layout="centered")

st.title("AI Customer Support Agent Demo")

# ------------------------------
# LOAD TRANSCRIPTS (SIMULATES S3)
# ------------------------------

transcripts = load_transcripts()

call_id = st.selectbox(
    "Select Complaint ID",
    ["-- Select a complaint --"] + list(transcripts.keys())
)

if call_id != "-- Select a complaint --":

    complaint = transcripts[call_id]["transcript"]
    customer_id = transcripts[call_id]["customer_id"]

    st.subheader("Complaint Transcript")
    st.info(complaint)

# ------------------------------
# PIPELINE PANEL
# ------------------------------

st.subheader("System Pipeline")

pipeline_placeholder = st.empty()

st.write(
"This system analyzes customer complaints and triggers autonomous support agents."
)

# ------------------------------
# ANALYZE BUTTON
# ------------------------------

if st.button("Analyze Complaint"):

    # Stage 1
    pipeline_placeholder.write(show_pipeline(0))
    st.write("1️⃣ Complaint received")
    time.sleep(0.8)

    customer = load_customer(customer_id)

    # Stage 2
    pipeline_placeholder.write(show_pipeline(2))
    st.write("2️⃣ Retrieved customer history")
    time.sleep(0.8)

    with open("prompts/analysis_prompt.txt") as f:
        prompt_template = f.read()

    prompt = prompt_template.format(
        customer_context=json.dumps(customer),
        complaint=complaint
    )

    # Stage 3
    pipeline_placeholder.write(show_pipeline(4))
    st.write("3️⃣ AI analyzing complaint")
    time.sleep(0.8)

    result = analyze_complaint(prompt)

    st.write("4️⃣ Decision generated")
    time.sleep(0.8)

    # ------------------------------
    # SHOW ANALYSIS
    # ------------------------------

    st.subheader("AI Analysis Result")

    col1, col2 = st.columns(2)

    col1.metric("Sentiment", result["sentiment"])
    col1.metric("Complaint Type", result["complaint_type"])

    col2.metric("Confidence", result["confidence"])
    col2.metric("Churn Risk", result["churn_risk"])

    st.write("Recommended Action:", result["recommended_action"])

    # ------------------------------
    # AGENT EXECUTION
    # ------------------------------

    st.subheader("Agent Execution")

    action = run_agent(result["recommended_action"])
    
    stats = update_analytics(result["recommended_action"])

    pipeline_placeholder.write(show_pipeline(6))

    st.write("5️⃣ Agent triggered")
    time.sleep(0.5)

    st.success(action["agent"])

    st.write("Case ID:", action["case_id"])
    st.write(action["message"])

    st.subheader("Workflow Complete")
    
    st.subheader("Support Analytics Dashboard")

    stats = load_analytics()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Complaints", stats["total_calls"])
    col2.metric("Refund Cases", stats["refunds"])
    col3.metric("Retention Offers", stats["retention"])
    col4.metric("Escalations", stats["escalations"])