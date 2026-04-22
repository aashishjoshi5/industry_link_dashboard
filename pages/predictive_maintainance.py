import streamlit as st
import plotly.express as px
import pandas as pd
import random
from utils import apply_theme
from config import PLANTS

st.set_page_config(page_title="Predictive Maintenance", layout="wide")
apply_theme()
st.title("🔧 Predictive Maintenance")

# Simulate maintenance scores
rows = []
components = ["Motor A", "Pump B", "Conveyor Belt", "Sensor Array", "Hydraulic Unit"]
for plant in PLANTS:
    for comp in components:
        score = random.randint(20, 99)
        rows.append({
            "Plant": plant,
            "Component": comp,
            "Health Score": score,
            "Risk Level": "Critical" if score < 40 else "High" if score < 60 else "Medium" if score < 80 else "Low",
            "Next Service (days)": random.randint(1, 90),
            "Predicted Failure (days)": random.randint(5, 120),
            "Last Serviced": f"{random.randint(1, 60)} days ago",
        })
df = pd.DataFrame(rows)

plant_sel = st.selectbox("Select Plant", ["All"] + list(PLANTS.keys()))
if plant_sel != "All":
    df = df[df["Plant"] == plant_sel]

# Risk summary
c1, c2, c3 = st.columns(3)
c1.metric("Components Monitored", len(df))
c2.metric("Critical Risk", len(df[df["Risk Level"]=="Critical"]))
c3.metric("Avg Health Score", f"{df['Health Score'].mean():.0f}/100")

st.markdown("---")
fig = px.bar(df, x="Component", y="Health Score", color="Risk Level", facet_col="Plant",
             color_discrete_map={"Low":"#3fb950","Medium":"#e3b341","High":"#f0883e","Critical":"#f85149"},
             template="plotly_dark", title="Component Health by Plant")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Maintenance Schedule")
st.dataframe(df.sort_values("Health Score"), use_container_width=True)