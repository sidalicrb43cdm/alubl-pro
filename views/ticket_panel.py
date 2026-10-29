"""AluBL Pro — Ticket Panel (Tickets & Sales)."""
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
    headers = {"Authorization": f"Bearer {token}"}

    # 2 تابات: تسجيل التيكي + جدول المبيعات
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
                    res = requests.post(f"{API_URL}/api/tickets/", json=payload, headers=headers)
                    if res.status_code == 200:
                        st.success("✅ تم تسجيل التيكي بنجاح!")
                        st.rerun()
                    else:
                        st.error(f"❌ فشل: {res.text}")
                else:
                    st.warning("عمّر رقم الحافلة، اسم الشوفور، والثمن.")

    # ==========================================
    # TAB 2: جدول المبيعات (Pivot Table)
    # ==========================================
    with tab2:
        st.markdown("### 📊 جدول مبيعات التيكيات (حسب الحافلة والنهار)")
        
        res_tickets = requests.get(f"{API_URL}/api/tickets/", headers=headers)
        
        if res_tickets.status_code == 200:
            tickets_data = res_tickets.json()
            if tickets_data:
                df_tickets = pd.DataFrame(tickets_data)
                
                # 1. نحولو التاريخ لـ datetime ونتأكدو من الأعمدة
                df_tickets['created_at'] = pd.to_datetime(df_tickets['created_at'], errors='coerce')
                df_tickets = df_tickets.dropna(subset=['created_at'])
                
                # 2. نستخرجو النهار
                df_tickets['day'] = df_tickets['created_at'].dt.day
                
                # 3. نعملو الجدول الدوار (الحافلات × الأيام = مجموع المبلغ)
                pivot_tickets = df_tickets.pivot_table(
                    index=['bus_number'],
                    columns='day',
                    values='price',
                    aggfunc='sum'
                ).fillna(0) # نعطيو 0 بلاصة الفراغ
                
                # 4. نرتبو الأيام من 1 لـ 31
                all_days = list(range(1, 32))
                for d in all_days:
                    if d not in pivot_tickets.columns:
                        pivot_tickets[d] = 0
                pivot_tickets = pivot_tickets[all_days]

                # 5. نحولو الجدول لنصوص (باش نقبلو الحروف L, M, M...) ونحيدو 0
                pivot_tickets = pivot_tickets.astype(str)
                pivot_tickets = pivot_tickets.replace('0', '') 
                
                # 6. نضيفو صف الأيام (J, V, S...)
                days_fr = ["L", "M", "M", "J", "V", "S", "D"]
                sample_date = df_tickets['created_at'].iloc[0]
                start_of_month = sample_date.replace(day=1)
                
                days_row = []
                for d in all_days:
                    current_day = start_of_month + pd.Timedelta(days=d-1)
                    days_row.append(days_fr[current_day.weekday()])
                    
                pivot_tickets.loc['JOURS', :] = days_row
                
                # 7. نرتبو باش صف الأيام يجي فوق
                new_index = ['JOURS'] + [x for x in pivot_tickets.index if x != 'JOURS']
                pivot_tickets = pivot_tickets.loc[new_index]
                
                st.dataframe(pivot_tickets, use_container_width=True)
                
                # 8. المجموع الكلي
                total_money = df_tickets['price'].sum()
                st.success(f"💰 مجموع المبيعات: {total_money:,.2f} DZD")
                
            else:
                st.info("ما كاين حتى تيكي مسجل باش نعرضو الجدول.")
        else:
            st.error("❌ فشل جلب التيكيات.")