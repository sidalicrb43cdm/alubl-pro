"""AluBL Pro — Salaires Page."""
import streamlit as st
from decimal import Decimal
from config import COMPANY, CURRENCY
from modules.db import load_table, add_salaire, get_total_salaires, get_attendance_mois
from .helpers import d, round2, today_str

def render_salaires():
    st.subheader("💵 Salaires — إدارة الأجور")
    with st.form(key="form_salaires", clear_on_submit=True):
        c1, c2 = st.columns([1, 1], gap="large")
        with c1:
            st.markdown("### ➕ تسجيل أجر جديد")
            tenant_id = st.session_state.get("tenant_id", 11)
            df_emp_sal = load_table("employees", tenant_id=tenant_id)
            if not df_emp_sal.empty:
                df_emp_sal = df_emp_sal[df_emp_sal["active"] == True]
            if df_emp_sal.empty:
                st.warning("⚠️ أضف موظف أول في صفحة Employés")
            else:
                emp_names_sal = df_emp_sal["name"].tolist()
                sal_emp = st.selectbox("الموظف *", emp_names_sal, key="sal_emp2")
                emp_row = df_emp_sal[df_emp_sal["name"] == sal_emp]
                salaire_base_defaut = float(emp_row.iloc[0]["salaire"]) if not emp_row.empty else 0.0
                sal_mois = st.text_input("الشهر (YYYY-MM)", value=today_str()[:7], key=f"sal_mois_{sal_emp}")
                sal_base = st.number_input("الأجر الأساسي (دج)", 0.0, value=salaire_base_defaut, step=1000.0, key=f"sal_base_{sal_emp}")
                c_h1, c_h2 = st.columns(2)
                with c_h1:
                    sal_heures = st.number_input("الساعات الزيادة", 0.0, value=0.0, step=1.0, key=f"sal_heures_{sal_emp}")
                with c_h2:
                    sal_taux = st.number_input("أجر الساعة (دج)", 0.0, value=500.0, step=50.0, key=f"sal_taux_{sal_emp}")
                sal_statut = st.selectbox("الحالة", ["payé", "pending"], key=f"sal_statut_{sal_emp}")
                sal_notes = st.text_input("ملاحظات", key=f"sal_notes_{sal_emp}")
                submitted = st.form_submit_button("💵 تسجيل الأجر", type="primary", use_container_width=True)
                if submitted:
                    att_data = get_attendance_mois(sal_emp, sal_mois)
                    nb_present = att_data["present"]
                    base_dec = d(sal_base)
                    jour_round = round2(base_dec / Decimal(30))
                    selon_jours = round2(jour_round * d(nb_present))
                    heures_montant = round2(d(sal_heures) * d(sal_taux))
                    total_round = round2(selon_jours + heures_montant)
                    if total_round > 0:
                        add_salaire(sal_emp, sal_mois, float(total_round), sal_statut, sal_notes, salaire_base=float(sal_base), heures_sup=float(sal_heures), taux_horaire=float(sal_taux))
                        st.success(f"✅ تم تسجيل أجر {sal_emp} — {total_round:,.2f} دج"); st.rerun()
                    else: st.warning("⚠️ المبلغ > 0")
        with c2:
            st.subheader("📊 كل الأجور")
            tenant_id = st.session_state.get("tenant_id", 11)
            df_sal = load_table("salaires", tenant_id=tenant_id)
            if df_sal.empty: st.info("لا يوجد أجور مسجلة")
            else:
                total_sal = get_total_salaires()
                nb_sal = len(df_sal)
                m1, m2 = st.columns(2)
                m1.metric("عدد الأجور", nb_sal)
                m2.metric("مجموع الأجور", f"{total_sal:,.2f} {CURRENCY}")
                st.dataframe(df_sal, use_container_width=True, hide_index=True)