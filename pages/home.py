import streamlit as st
import plotly.graph_objects as go
from data_simulator import get_all_plants_snapshot, get_alert_history
from utils import apply_theme, check_status
from config import PLANTS

st.set_page_config(page_title="Home", layout="wide")
apply_theme()
st.title("🏠 System Overview")

df = get_all_plants_snapshot()
alerts = get_alert_history(20)
active_alerts = alerts[alerts["status"] == "Active"]

# Top KPI row
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Plants", len(PLANTS))
c2.metric("Active Alerts", len(active_alerts), delta=f"+{len(active_alerts[active_alerts['severity']=='CRITICAL'])} critical")
c3.metric("Robots Online", sum(p["robots"] for p in PLANTS.values()))
c4.metric("Avg Temperature", f"{df['temperature'].mean():.1f}°C")

st.markdown("---")
st.subheader("Plant Health Matrix")

# Color-coded health per plant
cols = st.columns(len(PLANTS))
for col, (plant_id, info) in zip(cols, PLANTS.items()):
    row = df.loc[plant_id]
    statuses = [check_status(p, row[p]) for p in row.index if p not in ["timestamp"]]
    if "CRITICAL" in statuses:   health, color = "CRITICAL", "🔴"
    elif "WARNING" in statuses:  health, color = "WARNING",  "🟡"
    else:                         health, color = "HEALTHY",  "🟢"
    col.markdown(f"### {color} {plant_id}")
    col.caption(f"{info['location']} · {info['robots']} robots")
    col.caption(f"Status: **{health}**")

# Recent alerts table
st.markdown("---")
st.subheader("🚨 Recent Alerts")
st.dataframe(active_alerts[["timestamp","plant","parameter","value","threshold","severity"]].head(10),
             use_container_width=True)

# Auto-refresh
import time
time.sleep(0.1)
st.button("🔄 Refresh")