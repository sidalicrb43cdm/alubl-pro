"""AluBL Pro — Employés Page."""
import streamlit as st
from modules.db import load_table, add_attendance
from .helpers import escape, today_str, safe_insert

def render_employes():
    st.subheader("👥 Employés — إدارة الموظفين")
    
    with st.form(key="form_employes", clear_on_submit=True):
        c1, c2 = st.columns([1, 1], gap="large")
        with c1:
            st.markdown("### ➕ إضافة موظف جديد")
            en = st.text_input("الاسم *", key="emp_n")
            ep = st.text_input("الهاتف", key="emp_p")
            er = st.text_input("الدور (Role)", key="emp_r")
            es = st.number_input("الأجر الشهري (دج)", 0.0, value=0.0, step=1000.0, key="emp_s")
            ed = st.text_input("تاريخ التوظيف", value=today_str(), key="emp_d")
            submitted = st.form_submit_button("➕ أضف موظف", type="primary", use_container_width=True)
            if submitted:
                if en.strip():
                    # ✅ هنا التعديل: active = True
                    ok = safe_insert("employees", {
                        "name": en.strip(), 
                        "phone": ep.strip(), 
                        "role": er.strip(), 
                        "salaire": es, 
                        "date_embauche": ed, 
                        "active": True
                    })
                    if ok: 
                        st.success(f"✅ تم إضافة {en.strip()}")
                        st.rerun()
                else: 
                    st.warning("⚠️ الاسم مطلوب")
        with c2:
            st.subheader("📊 قائمة الموظفين")
            tenant_id = st.session_state.get("tenant_id", 11)
            df_emp = load_table("employees", tenant_id=tenant_id)
            if df_emp.empty: 
                st.info("لا يوجد موظفين")
            else:
                st.metric("عدد الموظفين", len(df_emp))
                st.dataframe(df_emp, use_container_width=True, hide_index=True)
    
    st.divider()
    st.markdown("### 📅 تسجيل الحضور اليومي")
    st.caption(f"📅 اليوم: {today_str()}")
    tenant_id = st.session_state.get("tenant_id", 11)
    df_emp2 = load_table("employees", tenant_id=tenant_id)
    
    if not df_emp2.empty: 
        df_emp2 = df_emp2[df_emp2["active"] == True]
    
    if df_emp2.empty: 
        st.info("أضف موظف الأول")
    else:
        for _, row in df_emp2.iterrows():
            emp_name = row["name"]
            emp_role = row.get("role", "")
            st.markdown(f"#### 👤 {escape(emp_name)} ({escape(emp_role)})")
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("✅ جاء", key=f"att_present_{emp_name}", use_container_width=True):
                    add_attendance(emp_name, "present")
                    st.success(f"✅ {emp_name} — جاء")
                    st.rerun()
            with col2:
                if st.button("❌ غاب", key=f"att_absent_{emp_name}", use_container_width=True):
                    add_attendance(emp_name, "absent")
                    st.warning(f"❌ {emp_name} — غاب")
                    st.rerun()
            with col3:
                if st.button("🏖️ عطلة", key=f"att_conge_{emp_name}", use_container_width=True):
                    add_attendance(emp_name, "conge")
                    st.info(f"🏖️ {emp_name} — عطلة")
                    st.rerun()
            st.divider()
    
    st.markdown("### 📊 جدول الحضور")
    df_att = load_table("attendance", tenant_id=tenant_id)
    if df_att.empty: 
        st.info("لا يوجد حضور مسجل")
    else: 
        st.dataframe(df_att, use_container_width=True, hide_index=True)