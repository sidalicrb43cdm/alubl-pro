"""AluBL Pro — Dépenses Page (DFC & DG Workflow + Archive)."""
import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def render_depenses():
    st.subheader("📉 Dépenses — تسيير المصاريف والمصادقة")
    token = st.session_state.get("token")
    headers = {"Authorization": f"Bearer {token}"}
    role = st.session_state.get("role", "")
    
    # 5 تابات
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 كل المصاريف", 
        "⏳ انتظار المالية (DFC)", 
        "👑 مصادقة المدير (DG)", 
        "📁 الأرشيف (المكتملة)",
        "➕ تسجيل يدوي"
    ])

    # ==========================================
    # TAB 1: كل المصاريف
    # ==========================================
    with tab1:
        try:
            r = requests.get(f"{API_URL}/api/depenses/", headers=headers, timeout=10)
            if r.status_code == 200 and r.json():
                df = pd.DataFrame(r.json())
                st.dataframe(df, use_container_width=True, hide_index=True)
                total = df["montant"].sum()
                st.metric("📊 مجموع المصاريف", f"{total:,.2f} DZD")
            else:
                st.info("لا توجد مصاريف مسجلة.")
        except Exception as e:
            st.error(f"خطأ فـ جلب المصاريف: {e}")

    # ==========================================
    # TAB 2: انتظار المالية (DFC)
    # ==========================================
    with tab2:
        st.markdown("### 🛠️ صيانات في انتظار مصادقة المالية")
        try:
            r = requests.get(f"{API_URL}/api/maintenance/", headers=headers, timeout=10)
            if r.status_code == 200:
                maints = r.json()
                # الـ DFC كيشوف غير اللي مازال ما حطلهمش ثمن
                pending_dfc = [m for m in maints if m.get("cost", 0) == 0]
                
                if pending_dfc:
                    df_p = pd.DataFrame(pending_dfc)
                    st.dataframe(
                        df_p[["id", "plate_number", "problem", "part_replaced", "created_at"]],
                        use_container_width=True, hide_index=True
                    )
                    
                    st.divider()
                    st.markdown("### 💰 تحديد الثمن والمصادقة")
                    with st.form("validate_form"):
                        selected_id = st.selectbox(
                            "اختر الصيانة", 
                            options=[m["id"] for m in pending_dfc],
                            format_func=lambda x: next(f"#{x} - {m['problem']}" for m in pending_dfc if m["id"] == x)
                        )
                        val_cost = st.number_input("التكلفة الحقيقية (DZD)", min_value=0.0, step=100.0)
                        
                        if st.form_submit_button("✅ مصادقة وتسجيل المصروف"):
                            if val_cost <= 0:
                                st.warning("⚠️ التكلفة خاصها تكون أكبر من 0")
                            else:
                                res = requests.put(
                                    f"{API_URL}/api/maintenance/{selected_id}/validate",
                                    json={"cost": val_cost},
                                    headers=headers
                                )
                                if res.status_code == 200:
                                    st.success("✅ تمت المصادقة! الصيانة تحولت للمدير العام.")
                                    st.rerun()
                                else:
                                    st.error(f"❌ فشل: {res.text}")
                else:
                    st.success("✅ ما كاين حتى صيانة في انتظار المالية.")
            else:
                st.error(f"فشل جلب الصيانات: {r.status_code}")
        except Exception as e:
            st.error(f"خطأ: {e}")

    # ==========================================
    # TAB 3: مصادقة المدير (DG)
    # ==========================================
    with tab3:
        st.markdown("### 👑 صيانات في انتظار المصادقة النهائية")
        try:
            r = requests.get(f"{API_URL}/api/maintenance/", headers=headers, timeout=10)
            if r.status_code == 200:
                maints = r.json()
                # الـ DG كيشوف غير اللي الـ DFC صادق عليهم (cost > 0) ومازال ما تسدت (status != done)
                ready_for_dg = [m for m in maints if m.get("cost", 0) > 0 and m.get("status") != "done"]
                
                if ready_for_dg:
                    df_dg = pd.DataFrame(ready_for_dg)
                    st.dataframe(
                        df_dg[["id", "plate_number", "problem", "cost", "created_at"]],
                        use_container_width=True, hide_index=True
                    )
                    
                    st.divider()
                    with st.form("dg_validate_form"):
                        selected_dg_id = st.selectbox(
                            "اختر الصيانة للمصادقة النهائية", 
                            options=[m["id"] for m in ready_for_dg],
                            format_func=lambda x: next(f"#{x} - {m['problem']} (التكلفة: {m['cost']} DZD)" for m in ready_for_dg if m["id"] == x)
                        )
                        
                        if st.form_submit_button("✅ مصادقة نهائية (DG)"):
                            res = requests.put(
                                f"{API_URL}/api/maintenance/{selected_dg_id}/close",
                                headers=headers
                            )
                            if res.status_code == 200:
                                st.success("✅ تمت المصادقة النهائية! الصيانة تحولت للأرشيف.")
                                st.rerun()
                            else:
                                st.error(f"❌ فشل: {res.text}")
                else:
                    st.info("ما كاين حتى صيانة في انتظار مصادقة المدير العام.")
        except Exception as e:
            st.error(f"خطأ: {e}")

    # ==========================================
    # TAB 4: الأرشيف (المكتملة)
    # ==========================================
    with tab4:
        st.markdown("### 📁 صيانات مكتملة ومصادق عليها نهائياً")
        try:
            r = requests.get(f"{API_URL}/api/maintenance/", headers=headers, timeout=10)
            if r.status_code == 200:
                maints = r.json()
                # الأرشيف: اللي الـ DG صادق عليهم (status == done)
                archived = [m for m in maints if m.get("status") == "done"]
                
                if archived:
                    df_arch = pd.DataFrame(archived)
                    st.dataframe(
                        df_arch[["id", "plate_number", "problem", "part_replaced", "cost", "created_at"]],
                        use_container_width=True, hide_index=True
                    )
                    st.success(f"✅ عدد الصيانات المكتملة: {len(archived)}")
                else:
                    st.info("الأرشيف خاوي دوكا.")
        except Exception as e:
            st.error(f"خطأ: {e}")

    # ==========================================
    # TAB 5: تسجيل مصروف يدوي
    # ==========================================
    with tab5:
        with st.form(key="form_depenses", clear_on_submit=True):
            categorie = st.selectbox("الفئة", ["achat", "salaire", "loyer", "electricite", "eau", "transport", "divers"])
            source = st.selectbox("المصدر", ["atelier", "personnel"])
            description = st.text_input("الوصف")
            montant = st.number_input("المبلغ (دج)", 0.0, value=0.0, step=1000.0)
            submitted = st.form_submit_button("📉 تسجيل مصروف", type="primary", use_container_width=True)
            
            if submitted:
                if montant > 0:
                    try:
                        res = requests.post(
                            f"{API_URL}/api/depenses/",
                            json={
                                "categorie": categorie,
                                "source": source,
                                "description": description,
                                "montant": montant,
                                "date": pd.Timestamp.now().strftime("%Y-%m-%d")
                            },
                            headers=headers
                        )
                        if res.status_code in (200, 201):
                            st.success(f"✅ تم تسجيل مصروف {montant:,.2f} دج")
                            st.rerun()
                        else:
                            st.error(f"❌ فشل: {res.text}")
                    except Exception as e:
                        st.error(f"خطأ: {e}")
                else:
                    st.warning("⚠️ المبلغ > 0")