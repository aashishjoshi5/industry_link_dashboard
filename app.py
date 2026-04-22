# app.py
import streamlit as st
from utils import apply_theme

st.set_page_config(
    page_title="NexusIQ | Manufacturing Intelligence",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()

st.title("🏭 NexusIQ — Manufacturing Intelligence Platform")
st.markdown("Select a page from the sidebar to begin monitoring.")

# Sidebar global filters
with st.sidebar:
    st.image("https://via.placeholder.com/200x50?text=NexusIQ", width=True)
    st.markdown("---")
    st.caption("v1.0.0  |  Live Monitoring Active")