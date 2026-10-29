"""AluBL Pro — Maintenance Page (Streamlit Frontend)."""
import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def render_maintenance():
    st.subheader("🛠️ تسيير الصيانة")
    token = st.session_state.get("token")
    headers = {"Authorization": f"Bearer {token}"}
    
    # جلب الحافلات
    res_v = requests.get(f"{API_URL}/api/vehicles/", headers=headers)
    vehicles = res_v.json() if res_v.status_code == 200 else []
    
    if not vehicles:
        st.warning("⚠️ أضف حافلة أولاً")
    else:
        vehicle_options = {f"{v['plate_number']} (ID: {v['id']})": v['id'] for v in vehicles}
        
        with st.form("add_maintenance_form"):
            st.markdown("### ➕ تسجيل صيانة جديدة")
            selected_vehicle = st.selectbox("الحافلة", list(vehicle_options.keys()))
            
            problem = st.text_input("علاش راهي معطلة؟ (المشكل)")
            part_replaced = st.text_input("واش تبدلت شي قطعة؟")
            cost = st.number_input("التكلفة (دج) - اختياري", min_value=0.0, step=100.0)
            
            status_ar = st.selectbox("الحالة", ["⏳ في الانتظار", "🛠️ قيد الإصلاح", "✅ تم الإصلاح"])
            status_map = {"⏳ في الانتظار": "pending", "🛠️ قيد الإصلاح": "in_progress", "✅ تم الإصلاح": "done"}
            
            submit = st.form_submit_button("حفظ")
            
            if submit:
                vid = vehicle_options[selected_vehicle]
                res = requests.post(
                    f"{API_URL}/api/maintenance/",
                    json={
                        "vehicle_id": vid, 
                        "status": status_map[status_ar], 
                        "problem": problem, 
                        "part_replaced": part_replaced,
                        "cost": cost
                    },
                    headers=headers,
                )
                if res.status_code == 200:
                    st.success("✅ تم تسجيل طلب الصيانة! في انتظار مصادقة المالية.")
                    st.rerun()
                else:
                    st.error(f"❌ فشل: {res.text}")
    
    st.divider()
    
    # لائحة الصيانات
    st.markdown("### 📋 لائحة الصيانات")
    res_m = requests.get(f"{API_URL}/api/maintenance/", headers=headers)
    if res_m.status_code == 200:
        maintenances = res_m.json()
        if maintenances:
            df = pd.DataFrame(maintenances)
            df["status"] = df["status"].map({"pending": "⏳ في الانتظار", "in_progress": "🛠️ قيد الإصلاح", "done": "✅ تم الإصلاح"}).fillna(df["status"])
            
            st.dataframe(
                df[["id", "plate_number", "status", "problem", "part_replaced", "cost", "created_at"]], 
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("ما كاين حتى شي صيانة.")
    else:
        st.error("❌ فشل جلب الصيانات")