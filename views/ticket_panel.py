"""AluBL Pro — Ticket Panel (Tickets & Sales - Secure)."""
import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def render_ticket_panel():
    st.subheader("🎫 تسيير التيكيات (Tickets)")
    token = st.session_state.get("token")
    
    # 🛡️ حماية: إلا ما كانش التوكن، ما تقدرش تدخل
    if not token:
        st.error("⛔ غير مصرح لك بالدخول. يرجى تسجيل الدخول.")
        return

    headers = {"Authorization": f"Bearer {token}"}

    tab1, tab2 = st.tabs(["➕ بيع تيكي جديد", "📊 جدول المبيعات"])

    # ==========================================
    # TAB 1: تسجيل تيكي
    # ==========================================
    with tab1:
        with st.form("ticket_form", clear_on_submit=True):
            st.markdown("### 🎫 تسجيل تيكي جديد")
            c1, c2, c3 = st.columns(3)
            with c1:
                bus_number = st.text_input("رقم الحافلة")
                ticket_type = st.selectbox("نوع التيكي", ["normal", "special"])
            with c2:
                price = st.number_input("الثمن (دج)", min_value=0.0, step=10.0)
                driver_name = st.text_input("اسم الشوفور")
                
            if st.form_submit_button("✅ بيع التيكي", type="primary"):
                if bus_number and driver_name and price > 0:
                    payload = {
                        "bus_number": bus_number,
                        "ticket_type": ticket_type,
                        "price": price,
                        "driver_name": driver_name
                    }
                    try:
                        res = requests.post(f"{API_URL}/api/tickets/", json=payload, headers=headers, timeout=10)
                        if res.status_code == 200:
                            st.success("✅ تم تسجيل التيكي بنجاح!")
                            st.rerun()
                        else:
                            st.error(f"❌ فشل: {res.text}")
                    except Exception as e:
                        st.error(f"❌ مشكل ف الاتصال: {e}")
                else:
                    st.warning("عمّر رقم الحافلة، اسم الشوفور، والثمن.")

    # ==========================================
    # TAB 2: جدول المبيعات
    # ==========================================
    with tab2:
        st.markdown("### 📊 جدول مبيعات التيكيات (حسب الحافلة والنهار)")
        
        try:
            res_tickets = requests.get(f"{API_URL}/api/tickets/", headers=headers, timeout=10)
            
            if res_tickets.status_code == 200:
                tickets_data = res_tickets.json()
                if tickets_data:
                    df_tickets = pd.DataFrame(tickets_data)
                    
                    # تحويل التاريخ بأمان
                    df_tickets['created_at'] = pd.to_datetime(df_tickets['created_at'], errors='coerce', utc=True)
                    df_tickets = df_tickets.dropna(subset=['created_at'])
                    
                    if not df_tickets.empty:
                        df_tickets['day'] = df_tickets['created_at'].dt.day
                        
                        pivot_tickets = df_tickets.pivot_table(
                            index=['bus_number'],
                            columns='day',
                            values='price',
                            aggfunc='sum'
                        ).fillna(0)
                        
                        all_days = list(range(1, 32))
                        for d in all_days:
                            if d not in pivot_tickets.columns:
                                pivot_tickets[d] = 0
                        pivot_tickets = pivot_tickets[all_days]

                        pivot_tickets = pivot_tickets.astype(str)
                        pivot_tickets = pivot_tickets.replace('0', '')
                        
                        days_fr = ["L", "M", "M", "J", "V", "S", "D"]
                        sample_date = df_tickets['created_at'].iloc[0]
                        start_of_month = sample_date.replace(day=1)
                        
                        days_row = []
                        for d in all_days:
                            current_day = start_of_month + pd.Timedelta(days=d-1)
                            days_row.append(days_fr[current_day.weekday()])
                            
                        pivot_tickets.loc['JOURS', :] = days_row
                        new_index = ['JOURS'] + [x for x in pivot_tickets.index if x != 'JOURS']
                        pivot_tickets = pivot_tickets.loc[new_index]
                        
                        st.dataframe(pivot_tickets, use_container_width=True)
                        
                        total_money = df_tickets['price'].sum()
                        st.success(f"💰 مجموع المبيعات: {total_money:,.2f} DZD")
                    else:
                        st.info("التواريخ المسجلة ماشي صالحة.")
                else:
                    st.info("ما كاين حتى تيكي مسجل باش نعرضو الجدول.")
            else:
                st.error("❌ فشل جلب التيكيات (تأكد من صلاحياتك).")
        except Exception as e:
            st.error(f"❌ مشكل ف الاتصال بالـ API: {e}")