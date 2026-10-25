"""AluBL Pro — Dépenses Page."""
import streamlit as st
from config import COMPANY, CURRENCY
from modules.db import load_table, add_depense, get_total_depenses
from .helpers import d

def render_depenses():
    st.subheader("📉 Dépenses — تسجيل المصاريف")
    with st.form(key="form_depenses", clear_on_submit=True):
        c1, c2 = st.columns([1, 1], gap="large")
        with c1:
            st.markdown("### 📉 تسجيل مصروف جديد")
            categorie = st.selectbox("الفئة", ["achat", "salaire", "loyer", "electricite", "eau", "transport", "divers"], key="dep_cat")
            source = st.selectbox("المصدر", ["atelier", "personnel"], key="dep_source")
            description = st.text_input("الوصف", key="dep_desc")
            montant = st.number_input("المبلغ (دج)", 0.0, value=0.0, step=1000.0, key="dep_montant")
            submitted = st.form_submit_button("📉 تسجيل مصروف", type="primary", use_container_width=True)
            if submitted:
                if montant > 0:
                    add_depense(categorie, description, montant, source)
                    st.success(f"✅ تم تسجيل مصروف {montant:,.2f} دج ({source})")
                    st.rerun()
                else: 
                    st.warning("⚠️ المبلغ > 0")
        with c2:
            st.subheader("📊 كل المصاريف")
            tenant_id = st.session_state.get("tenant_id", 11)
            df_dep = load_table("depenses", tenant_id=tenant_id)
            if df_dep.empty: 
                st.info("لا توجد مصاريف")
            else:
                total_all = get_total_depenses()
                total_atelier = get_total_depenses("atelier")
                total_perso = get_total_depenses("personnel")
                m1, m2, m3 = st.columns(3)
                m1.metric("🏭 الورشة", f"{total_atelier:,.2f} {CURRENCY}")
                m2.metric("👤 شخصي", f"{total_perso:,.2f} {CURRENCY}")
                m3.metric("📊 المجموع", f"{total_all:,.2f} {CURRENCY}")
                st.dataframe(df_dep, use_container_width=True, hide_index=True)