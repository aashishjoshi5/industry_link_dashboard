import streamlit as st
import plotly.express as px
import pandas as pd
from data_simulator import get_all_plants_snapshot
from utils import apply_theme, check_status
from config import THRESHOLDS

st.set_page_config(page_title="Plant Overview", layout="wide")
apply_theme()
st.title("🏭 All Plants — KPI Comparison")

df = get_all_plants_snapshot().reset_index()

# Build a status summary table
summary_rows = []
for _, row in df.iterrows():
    r = {"Plant": row["plant_id"]}
    for param in THRESHOLDS:
        val = row[param]
        status = check_status(param, val)
        r[param] = f"{val} {'🔴' if status=='CRITICAL' else '🟡' if status=='WARNING' else '🟢'}"
    summary_rows.append(r)

st.dataframe(pd.DataFrame(summary_rows).set_index("Plant"), use_container_width=True)

# Bar chart comparisons for each parameter
st.markdown("---")
selected_param = st.selectbox("Compare parameter across plants", list(THRESHOLDS.keys()))
unit = THRESHOLDS[selected_param]["unit"]
threshold_max = THRESHOLDS[selected_param]["max"]

fig = px.bar(df, x="plant_id", y=selected_param,
             color_discrete_sequence=["#58a6ff"],
             title=f"{selected_param.title()} by Plant ({unit})",
             template="plotly_dark")
fig.add_hline(y=threshold_max, line_dash="dash", line_color="#e3b341",
              annotation_text=f"Threshold: {threshold_max}")
st.plotly_chart(fig, use_container_width=True)

st.button("🔄 Refresh")