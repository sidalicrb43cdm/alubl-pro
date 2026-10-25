"""AluBL Pro — Planning Page."""
import streamlit as st
from modules.db import load_table

def render_planning():
    st.subheader("📅 Planning — تخطيط الإنتاج")
    tenant_id = st.session_state.get("tenant_id", 11)
    df_devis = load_table("devis", tenant_id=tenant_id)
    if df_devis.empty: 
        st.info("لا توجد Devis")
    else:
        df_pending = df_devis[df_devis["status"] == "pending"]
        df_en_cours = df_devis[df_devis["status"] == "en_cours"]
        df_termine = df_devis[df_devis["status"] == "termine"]
        df_livre = df_devis[df_devis["status"] == "livre"]
        
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("⏳ في الانتظار", len(df_pending))
        m2.metric("🔨 قيد الإنجاز", len(df_en_cours))
        m3.metric("✅ كمل", len(df_termine))
        m4.metric("📦 تسلم", len(df_livre))