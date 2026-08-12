import streamlit as st
import pandas as pd
import plotly.express as px
pip install streamlit pandas plotly
st.set_page_config(page_title="Fantasy Baseball Trade Engine", layout="wide")
st.title("⚾ Multi-Trade Evaluation Dashboard")

# --- 1. DUMMY DATA BASELINE ---
players_db = pd.DataFrame([
    {"Asset": "Juan Soto (OF)", "Type": "Player", "ROS_Value": 42.0},
    {"Asset": "Tarik Skubal (SP)", "Type": "Player", "ROS_Value": 38.0},
    {"Asset": "Gunnar Henderson (SS)", "Type": "Player", "ROS_Value": 35.0},
    {"Asset": "Pete Alonso (1B)", "Type": "Player", "ROS_Value": 22.0},
    {"Asset": "2027 Pick: Round 1", "Type": "Pick", "ROS_Value": 30.0},
    {"Asset": "2027 Pick: Round 2", "Type": "Pick", "ROS_Value": 18.0},
    {"Asset": "2027 Pick: Round 5", "Type": "Pick", "ROS_Value": 6.0},
])

# --- 2. SIDEBAR: TRADE BUILDER ---
st.sidebar.header("Build a Trade Scenario")

manager = st.sidebar.text_input("Target Manager / Team Name", "Manager 1")

outgoing = st.sidebar.multiselect(
    "Assets You Give Up:",
    options=players_db["Asset"].tolist(),
    default=["Pete Alonso (1B)", "2027 Pick: Round 5"]
)

incoming = st.sidebar.multiselect(
    "Assets You Receive:",
    options=players_db["Asset"].tolist(),
    default=["Tarik Skubal (SP)"]
)

# Valuation Calculations
val_out = players_db[players_db["Asset"].isin(outgoing)]["ROS_Value"].sum()
val_in = players_db[players_db["Asset"].isin(incoming)]["ROS_Value"].sum()
net_delta = val_in - val_out

# --- 3. MAIN DASHBOARD AREA ---
col1, col2, col3 = st.columns(3)
col1.metric("Outgoing Value", f"${val_out:.1f}")
col2.metric("Incoming Value", f"${val_in:.1f}")
col3.metric("Net Trade Delta", f"${net_delta:+.1f}", delta_color="normal")

st.divider()

# Conflict / Collision Check
all_selected = outgoing + incoming
if len(all_selected) != len(set(all_selected)):
    st.error("⚠️ Asset Collision Warning: The same asset is selected in both incoming and outgoing lists!")

# Visualization: Asset Comparison Chart
trade_summary_df = pd.DataFrame([
    {"Side": "Outgoing", "Value": val_out},
    {"Side": "Incoming", "Value": val_in}
])

fig = px.bar(
    trade_summary_df, 
    x="Side", 
    y="Value", 
    color="Side", 
    text_auto=".1f",
    title=f"Trade Value Profile vs. {manager}",
    color_discrete_map={"Outgoing": "#EF553B", "Incoming": "#00CC96"}
)
st.plotly_chart(fig, use_container_width=True)
