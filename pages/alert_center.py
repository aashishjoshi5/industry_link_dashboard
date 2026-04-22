import streamlit as st
import plotly.express as px
from data_simulator import get_alert_history
from utils import apply_theme

st.set_page_config(page_title="Alert Center", layout="wide")
apply_theme()
st.title("🚨 Alert Center")

alerts = get_alert_history(80)

# Filters
col1, col2, col3 = st.columns(3)
severity_filter = col1.multiselect("Severity", ["CRITICAL","WARNING"], default=["CRITICAL","WARNING"])
status_filter   = col2.multiselect("Status", ["Active","Resolved"], default=["Active"])
plant_filter    = col3.multiselect("Plant", alerts["plant"].unique().tolist(), default=alerts["plant"].unique().tolist())

filtered = alerts[
    alerts["severity"].isin(severity_filter) &
    alerts["status"].isin(status_filter) &
    alerts["plant"].isin(plant_filter)
]

# KPIs
c1, c2, c3 = st.columns(3)
c1.metric("Total Alerts", len(filtered))
c2.metric("Critical", len(filtered[filtered["severity"]=="CRITICAL"]))
c3.metric("Active", len(filtered[filtered["status"]=="Active"]))

st.markdown("---")

# Alerts per plant bar chart
fig = px.histogram(filtered, x="plant", color="severity",
                   color_discrete_map={"CRITICAL":"#f85149","WARNING":"#e3b341"},
                   template="plotly_dark", title="Alert Distribution by Plant")
st.plotly_chart(fig, use_container_width=True)

# Alert table with colored severity
st.subheader("Alert Records")
st.dataframe(filtered[["timestamp","plant","parameter","value","threshold","unit","severity","status"]],
             use_container_width=True)