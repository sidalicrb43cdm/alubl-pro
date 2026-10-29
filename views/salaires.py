"""AluBL Pro — Salaires Page (Service Paie via API)."""
import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv
from decimal import Decimal, ROUND_HALF_UP

from config import CURRENCY

load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def d(val) -> Decimal:
    if val is None:
        return Decimal("0")
    return Decimal(str(val))

def round2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def render_salaires():
    st.subheader("💵 Salaires — إدارة الأجور (Service Paie)")
    token = st.session_state.get("token")
    role = st.session_state.get("role", "owner")
    
    # 1. جلب الموظفين
    res_emp = requests.get(
        f"{API_URL}/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
    )
    if res_emp.status_code != 200:
        st.error("❌ فشل جلب الموظفين")
        return
    
    employees = res_emp.json()
    if not employees:
        st.warning("⚠️ أضف موظف أول في صفحة Employés")
        return
    
    emp_names = [e["name"] for e in employees]
    
    # 2. نموذج إضافة راتب
    with st.form("salaire_form", clear_on_submit=True):
        st.markdown("### ➕ تسجيل أجر جديد")
        
        c1, c2 = st.columns(2)
        with c1:
            sal_emp = st.selectbox("الموظف *", emp_names)
            sal_mois = st.text_input("الشهر (YYYY-MM)", value="2026-10")
            sal_base = st.number_input("الأجر الأساسي (دج)", min_value=0.0, step=1000.0)
        with c2:
            sal_heures = st.number_input("الساعات الزيادة", min_value=0.0, step=1.0)
            sal_taux = st.number_input("أجر الساعة (دج)", min_value=0.0, value=500.0, step=50.0)
            sal_statut = st.selectbox("الحالة", ["payé", "pending"])
        
        sal_notes = st.text_input("ملاحظات")
        
        submitted = st.form_submit_button("💵 تسجيل الأجر", type="primary", use_container_width=True)
        
        if submitted:
            if not sal_emp or not sal_mois:
                st.error("❌ عمّر اسم الموظف والشهر")
            else:
                base_dec = d(sal_base)
                heures_dec = d(sal_heures)
                taux_dec = d(sal_taux)
                
                heures_montant = round2(heures_dec * taux_dec)
                total = round2(base_dec + heures_montant)
                
                if total <= 0:
                    st.warning("⚠️ المبلغ الإجمالي خاصو يكون أكبر من 0")
                else:
                    payload = {
                        "employee_name": sal_emp,
                        "mois": sal_mois,
                        "salaire_base": str(sal_base),
                        "heures_sup": str(sal_heures),
                        "taux_horaire": str(sal_taux),
                        "montant": str(total),
                        "statut": sal_statut,
                        "notes": sal_notes,
                    }
                    
                    res = requests.post(
                        f"{API_URL}/api/salaires/",
                        json=payload,
                        headers={"Authorization": f"Bearer {token}"},
                    )
                    if res.status_code == 200:
                        st.success(f"✅ تم تسجيل أجر {sal_emp} — {total:,.2f} {CURRENCY}")
                        st.rerun()
                    else:
                        st.error("❌ فشل التسجيل")
    
    st.divider()
    
    # 3. عرض الأجور
    st.subheader("📊 كل الأجور")
    res_sal = requests.get(
        f"{API_URL}/api/salaires/",
        headers={"Authorization": f"Bearer {token}"},
    )
    if res_sal.status_code == 200:
        salaires = res_sal.json()
        if salaires:
            df = pd.DataFrame(salaires)
            st.dataframe(
                df[["id", "employee_name", "mois", "montant", "statut"]],
                use_container_width=True,
                hide_index=True
            )
            
            # 👇 زر المصادقة للـ DFC
            if role == "dfc":
                st.divider()
                st.markdown("### ✅ مصادقة الرواتب")
                salaire_id = st.number_input("رقم الراتب للمصادقة", min_value=1)
                if st.button("مصادقة"):
                    res_val = requests.put(
                        f"{API_URL}/api/salaires/{salaire_id}/validate",
                        headers={"Authorization": f"Bearer {token}"},
                    )
                    if res_val.status_code == 200:
                        st.success("✅ تمت المصادقة!")
                        st.rerun()
                    else:
                        st.error("❌ فشل المصادقة")
        else:
            st.info("لا يوجد أجور مسجلة")
    else:
        st.error("❌ فشل جلب الأجور")