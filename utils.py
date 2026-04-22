# utils.py
import streamlit as st
from config import THRESHOLDS

def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        background-color: #0d1117;
        color: #e6edf3;
    }
    .stMetric { background: #161b22; border-radius: 8px; padding: 12px; border: 1px solid #30363d; }
    .alert-critical { background: #3d0f0f; border-left: 4px solid #f85149; padding: 10px 14px; border-radius: 4px; margin: 4px 0; }
    .alert-warning  { background: #2d1f00; border-left: 4px solid #e3b341; padding: 10px 14px; border-radius: 4px; margin: 4px 0; }
    .status-ok      { color: #3fb950; font-weight: 600; }
    .status-warn    { color: #e3b341; font-weight: 600; }
    .status-crit    { color: #f85149; font-weight: 600; }
    </style>
    """, unsafe_allow_html=True)

def check_status(param, value):
    """Returns 'OK', 'WARNING', or 'CRITICAL'"""
    t = THRESHOLDS[param]
    if value > t["critical"] or value < t["min"] * 0.8:
        return "CRITICAL"
    elif value > t["max"] or value < t["min"]:
        return "WARNING"
    return "OK"

def status_badge(status):
    colors = {"OK": "#3fb950", "WARNING": "#e3b341", "CRITICAL": "#f85149"}
    c = colors.get(status, "#8b949e")
    return f'<span style="color:{c};font-weight:700">● {status}</span>'

def severity_color(severity):
    return {"Low": "#3fb950", "Medium": "#e3b341", "High": "#f0883e", "Critical": "#f85149"}.get(severity, "gray")