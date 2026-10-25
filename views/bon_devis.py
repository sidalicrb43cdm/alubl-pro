"""AluBL Pro — Bon Devis Page."""
import streamlit as st
from decimal import Decimal
from modules.bons import make_bon_devis
from modules.calcul import calc_quantities
from config import COMPANY, CURRENCY 
from modules.db import load_table
from modules.whatsapp import whatsapp_link
from config import SYSTEMS, calc_det
from .helpers import d, round2, escape, today_str, safe_insert

def render_bon_devis():
    st.subheader("📋 Bon Devis — للزبون")
    
    # ═══ 1. المعلومات الأساسية ═══
    name = st.text_input("اسم العميل *", key="d_name")
    phone = st.text_input("رقم الهاتف", key="d_phone")
    address = st.text_input("العنوان", key="d_addr")
    
    st.divider()
    st.markdown("### 🔧 النظام والنوع")
    
    # ═══ 2. النظام والنوع ═══
    system_name_d = st.selectbox("النظام", list(SYSTEMS.keys()), key="d_system")
    
    system_d = SYSTEMS[system_name_d]
    types_list_d = system_d["types_func"]()
    type_names_d = [f"{nom}" for code, nom in types_list_d]
    
    # ✅ الحل: key تاع النوع كيتبدل مع النظام
    # كي تبدل النظام، key كيتبدل، و Streamlit كيعاود يخلق selectbox جديد، فالنوع كيولي فارغ
    type_key = f"d_kind_{system_name_d}"
    type_idx_d = st.selectbox("النوع", range(len(type_names_d)), format_func=lambda i: type_names_d[i], key=type_key)
    type_code_d, type_nom_d = types_list_d[type_idx_d]
    
    # ═══ 3. الأبعاد ═══
    st.divider()
    cw, ch = st.columns(2)
    with cw: w_cm = st.number_input("العرض (سم)", 0.0, value=130.0, step=1.0, key="d_w")
    with ch: h_cm = st.number_input("الارتفاع (سم)", 0.0, value=209.0, step=1.0, key="d_h")
    L_mm = w_cm * 10; H_mm = h_cm * 10
    
    # ═══ 4. الأسعار ═══
    st.divider()
    st.markdown("### 💰 الأسعار")
    ca, cb, cc = st.columns(3)
    with ca: p_alu = st.number_input("الألومنيوم (دج/م)", 0.0, value=1200.0, step=50.0, key="d_pa")
    with cb: p_vit = st.number_input("الفتراغ (دج/م²)", 0.0, value=0.0, step=50.0, key="d_pv")
    with cc: p_vol = st.number_input("الڤولي (دج/م²)", 0.0, value=0.0, step=50.0, key="d_po")
    with_volet = st.checkbox("🪟 إضافة ڤولي (Volet)", value=False, key="d_with_volet")
    qty = st.number_input("الكمية", 1, value=1, key="d_q")
    disc = st.number_input("الخصم (%)", 0.0, 100.0, 0.0, 1.0, key="d_disc")
    
    # ═══ 5. زر الحفظ ═══
    submitted = st.button("✅ حفظ + توليد Bon Devis", type="primary", use_container_width=True)
    
    if submitted:
        if not name.strip():
            st.warning("⚠️ اسم العميل مطلوب")
        elif w_cm <= 0 or h_cm <= 0:
            st.warning("⚠️ الأبعاد > 0")
        else:
            det = calc_det(system_name_d, L_mm, H_mm, "interieur", type_code_d)
            quantities = calc_quantities(det, L_mm, H_mm)
            metre_lineaire = d(quantities["metre_lineaire"])
            metre_carre = d(quantities["metre_carre_vitrage"])
            p_alu_dec = d(p_alu); p_vit_dec = d(p_vit); p_vol_dec = d(p_vol)
            qty_dec = d(qty); disc_dec = d(disc)
            cost_alu = round2(metre_lineaire * p_alu_dec)
            cost_vit = round2(metre_carre * p_vit_dec)
            if with_volet:
                metre_carre_volet = round2((d(L_mm) * d(H_mm)) / Decimal(1000000))
                cost_vol = round2(metre_carre_volet * p_vol_dec)
            else: 
                metre_carre_volet = Decimal("0.00")
                cost_vol = Decimal("0.00")
            sous_total = round2((cost_alu + cost_vit + cost_vol) * qty_dec)
            disc_montant = round2(sous_total * disc_dec / Decimal(100)) if disc_dec > 0 else Decimal("0.00")
            final_total = sous_total - disc_montant
            ok = safe_insert("devis", {
                "date": today_str(), "customer_name": name.strip(),
                "customer_phone": phone.strip(), "customer_address": address.strip(),
                "material": "Aluminium", "product_type": f"{system_name_d} — {type_code_d}",
                "system_name": system_name_d, "type_code": type_code_d,
                "width_cm": w_cm, "height_cm": h_cm, "qty": qty,
                "price_alu": p_alu, "price_vitrage": p_vit, "price_volet": p_vol,
                "discount": disc, "total": str(final_total), "avance": "0.00", "reste": str(final_total),
            })
            if ok:
                st.success("✅ تم الحفظ!")
                st.rerun()
    
    # ═══ 6. عرض Bons Devis ═══
    with st.expander("📊 Bons Devis"):
        tenant_id = st.session_state.get("tenant_id", 11)
        df = load_table("devis", tenant_id=tenant_id)
        if df.empty: 
            st.info("لا توجد بيانات")
        else:
            st.metric("عدد", len(df))
            st.dataframe(df[["id", "date", "customer_name", "material", "total"]], use_container_width=True, hide_index=True)
            st.divider()
            customers = sorted(df["customer_name"].dropna().astype(str).unique().tolist())
            sel = st.selectbox("اختر الزبون", customers, key="sel_customer_devis")
            rows = df[df["customer_name"].astype(str) == sel]
            if not rows.empty:
                total = sum((d(v) for v in rows["total"]), Decimal("0.00"))
                disc_total = sum((d(v) for v in rows["discount"]), Decimal("0.00"))
                addr = str(rows.iloc[0].get("customer_address", ""))
                ph = str(rows.iloc[0].get("customer_phone", ""))
                img = make_bon_devis(sel, ph, addr, rows.to_dict("records"), float(total), float(disc_total))
                st.image(img, caption="Aperçu Bon Devis", use_container_width=True)
                d1, d2 = st.columns(2)
                with d1: 
                    st.download_button("🖼️ تحميل PNG", img, f"devis_{sel}.png", "image/png", use_container_width=True)
                with d2:
                    msg = f"Bonjour {sel},\n\nTotal : {total:,.2f} {CURRENCY}"
                    link = whatsapp_link(ph, msg)
                    if link: 
                        st.markdown(f'<a class="action-link" href="{escape(link)}" target="_blank" rel="noopener">📱 WhatsApp</a>', unsafe_allow_html=True)
                    else: 
                        st.warning("⚠️ رقم غير صالح")