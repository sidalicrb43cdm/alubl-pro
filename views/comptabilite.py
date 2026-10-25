"""AluBL Pro — Comptabilité Page."""
import streamlit as st
from config import COMPANY, CURRENCY
from modules.db import (
    load_table,
    get_total_paiements,
    get_total_depenses,
)
from .helpers import d

def benefice_metric(col, value, label_pos="✅ الربح", label_neg="❌ الخسارة"):
    """دالة مساعدة لعرض الربح أو الخسارة."""
    if value >= 0:
        col.metric(label_pos, f"{value:,.2f} {CURRENCY}")
    else:
        col.metric(label_neg, f"{abs(value):,.2f} {CURRENCY}")

def render_comptabilite():
    st.subheader("💰 Comptabilité — المحاسبة")
    
    total_entrees = get_total_paiements()
    total_depenses_atelier = get_total_depenses("atelier")
    total_depenses_perso = get_total_depenses("personnel")
    benefice = total_entrees - total_depenses_atelier
    
    m1, m2, m3 = st.columns(3)
    m1.metric("💰 الإيرادات", f"{total_entrees:,.2f} {CURRENCY}")
    m2.metric("🏭 مصاريف الورشة", f"{total_depenses_atelier:,.2f} {CURRENCY}")
    benefice_metric(m3, benefice)
    
    st.caption(f"👤 مصاريف شخصية (خارج الحساب): {total_depenses_perso:,.2f} {CURRENCY}")
    
    st.divider()
    tab1, tab2, tab3 = st.tabs(["💵 الدفعات", "📉 المصاريف", "📋 Devis + Avance"])
    tenant_id = st.session_state.get("tenant_id", 11)
    
    with tab1:
        df_pay = load_table("paiements", tenant_id=tenant_id)
        if not df_pay.empty: 
            st.dataframe(df_pay, use_container_width=True, hide_index=True)
        else: 
            st.info("لا توجد دفعات")
    
    with tab2:
        df_dep = load_table("depenses", tenant_id=tenant_id)
        if not df_dep.empty: 
            st.dataframe(df_dep, use_container_width=True, hide_index=True)
        else: 
            st.info("لا توجد مصاريف")
    
    with tab3:
        df_devis = load_table("devis", tenant_id=tenant_id)
        if not df_devis.empty: 
            st.dataframe(
                df_devis[["id", "customer_name", "system_name", "total", "avance", "reste", "status"]], 
                use_container_width=True, 
                hide_index=True
            )
        else: 
            st.info("لا توجد Devis")