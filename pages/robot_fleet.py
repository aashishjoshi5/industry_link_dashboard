import streamlit as st
import pandas as pd
import random
from utils import apply_theme
from config import PLANTS

st.set_page_config(page_title="Robot Fleet", layout="wide")
apply_theme()
st.title("🤖 Robot Fleet Status")

# Generate robot data
rows = []
statuses = ["Online", "Online", "Online", "Maintenance", "Offline"]
tasks = ["Weld Inspection", "Surface Scan", "Thermal Check", "Pressure Test", "Idle"]
for plant_id, info in PLANTS.items():
    for i in range(info["robots"]):
        rows.append({
            "Plant": plant_id,
            "Robot ID": f"R{i+1:02d}",
            "Status": random.choice(statuses),
            "Task": random.choice(tasks),
            "Uptime (hrs)": round(random.uniform(100, 5000), 1),
            "Defects Detected (today)": random.randint(0, 15),
            "Battery/Power %": random.randint(45, 100),
            "Last Service": f"{random.randint(1,30)} days ago",
        })

df = pd.DataFrame(rows)
plant_sel = st.selectbox("Filter by Plant", ["All"] + list(PLANTS.keys()))
if plant_sel != "All":
    df = df[df["Plant"] == plant_sel]

# Summary metrics
c1, c2, c3 = st.columns(3)
c1.metric("Total Robots", len(df))
c2.metric("Online", len(df[df["Status"]=="Online"]))
c3.metric("Needs Attention", len(df[df["Status"].isin(["Maintenance","Offline"])]))

st.markdown("---")
st.dataframe(df, use_container_width=True)