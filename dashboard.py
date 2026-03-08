import streamlit as st
import pandas as pd
from datetime import datetime
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history

# Initialize session state
if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False

# --- Welcome Section ---
if not st.session_state.tracker_started:
    st.title("💧 Welcome to Water Tracker!")
    st.markdown("Track your daily water intake and stay hydrated with AI advice.")
    if st.button("Start Tracking"):
        st.session_state.tracker_started = True
        st.rerun()

# --- Main Dashboard ---
if st.session_state.tracker_started:
    st.title("Water Intake Dashboard")
    agent = WaterIntakeAgent()
    
    # User Identification (Needed for your DB)
    user_id = st.sidebar.text_input("User ID", value="Guest")

    # Input Section
    st.header("Log Your Water Intake")
    intake_amount = st.number_input("Amount (ml)", min_value=0, step=100, value=250)
    
    if st.button("Log Intake"):
        if intake_amount > 0:
            # 1. Save to Database
            log_intake(user_id, intake_amount)
            
            # 2. Get AI Analysis
            with st.spinner("AI is analyzing your hydration..."):
                analysis = agent.analyze_intake(intake_amount)
            
            st.success(f"Logged {intake_amount} ml of water!")
            st.info(f"💡 AI Advice: {analysis}")
        else:
            st.error("Please enter a valid amount.")
    
    # Display History
    st.header("Intake History")
    history_data = get_intake_history(user_id)
    
    if not history_data:
        st.info("No intake logged yet.")
    else:
        # Convert list of tuples to DataFrame for better display
        df = pd.DataFrame(history_data, columns=["Amount (ml)", "Timestamp"])
        df["Timestamp"] = pd.to_datetime(df["Timestamp"]).dt.strftime('%Y-%m-%d %H:%M:%S')
        st.dataframe(df, use_container_width=True)