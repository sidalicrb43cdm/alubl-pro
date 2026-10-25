"""AluBL Pro — Paiements Page."""
import streamlit as st
from decimal import Decimal
from config import COMPANY, CURRENCY
from modules.db import load_table, add_paiement, get_conn
from .helpers import d, round2, escape, today_str

def distribuer_paiement_sur_devis(devis_id: int, montant: Decimal) -> Decimal:
    """يوزع الدفعة على Devis محدد فقط."""
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT total, avance FROM devis WHERE id = %s", (devis_id,))
        row = cur.fetchone()
        if not row:
            return montant
        t = d(row["total"])
        av = d(row["avance"])
        a_payer = t - av
        if a_payer <= 0:
            return montant
        pay = min(a_payer, montant)
        new_av = av + pay
        new_reste = a_payer - pay
        cur.execute("UPDATE devis SET avance = %s, reste = %s WHERE id = %s", (str(new_av), str(new_reste), devis_id))
        conn.commit()
        return montant - pay
    finally:
        conn.close()

def render_paiements():
    st.subheader("💵 Paiements — تسجيل الدفع")
    with st.form(key="form_paiements", clear_on_submit=True):
        c1, c2 = st.columns([1, 1], gap="large")
        with c1:
            st.markdown("### 💵 تسجيل دفعة جديدة")
            tenant_id = st.session_state.get("tenant_id", 11)
            df_devis = load_table("devis", tenant_id=tenant_id)
            if df_devis.empty:
                st.info("لا توجد Devis مسجلة")
            else:
                customers = sorted(df_devis["customer_name"].dropna().astype(str).unique().tolist())
                sel_customer = st.selectbox("اختر الزبون", customers, key="p_customer")
                devis_rows = df_devis[df_devis["customer_name"].astype(str) == sel_customer].sort_values("id")
                st.markdown(f"### 📋 Devis تاع {sel_customer}")
                
                # ✅ هنا التعديل: نختار Devis محدد
                devis_options = {f"#{int(row['id'])} — {row['system_name']} — {d(row['total']):,.2f} دج": int(row['id']) for _, row in devis_rows.iterrows()}
                sel_devis_label = st.selectbox("اختر Devis", list(devis_options.keys()), key="p_devis")
                sel_devis_id = devis_options[sel_devis_label]
                
                # نجيبو Devis المختار
                row_sel = devis_rows[devis_rows["id"] == sel_devis_id].iloc[0]
                total_sel = d(row_sel["total"])
                avance_sel = d(row_sel["avance"])
                reste_sel = total_sel - avance_sel
                
                st.info(f"**Devis #{sel_devis_id}** — **المجموع:** {total_sel:,.2f} دج — **المدفوع:** {avance_sel:,.2f} دج — **الباقي:** {reste_sel:,.2f} دج")
                
                st.divider()
                st.markdown("### 💵 تسجيل دفعة جديدة")
                montant = st.number_input("المبلغ (دج)", 0.0, value=float(reste_sel), step=1000.0, key="p_montant")
                type_p = st.selectbox("نوع الدفع", ["avance", "solde", "autre"], key="p_type")
                notes = st.text_input("ملاحظات", key="p_notes")
                submitted = st.form_submit_button("💰 تسجيل الدفع", type="primary", use_container_width=True)
                if submitted:
                    if montant > 0:
                        montant_dec = d(montant)
                        add_paiement(devis_id=sel_devis_id, customer_name=sel_customer, montant=montant, type_p=type_p, notes=notes)
                        credit = distribuer_paiement_sur_devis(sel_devis_id, montant_dec)
                        if credit > 0: 
                            st.warning(f"⚠️ تم تسجيل {montant:,.2f} دج — الرصيد الزائد **{credit:,.2f} دج**")
                        else: 
                            st.success(f"✅ تم تسجيل دفع {montant:,.2f} دج")
                        st.rerun()
                    else: 
                        st.warning("⚠️ المبلغ > 0")
        with c2:
            st.subheader("📊 كل الدفعات")
            tenant_id = st.session_state.get("tenant_id", 11)
            df_pay = load_table("paiements", tenant_id=tenant_id)
            if df_pay.empty: 
                st.info("لا توجد دفعات")
            else:
                st.metric("عدد الدفعات", len(df_pay))
                st.metric("مجموع الدفعات", f"{d(0):,.2f} {CURRENCY}")
                st.dataframe(df_pay, use_container_width=True, hide_index=True)