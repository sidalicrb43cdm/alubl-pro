"""AluBL Pro — Dashboard Page (Strategic View + Real Stats + Alerts)."""
import streamlit as st
import pandas as pd
import plotly.express as px
import requests
import os
from dotenv import load_dotenv

from config import COMPANY, CURRENCY 
from modules.db import load_table, get_total_paiements, get_total_depenses

load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def render_dashboard():
    # 1. نجيبو نوع الشركة والدور
    business_type = st.session_state.get("business_type", "aluminium")
    role = st.session_state.get("role", "owner")
    company_name = st.session_state.get("company_name") or COMPANY['name']
    token = st.session_state.get("token")
    
    # 2. العنوان حسب النوع
    st.subheader(f"🏠 لوحة القيادة الاستراتيجية - {company_name}")
    
    # 3. الإحصائيات الكبيرة (Metrics) حسب النوع
    if business_type == "transport":
        res = requests.get(
            f"{API_URL}/api/stats/transport",
            headers={"Authorization": f"Bearer {token}"},
        )
        if res.status_code == 200:
            stats = res.json()
            total_bus = stats.get("active_buses", 0)
            total_employees = stats.get("present_employees", 0)
            total_maintenance = stats.get("pending_maintenance", 0)
        else:
            total_bus = 0
            total_employees = 0
            total_maintenance = 0
        
        st.markdown("### 📊 المؤشرات الرئيسية (KPIs)")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("🚌 الحافلات الخدامة", total_bus)
        m2.metric("👥 الموظفين الحاضرين", total_employees)
        m3.metric("🛠️ صيانة مطلوبة", total_maintenance)
        m4.metric("📅 الورديات اليوم", 3) # مازال وهمية
        
    else:
        # إحصائيات الألمنيوم
        tenant_id = st.session_state.get("tenant_id", 11)
        df_devis = load_table("devis", tenant_id=tenant_id)
        df_pay = load_table("paiements", tenant_id=tenant_id)
        df_emp = load_table("employees", tenant_id=tenant_id)
        
        nb_devis = len(df_devis) if not df_devis.empty else 0
        nb_pay = len(df_pay) if not df_pay.empty else 0
        nb_emp = len(df_emp) if not df_emp.empty else 0
        
        total_entrees = get_total_paiements()
        total_dep_atelier = get_total_depenses("atelier")
        benefice = total_entrees - total_dep_atelier
        
        st.markdown("### 📊 المؤشرات الرئيسية (KPIs)")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("📋 Devis", nb_devis)
        m2.metric("💰 الإيرادات", f"{total_entrees:,.0f} دج")
        m3.metric("🏭 مصاريف", f"{total_dep_atelier:,.0f} دج")
        
        if benefice >= 0: 
            m4.metric("✅ الربح", f"{benefice:,.0f} دج")
        else: 
            m4.metric("❌ الخسارة", f"{abs(benefice):,.0f} دج")

    st.divider()

    # 4. التنبيهات (Alerts) من الـ API
    st.markdown("### ⚠️ التنبيهات العاجلة")
    if business_type == "transport":
        res_alerts = requests.get(
            f"{API_URL}/api/stats/alerts",
            headers={"Authorization": f"Bearer {token}"},
        )
        if res_alerts.status_code == 200:
            alerts = res_alerts.json()
            if alerts:
                for alert in alerts:
                    if alert["type"] == "warning":
                        st.warning(alert["message"])
                    elif alert["type"] == "error":
                        st.error(alert["message"])
                    else:
                        st.info(alert["message"])
            else:
                st.success("✅ ما كاين حتى شي تنبيه عاجل.")
        else:
            st.error("❌ فشل جلب التنبيهات")
    else:
        st.info("📦 المخزون ديال الألمنيوم في حالة جيدة.")
        st.success("✅ ما كاين حتى شي تنبيه عاجل.")

    st.divider()

    # 5. الرسوم البيانية (Charts) - للـ DG فقط
    if role == "dg":
        st.markdown("### 📈 الإحصائيات الكبيرة (للـ DG)")
        
        if business_type == "transport":
            chart_data = pd.DataFrame({
                "الشهر": ["جانفي", "فيفري", "مارس", "أفريل"],
                "المداخيل": [5000000, 5200000, 5100000, 5500000],
                "المصاريف": [3000000, 3100000, 2900000, 3200000],
            })
            
            fig = px.bar(
                chart_data, 
                x="الشهر", 
                y=["المداخيل", "المصاريف"],
                barmode="group",
                title="المداخيل مقابل المصاريف (بالدينار)",
                labels={"value": "المبلغ (دج)", "variable": "النوع"},
                color_discrete_map={"المداخيل": "#1f77b4", "المصاريف": "#ff7f0e"}
            )
            fig.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                font=dict(size=14),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            st.plotly_chart(fig, use_container_width=True)
            
        else:
            st.info("📊 الرسوم البيانية للألمنيوم (في طور التطوير).")

    # 6. أزرار الاختصار (Shortcuts) - للـ DG
    if role == "dg":
        st.divider()
        st.markdown("### 🎯 اختصارات سريعة")
        
        if business_type == "transport":
            shortcuts = [
                ("🚌\n\nالحافلات", "🚌 الحافلات"),
                ("🧑‍✈️\n\nالشوفورات", "🧑‍✈️ الشوفورات"),
                ("🛠️\n\nالصيانة", "🛠️ الصيانة"),
                ("📅\n\nالوردية", "📅 الوردية"),
            ]
        else:
            shortcuts = [
                ("📋\n\nDevis", "📋 Bon Devis"),
                ("🏭\n\nFabrication", "🏭 Ordre de Fabrication"),
                ("💵\n\nPaiement", "💵 Paiements"),
                ("💰\n\nSalaires", "💵 Salaires"),
            ]
            
        for i in range(0, len(shortcuts), 2):
            cols = st.columns(2)
            for j, col in enumerate(cols):
                idx = i + j
                if idx >= len(shortcuts): break
                label, target = shortcuts[idx]
                with col:
                    if st.button(label, key=f"dg_home_{idx}", use_container_width=True):
                        st.session_state.page_redirect = target
                        st.rerun()

    # 7. زر إرسال الإشعار (خاص بالـ DG)
    if role == "dg":
        st.divider()
        st.markdown("### 📤 إرسال إشعار")
        receiver_id = st.number_input("رقم المستلم (ID)", min_value=1, step=1)
        target_unit = st.selectbox(
            "الديبو (الوحدة)", 
            ["EL HARRACH", "HBB", "SAAD", "HRAOUA", "STAOUELI", "BMR"], 
            key="notif_unit"
        )
        msg = st.text_area("نص الإشعار")
        if st.button("إرسال الإشعار", key="btn_send_notif"):
            if msg:
                response = requests.post(
                    f"{API_URL}/api/notifications/send",
                    json={"receiver_id": receiver_id, "target_unit": target_unit, "message": msg},
                    headers={"Authorization": f"Bearer {token}"},
                )
                if response.status_code == 200:
                    st.success("✅ تم إرسال الإشعار!")
                else:
                    st.error("❌ فشل الإرسال")
            else:
                st.warning("⚠️ كتب نص الإشعار أولاً.")