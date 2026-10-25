"""AluBL Pro — Dashboard Page."""
import streamlit as st
from decimal import Decimal
from config import COMPANY, CURRENCY 
from modules.db import load_table, get_total_paiements, get_total_depenses

def render_dashboard():
    st.subheader("🏠 الواجهة الرئيسية")
    st.markdown("### 🎯 واش راك حاب تدير؟")
    shortcuts = [
        ("📋\n\nDevis\n(طلبية جديدة)", "📋 Bon Devis"), ("🏭\n\nFabrication\n(أمر إنتاج)", "🏭 Ordre de Fabrication"),
        ("💵\n\nPaiement\n(دفعة جديدة)", "💵 Paiements"), ("💰\n\nSalaires\n(أجور الخدامين)", "💵 Salaires"),
        ("👥\n\nEmployés\n(الخدامين + الحضور)", "👥 Employés"), ("📦\n\nStock\n(المخزون)", "📦 المخزون"),
        ("📉\n\nDépenses\n(مصاريف)", "📉 Dépenses"), ("💰\n\nComptabilité\n(حساب الورشة)", "💰 Comptabilité"),
    ]
    for i in range(0, len(shortcuts), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            idx = i + j
            if idx >= len(shortcuts): break
            label, target = shortcuts[idx]
            with col:
                if st.button(label, key=f"home_{idx}", use_container_width=True):
                    st.session_state.page_redirect = target
                    st.rerun()
    st.divider()
    st.markdown("### 📊 إحصائيات سريعة")
    tenant_id = st.session_state.get("tenant_id", 11)
    df_devis = load_table("devis", tenant_id=tenant_id)
    df_pay = load_table("paiements", tenant_id=tenant_id)
    df_dep = load_table("depenses", tenant_id=tenant_id)
    df_emp = load_table("employees", tenant_id=tenant_id)
    nb_devis = len(df_devis) if not df_devis.empty else 0
    nb_pay = len(df_pay) if not df_pay.empty else 0
    nb_emp = len(df_emp) if not df_emp.empty else 0
    total_entrees = get_total_paiements(); total_dep_atelier = get_total_depenses("atelier")
    total_dep_perso = get_total_depenses("personnel")
    benefice = total_entrees - total_dep_atelier
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("📋 Devis", nb_devis); m2.metric("💰 الإيرادات", f"{total_entrees:,.0f} دج")
    m3.metric("🏭 مصاريف", f"{total_dep_atelier:,.0f} دج")
    if benefice >= 0: m4.metric("✅ الربح", f"{benefice:,.0f} دج")
    else: m4.metric("❌ الخسارة", f"{abs(benefice):,.0f} دج")
    m5, m6, m7, m8 = st.columns(4)
    m5.metric("💵 دفعات", nb_pay); m6.metric("👤 مصاريف شخصية", f"{total_dep_perso:,.0f} دج")
    m7.metric("👥 موظفين", nb_emp)
    nb_clients = df_devis["customer_name"].nunique() if not df_devis.empty else 0
    m8.metric("👨‍👩‍👧 زبناء", nb_clients)