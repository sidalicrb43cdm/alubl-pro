"""AluBL Pro — DT Panel (Roulement)."""
import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def render_dt_panel():
    st.subheader("🛠️ تسيير الـ Roulement — لوحة التقنية")
    token = st.session_state.get("token")
    headers = {"Authorization": f"Bearer {token}"}

    # ==========================================
    # 1. الفورم الذكي
    # ==========================================
    with st.form("roulement_form", clear_on_submit=True):
        st.markdown("### ➕ تسجيل موظف ووردياته")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            emp_name = st.text_input("الاسم الكامل (NOM)")
            mle = st.text_input("الـ MLE")
        with c2:
            role = st.text_input("الوظيفة (FONCTION)")
            shift = st.selectbox("الوردية الأساسية", ["1", "2", "3", "4", "M"])
        with c3:
            # نختارو الأيام اللي كيخدم فيهم (وأنت تحيد الأيام اللي رابو)
            days_worked = st.multiselect(
                "الأيام اللي كيخدم فيهم", 
                options=list(range(1, 32)),
                default=list(range(1, 31))
            )
            
        if st.form_submit_button("✅ حفظ", type="primary"):
            if emp_name and mle:
                bulk_data = []
                
                # الأيام اللي كيخدم فيهم
                for day in days_worked:
                    bulk_data.append({
                        "employee_name": emp_name,
                        "mle": mle,
                        "role": role,
                        "day": day,
                        "shift": shift
                    })
                
                # الأيام اللي ماشي فيهم (Repos R)
                for day in range(1, 32):
                    if day not in days_worked:
                        bulk_data.append({
                            "employee_name": emp_name,
                            "mle": mle,
                            "role": role,
                            "day": day,
                            "shift": "R"
                        })
                
                res = requests.post(f"{API_URL}/api/attendance/roulement", json=bulk_data, headers=headers)
                
                if res.status_code == 200:
                    st.success(f"✅ تم تسجيل شهر كامل للموظف {emp_name}!")
                    st.rerun()
                else:
                    st.error(f"❌ فشل التسجيل: {res.text}")
            else:
                st.warning("الاسم والـ MLE إجباريين.")

    st.divider()

    # ==========================================
    # 2. الجدول (Roulement)
    # ==========================================
    st.markdown("### 📅 جدول Roulement")
    res = requests.get(f"{API_URL}/api/attendance/roulement", headers=headers)
    
    if res.status_code == 200:
        data = res.json()
        if data:
            df = pd.DataFrame(data)
            
            # نعملو الجدول الدوار (Pivot)
            df_pivot = df.pivot_table(
                index=['mle', 'employee_name', 'role'],
                columns='day',
                values='shift',
                aggfunc='first'
            ).fillna("")
            
            # نرتبو الأيام من 1 لـ 31
            all_days = list(range(1, 32))
            for d in all_days:
                if d not in df_pivot.columns:
                    df_pivot[d] = ""
            df_pivot = df_pivot[all_days]
            
            # صف الأيام (L, M, M...)
            days_fr = ["L", "M", "M", "J", "V", "S", "D"]
            days_row = [days_fr[(d-1) % 7] for d in all_days]
            
            df_pivot.loc[('', 'JOURS', ''), :] = days_row
            
            # نرتبو باش صف الأيام يجي فوق
            new_index = [('', 'JOURS', '')] + [x for x in df_pivot.index if x != ('', 'JOURS', '')]
            df_pivot = df_pivot.loc[new_index]
            
            # 👇 التعديل السحري: نحوولو الحروف باش تبان مزيان ونعرضو الجدول نقي
            # نستعملو st.dataframe مع تحويل القيم لنصوص عادية
            st.dataframe(
                df_pivot.astype(str), 
                use_container_width=True, 
                height=400
            )
        else:
            st.info("الجدول خاوي دوكا. زيد شي وردية من الفورم.")
    else:
        st.error("فشل جلب الجدول من الـ API.")