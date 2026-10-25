"""AluBL Pro — Bon Achat Page."""
import streamlit as st
from decimal import Decimal
from modules.bons import make_bon_achat
from config import COMPANY, CURRENCY
from modules.db import upsert_stock
from .helpers import d, escape, today_str, safe_insert

def render_bon_achat():
    st.subheader("🛒 Bon Achat — شراء السلعة")
    
    # ⚠️ هنا الفورم، بلا download_button (باش ما يطيحش)
    with st.form(key="form_achat", clear_on_submit=False):
        c1, c2 = st.columns([1, 1], gap="large")
        with c1:
            supplier = st.text_input("اسم المورّد *", key="a_sup")
            sup_phone = st.text_input("هاتف المورّد", key="a_sp")
            inv_no = st.text_input("رقم الفاتورة", key="a_inv")
            st.divider()
            st.write("**➕ أضف سلعة:**")
            if "achat_items" not in st.session_state:
                st.session_state.achat_items = []
            i1, i2, i3, i4, i5 = st.columns([3, 2, 2, 2, 2])
            with i1: item = st.text_input("السلعة", key="a_item")
            with i2: unit = st.selectbox("الوحدة", ["بارة", "متر", "م²", "قطعة", "علبة"], key="a_unit")
            with i3: qty = st.number_input("الكمية", 0.0, value=1.0, step=1.0, key="a_qty")
            with i4: pb = st.number_input("سعر الشراء", 0.0, value=0.0, step=50.0, key="a_pb")
            with i5: ps = st.number_input("سعر البيع", 0.0, value=0.0, step=50.0, key="a_ps")
            
            add_item = st.form_submit_button("➕ أضف للقائمة")
            if add_item and item.strip():
                st.session_state.achat_items.append({"item": item.strip(), "unit": unit, "qty": qty, "price_buy": pb, "price_sell": ps})
                st.rerun()
            
            if st.session_state.achat_items:
                for idx, it in enumerate(st.session_state.achat_items):
                    st.write(f"{idx + 1}. {it['item']} — {it['qty']} {it['unit']}")
                if st.form_submit_button("🗑️ مسح الكل"):
                    st.session_state.achat_items = []
                    st.rerun()
        with c2:
            st.subheader("📊 المعاينة")
            if st.session_state.get("achat_items"):
                items = st.session_state.achat_items
                tb = sum(it["qty"] * it["price_buy"] for it in items)
                ts = sum(it["qty"] * it["price_sell"] for it in items)
                m1, m2, m3 = st.columns(3)
                m1.metric("الشراء", f"{tb:,.2f} {CURRENCY}")
                m2.metric("البيع", f"{ts:,.2f} {CURRENCY}")
                m3.metric("الربح", f"{ts - tb:,.2f} {CURRENCY}")
                
                save_achat = st.form_submit_button("✅ حفظ + توليد Bon Achat", type="primary", use_container_width=True)
                if save_achat:
                    if supplier.strip():
                        for it in items:
                            tb_dec = d(it["qty"]) * d(it["price_buy"])
                            ts_dec = d(it["qty"]) * d(it["price_sell"])
                            safe_insert("achats", {
                                "date": today_str(), "supplier": supplier.strip(),
                                "supplier_phone": sup_phone.strip(), "invoice_no": inv_no.strip(),
                                "item": it["item"], "unit": it["unit"], "qty": it["qty"],
                                "price_buy": it["price_buy"], "price_sell": it["price_sell"],
                                "total_buy": str(tb_dec), "total_sell": str(ts_dec), "profit": str(ts_dec - tb_dec),
                            })
                            upsert_stock(it["item"], it["unit"], it["qty"], it["price_buy"], it["price_sell"])
                        
                        img = make_bon_achat(supplier, sup_phone, inv_no, items)
                        st.session_state["achat_img"] = img
                        st.session_state["achat_supplier"] = supplier
                        st.success("✅ تم الحفظ")
                        st.session_state.achat_items = []
                        st.rerun()
                    else:
                        st.warning("⚠️ اسم المورّد مطلوب")
    
    # ⚠️ زر التحميل برا الفورم (باش ما يطيحش)
    if "achat_img" in st.session_state:
        st.divider()
        st.image(st.session_state["achat_img"], use_container_width=True)
        st.download_button(
            "🖼️ تحميل PNG",
            st.session_state["achat_img"],
            f"achat_{st.session_state['achat_supplier']}.png",
            "image/png",
            use_container_width=True
        )