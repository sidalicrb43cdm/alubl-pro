"""AluBL Pro — Comptabilité Avancée Page."""
import streamlit as st
from decimal import Decimal
from config import COMPANY, CURRENCY
from modules.db import (
    load_table,
    get_total_paiements,
    get_total_depenses,
    get_total_salaires,
)
from .helpers import d

def benefice_metric(col, value, label_pos="✅ الربح", label_neg="❌ الخسارة"):
    if value >= 0:
        col.metric(label_pos, f"{value:,.2f} {CURRENCY}")
    else:
        col.metric(label_neg, f"{abs(value):,.2f} {CURRENCY}")

def render_comptabilite_avancee():
    st.subheader("🏦 Comptabilité avancée — محاسبة متقدمة")
    total_entrees = get_total_paiements()
    total_dep_atelier = get_total_depenses("atelier")
    total_dep_perso = get_total_depenses("personnel")
    total_salaires = get_total_salaires()
    benefice = total_entrees - total_dep_atelier

    tenant_id = st.session_state.get("tenant_id", 11)
    df_stock = load_table("stock", tenant_id=tenant_id)
    valeur_stock = sum(d(row["qty"]) * d(row["price_buy"]) for _, row in df_stock.iterrows()) if not df_stock.empty else Decimal("0.00")

    st.markdown("### 📋 Bilan (الميزانية)")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 💰 Actif (الأصول)")
        st.metric("💰 الدفعات", f"{total_entrees:,.2f} {CURRENCY}")
        st.metric("📦 قيمة المخزون", f"{valeur_stock:,.2f} {CURRENCY}")
        st.metric("**📊 مجموع الأصول**", f"{total_entrees + valeur_stock:,.2f} {CURRENCY}")
    with c2:
        st.markdown("#### 📉 Passif (الخصوم)")
        st.metric("🏭 مصاريف الورشة", f"{total_dep_atelier:,.2f} {CURRENCY}")
        st.metric("👤 مصاريف شخصية", f"{total_dep_perso:,.2f} {CURRENCY}")
        st.metric("**📊 مجموع الخصوم**", f"{total_dep_atelier + total_dep_perso:,.2f} {CURRENCY}")

    st.divider()
    if benefice >= 0: 
        st.success(f"### ✅ Résultat Net : {benefice:,.2f} {CURRENCY} (ربح)")
    else: 
        st.error(f"### ❌ Résultat Net : {abs(benefice):,.2f} {CURRENCY} (خسارة)")