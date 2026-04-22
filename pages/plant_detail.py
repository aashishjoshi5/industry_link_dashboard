import streamlit as st
import plotly.graph_objects as go
from data_simulator import get_plant_snapshot, get_time_series
from utils import apply_theme, check_status, status_badge
from config import PLANTS, THRESHOLDS

st.set_page_config(page_title="Plant Detail", layout="wide")
apply_theme()
st.title("📊 Plant Detail View")

plant_id = st.selectbox("Select Plant", list(PLANTS.keys()))
info = PLANTS[plant_id]
st.caption(f"📍 {info['location']}  |  🤖 {info['robots']} robots  |  🔧 {info['lines']} production lines")
st.markdown("---")

data = get_plant_snapshot(plant_id)

# Parameter cards
params = list(THRESHOLDS.keys())
cols = st.columns(4)
for i, param in enumerate(params):
    val = data[param]
    t = THRESHOLDS[param]
    status = check_status(param, val)
    delta_color = "off" if status == "OK" else "inverse"
    cols[i % 4].metric(
        label=f"{param.title()} ({t['unit']})",
        value=f"{val} {t['unit']}",
        delta=f"Max: {t['max']}",
        delta_color=delta_color
    )
    if status != "OK":
        cols[i % 4].markdown(f"<small>{status_badge(status)}</small>", unsafe_allow_html=True)

# Time series chart
st.markdown("---")
st.subheader("📈 Parameter Trend (last 5 minutes)")
selected = st.selectbox("Parameter", params)
ts = get_time_series(plant_id, selected)
t = THRESHOLDS[selected]

fig = go.Figure()
fig.add_trace(go.Scatter(x=ts["timestamp"], y=ts["value"],
                         mode="lines+markers", name=selected,
                         line=dict(color="#58a6ff", width=2)))
fig.add_hline(y=t["max"], line_dash="dash", line_color="#e3b341",
              annotation_text="Warning Threshold")
fig.add_hline(y=t["critical"], line_dash="dot", line_color="#f85149",
              annotation_text="Critical Threshold")
fig.update_layout(template="plotly_dark", height=350)
st.plotly_chart(fig, use_container_width=True)

st.button("🔄 Refresh")