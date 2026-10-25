"""AluBL Pro — Stock Page."""
import streamlit as st
from modules.db import load_table

def render_stock():
    st.subheader("📦 المخزون الحالي")
    tenant_id = st.session_state.get("tenant_id", 11)
    stock_df = load_table("stock", tenant_id=tenant_id)
    if stock_df.empty: 
        st.info("المخزون فارغ")
    else: 
        st.dataframe(stock_df, use_container_width=True, hide_index=True)