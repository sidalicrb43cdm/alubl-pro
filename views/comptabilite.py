"""AluBL Pro — Comptabilité Page (via API)."""
import streamlit as st
import requests
import os
from dotenv import load_dotenv

from config import CURRENCY

load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def render_comptabilite():
    st.subheader("💰 Comptabilité — المحاسبة (DFC)")
    token = st.session_state.get("token")
    
    res = requests.get(
        f"{API_URL}/api/stats/finance",
        headers={"Authorization": f"Bearer {token}"},
    )
    if res.status_code == 200:
        data = res.json()
        m1, m2, m3 = st.columns(3)
        m1.metric("💰 المداخيل", f"{data['total_revenus']:,.2f} {CURRENCY}")
        m2.metric("💵 الرواتب", f"{data['total_salaires']:,.2f} {CURRENCY}")
        m3.metric("📉 المصاريف", f"{data['total_depenses']:,.2f} {CURRENCY}")
        
        benefice = data['total_revenus'] - data['total_salaires'] - data['total_depenses']
        if benefice >= 0:
            st.success(f"✅ الربح الصافي: {benefice:,.2f} {CURRENCY}")
        else:
            st.error(f"❌ الخسارة الصافية: {abs(benefice):,.2f} {CURRENCY}")
    else:
        st.error("❌ فشل جلب الإحصائيات المالية")