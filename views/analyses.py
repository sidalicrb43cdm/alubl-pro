"""AluBL Pro — Analyses Page."""
import streamlit as st
from modules.db import get_top_clients, get_monthly_sales
from .helpers import d

def render_analyses():
    st.subheader("📊 Analyses — تحليلات متقدمة")
    
    st.markdown("### 🏆 أفضل 5 زبناء")
    df_top_clients = get_top_clients(5)
    if not df_top_clients.empty:
        df_top_clients.columns = ["الزبون", "المجموع"]
        c1, c2 = st.columns([1, 1])
        with c1: 
            st.dataframe(df_top_clients, use_container_width=True, hide_index=True)
        with c2: 
            st.bar_chart(df_top_clients.set_index("الزبون"))
    else: 
        st.info("لا توجد بيانات")
    
    st.divider()
    st.markdown("### 📈 المبيعات الشهرية")
    df_monthly = get_monthly_sales()
    if not df_monthly.empty:
        df_monthly.columns = ["الشهر", "المجموع"]
        st.dataframe(df_monthly, use_container_width=True, hide_index=True)
        st.line_chart(df_monthly.set_index("الشهر"))
    else: 
        st.info("لا توجد بيانات")