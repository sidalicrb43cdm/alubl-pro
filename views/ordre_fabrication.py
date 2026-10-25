"""AluBL Pro — Ordre de Fabrication Page."""
import streamlit as st
from modules.bons import make_ordre_fabrication
from modules.schema import render_schema_png
from modules.db import load_table
from config import SYSTEMS, calc_det
from .helpers import escape, today_str, safe_insert

def render_ordre_fabrication():
    st.subheader("🏭 Ordre de Fabrication — للورشة")
    
    # ═══ 1. الموظف ═══
    tenant_id = st.session_state.get("tenant_id", 11)
    emp_df = load_table("employees", tenant_id=tenant_id)
    if not emp_df.empty: 
        emp_df = emp_df[emp_df["active"] == True]
    emp_names = emp_df["name"].tolist() if not emp_df.empty else []
    
    if emp_names: 
        employee = st.selectbox("الموظف", emp_names, key="of_emp")
    else: 
        employee = st.text_input("اسم الموظف", placeholder="مثلاً: أحمد", key="of_emp_manual")
    
    # ═══ 2. النظام والنوع ═══
    system_name_of = st.selectbox("🔧 النظام", list(SYSTEMS.keys()), key="of_system")
    system_of = SYSTEMS[system_name_of]
    types_list_of = system_of["types_func"]()
    type_names_of = [f"{nom}" for code, nom in types_list_of]
    
    # ✅ الحل: key تاع النوع كيتبدل مع النظام
    type_key_of = f"of_kind_{system_name_of}"
    type_idx_of = st.selectbox("النوع", range(len(type_names_of)), format_func=lambda i: type_names_of[i], key=type_key_of)
    type_code_of, type_nom_of = types_list_of[type_idx_of]
    
    # ═══ 3. الأبعاد ═══
    L = st.number_input("العرض L (مم)", 500.0, 6000.0, 1400.0, 10.0, key="of_L")
    H = st.number_input("الارتفاع H (مم)", 500.0, 3500.0, 2150.0, 10.0, key="of_H")
    opening = st.radio("اتجاه الفتح", ["interieur", "exterieur"], format_func=lambda x: "🡒 للداخل" if x == "interieur" else "🡐 للخارج", horizontal=True, key="of_op")
    notes = st.text_area("📝 ملاحظات", key="of_notes")
    
    # ═══ 4. زر التوليد (برا الفورم) ═══
    submitted = st.button("🏭 توليد Ordre de Fabrication", type="primary", use_container_width=True)
    
    if submitted:
        det = calc_det(system_name_of, L, H, opening, type_code_of)
        schema_png = render_schema_png(L, H, opening, type_code=type_code_of, system_name=system_name_of)
        img = make_ordre_fabrication(employee, type_nom_of, L, H, det, notes, schema_png)
        safe_insert("travail", {
            "devis_id": None, "employee": employee, "product_type": f"{system_name_of} — {type_nom_of}",
            "L_mm": L, "H_mm": H, "details": str(det), "accessories": str(det.get("accessories", [])),
            "notes": notes, "date": today_str(),
        })
        st.session_state["ordre_img"] = img
        st.session_state["ordre_emp_name"] = employee
        st.success(f"✅ تم التوليد — {system_name_of} — {type_nom_of}")
    
    # ═══ 5. عرض الرسم ═══
    st.subheader("🎨 الرسم 2D")
    schema_png_preview = render_schema_png(L, H, opening, type_code=type_code_of, system_name=system_name_of)
    st.image(schema_png_preview, caption="Aperçu Schema 2D", use_container_width=True)
    
    if "ordre_img" in st.session_state:
        st.divider()
        st.image(st.session_state["ordre_img"], caption="Aperçu Ordre de Fabrication", use_container_width=True)
        st.download_button(
            "🖼️ تحميل PNG", 
            st.session_state["ordre_img"], 
            f"ordre_{st.session_state['ordre_emp_name']}.png", 
            "image/png", 
            use_container_width=True
        )