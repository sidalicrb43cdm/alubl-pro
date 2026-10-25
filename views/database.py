"""AluBL Pro — Database Page."""
import streamlit as st
from modules.db import load_table, delete_by_id
from .helpers import d

def render_database():
    st.subheader("📊 إدارة قاعدة البيانات")
    
    tab_names = ["Devis", "Employees", "Paiements", "Depenses", "Salaires"]
    tbl_map = {
        "Devis": "devis", 
        "Employees": "employees", 
        "Paiements": "paiements", 
        "Depenses": "depenses", 
        "Salaires": "salaires"
    }
    
    tabs = st.tabs(tab_names)
    for tab, name in zip(tabs, tab_names):
        with tab:
            tenant_id = st.session_state.get("tenant_id", 11)
            df = load_table(tbl_map[name], tenant_id=tenant_id)
            if df.empty: 
                st.info(f"{name} فارغ")
            else:
                st.metric("عدد السجلات", len(df))
                st.dataframe(df, use_container_width=True, hide_index=True)
                
                del_id = st.number_input(
                    f"رقم الحذف في {name}", 
                    0, 
                    value=0, 
                    step=1, 
                    key=f"del_{name}"
                )
                if st.button(f"🗑️ حذف من {name}", key=f"btn_{name}") and del_id > 0:
                    delete_by_id(tbl_map[name], int(del_id))
                    st.success(f"✅ حذف #{del_id}")
                    st.rerun()