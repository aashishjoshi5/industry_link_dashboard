import streamlit as st
import plotly.express as px
from data_simulator import get_defect_log
from utils import apply_theme

st.set_page_config(page_title="Defect Log", layout="wide")
apply_theme()
st.title("🔍 Defect Log")

df = get_defect_log(150)

col1, col2 = st.columns(2)
plant_f = col1.multiselect("Plant", df["plant"].unique(), default=df["plant"].unique())
sev_f   = col2.multiselect("Severity", df["severity"].unique(), default=df["severity"].unique())
filtered = df[df["plant"].isin(plant_f) & df["severity"].isin(sev_f)]

# KPIs
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Defects", len(filtered))
c2.metric("Critical", len(filtered[filtered["severity"]=="Critical"]))
c3.metric("Open", len(filtered[filtered["status"]=="Open"]))
c4.metric("Avg Confidence", f"{filtered['confidence'].mean()*100:.1f}%")

st.markdown("---")
fig = px.pie(filtered, names="defect_type", title="Defect Type Distribution",
             template="plotly_dark", hole=0.4)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Defect Records")
st.dataframe(filtered[["id","timestamp","plant","robot","defect_type","severity","confidence","status"]],
             use_container_width=True)

import streamlit as st
from streamlit_autorefresh import st_autorefresh

# Auto-refresh every 5 seconds
st_autorefresh(interval=5000, key="live_data")