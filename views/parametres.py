"""AluBL Pro — Paramètres Page."""
import streamlit as st
from config import COMPANY, CURRENCY
from modules.db import get_parametre, set_parametre, set_prix
from .helpers import escape

def render_parametres():
    st.subheader("⚙️ Paramètres — إعدادات الشركة")
    with st.form(key="form_parametres", clear_on_submit=False):
        st.markdown("### 🏢 معلومات الشركة")
        c1, c2 = st.columns(2)
        with c1:
            comp_name = st.text_input("اسم الشركة", value=get_parametre("comp_name", COMPANY["name"]), key="p_name")
            comp_phone = st.text_input("الهاتف", value=get_parametre("comp_phone", COMPANY["phone"]), key="p_phone")
        with c2:
            comp_email = st.text_input("الإيميل", value=get_parametre("comp_email", COMPANY["email"]), key="p_email")
            comp_addr = st.text_input("العنوان", value=get_parametre("comp_addr", COMPANY["address"]), key="p_addr")
        submitted = st.form_submit_button("💾 حفظ معلومات الشركة", type="primary", use_container_width=True)
        if submitted:
            set_parametre("comp_name", comp_name)
            set_parametre("comp_phone", comp_phone)
            set_parametre("comp_email", comp_email)
            set_parametre("comp_addr", comp_addr)
            st.success("✅ تم الحفظ"); st.rerun()
    
    st.divider()
    st.markdown("### 💰 الأسعار الافتراضية")
    with st.form(key="form_prix", clear_on_submit=False):
        c3, c4, c5 = st.columns(3)
        with c3: p_alu_def = st.number_input("الألومنيوم (دج/م)", 0.0, value=1200.0, step=50.0, key="par_pa")
        with c4: p_vit_def = st.number_input("الفتراغ (دج/م²)", 0.0, value=0.0, step=50.0, key="par_pv")
        with c5: p_vol_def = st.number_input("الڤولي (دج/م²)", 0.0, value=0.0, step=50.0, key="par_po")
        submitted_prix = st.form_submit_button("💾 حفظ الأسعار الافتراضية")
        if submitted_prix:
            set_prix("alu", "الألومنيوم", p_alu_def)
            set_prix("vitrage", "الفتراغ", p_vit_def)
            set_prix("volet", "الڤولي", p_vol_def)
            st.success("✅ تم الحفظ"); st.rerun()

    st.divider()
    st.info("**AluBL Pro v4.4** — تطبيق إدارة ورشة الألومنيوم")
    st.write(f"• **العملة**: {CURRENCY}")