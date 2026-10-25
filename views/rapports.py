"""AluBL Pro — Rapports Page."""
import streamlit as st
import pandas as pd
from decimal import Decimal
from config import COMPANY, CURRENCY
from modules.db import load_table
from .helpers import d

def benefice_metric(col, value, label_pos="✅ الربح", label_neg="❌ الخسارة"):
    if value >= 0:
        col.metric(label_pos, f"{value:,.2f} {CURRENCY}")
    else:
        col.metric(label_neg, f"{abs(value):,.2f} {CURRENCY}")

def render_rapports():
    st.subheader("📈 Rapports — تقارير")
    st.markdown("### 📅 الفترة")
    c1, c2 = st.columns(2)
    with c1: date_debut = st.date_input("من تاريخ", key="rap_debut")
    with c2: date_fin = st.date_input("إلى تاريخ", key="rap_fin")
    st.divider()

    tenant_id = st.session_state.get("tenant_id", 11)
    df_devis = load_table("devis", tenant_id=tenant_id)
    df_pay = load_table("paiements", tenant_id=tenant_id)
    df_dep = load_table("depenses", tenant_id=tenant_id)

    def filter_by_date(df, start, end):
        if df.empty: return df
        df = df.copy()
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        return df[(df["date"] >= pd.to_datetime(start)) & (df["date"] <= pd.to_datetime(end))]

    df_devis_f = filter_by_date(df_devis, date_debut, date_fin)
    df_pay_f = filter_by_date(df_pay, date_debut, date_fin)
    df_dep_f = filter_by_date(df_dep, date_debut, date_fin)

    total_devis = sum((d(v) for v in df_devis_f["total"]), Decimal("0.00")) if not df_devis_f.empty else Decimal("0.00")
    total_entrees = sum((d(v) for v in df_pay_f["montant"]), Decimal("0.00")) if not df_pay_f.empty else Decimal("0.00")
    total_dep_atelier = sum((d(v) for v in df_dep_f[df_dep_f["source"] == "atelier"]["montant"]), Decimal("0.00")) if not df_dep_f.empty else Decimal("0.00")
    benefice = total_entrees - total_dep_atelier
    
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("📋 عدد Devis", len(df_devis_f))
    m2.metric("💵 مجموع Devis", f"{total_devis:,.2f} {CURRENCY}")
    m3.metric("💰 الإيرادات", f"{total_entrees:,.2f} {CURRENCY}")
    benefice_metric(m4, benefice)

    st.divider()
    st.markdown("### 📋 Devis حسب الزبون")
    if not df_devis_f.empty:
        df_client = df_devis_f.groupby("customer_name")["total"].sum().reset_index()
        df_client.columns = ["الزبون", "المجموع"]
        st.dataframe(df_client, use_container_width=True, hide_index=True)
        st.bar_chart(df_client.set_index("الزبون"))
    else: st.info("لا توجد Devis")
    
    st.divider()
    st.markdown("### 📉 المصاريف حسب الفئة")
    if not df_dep_f.empty:
        df_cat = df_dep_f.groupby("categorie")["montant"].sum().reset_index()
        df_cat.columns = ["الفئة", "المجموع"]
        st.dataframe(df_cat, use_container_width=True, hide_index=True)
        st.bar_chart(df_cat.set_index("الفئة"))
    else: st.info("لا توجد مصاريف")