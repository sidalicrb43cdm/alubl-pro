"""
AluBL Transport Pro v1.0 — Main App (Login + Register + Navigation + RBAC + Clean Light UI).
"""
import html
import os
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st
import requests
import pandas as pd
from dotenv import load_dotenv

from config import COMPANY
from views.dashboard import render_dashboard
from views.employes import render_employes
from views.salaires import render_salaires
from views.stock import render_stock
from views.comptabilite import render_comptabilite
from views.depenses import render_depenses
from views.maintenance import render_maintenance
from views.dt_panel import render_dt_panel
from views.ticket_panel import render_ticket_panel

# ═══════════════════════════════════════════════════════════
# ENVIRONMENT VARIABLES
# ═══════════════════════════════════════════════════════════
load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

def escape(text) -> str:
    return html.escape(str(text or ""))

# ═══════════════════════════════════════════════════════════
# 👇 1. الشجرة الكاملة (RBAC)
# ═══════════════════════════════════════════════════════════
ORG_TREE = {
    "dg": {
        "title": "🏢 المديرية العامة",
        "pages": ["📊 Dashboard", "📥 استيراد", "📩 الإشعارات", "👥 Employés", "👤 تسيير المستخدمين", "💵 Salaires", "💰 Comptabilité", "📉 Dépenses", "🎫 التيكيات", "📈 Rapports", "📊 Analyses", "⚙️ Paramètres", "📊 قاعدة البيانات"]
    },
    "drh": {
        "title": "👥 الموارد البشرية",
        "pages": ["📊 Dashboard", "📥 استيراد", "📩 الإشعارات", "👥 Employés", "👤 تسيير المستخدمين", "💵 Salaires", "🩺 الطبيب", "⚙️ Paramètres"]
    },
    "dfc": {
        "title": "💰 المالية",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "💰 Comptabilité", "📉 Dépenses", "🎫 التيكيات", "📈 Rapports", "⚙️ Paramètres"]
    },
    "dt": {
        "title": "🛠️ التقنية",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "🚌 الحافلات", "🛠️ الصيانة", "📋 لوحة التقنية (DT)", "🎫 التيكيات", "📦 المخزون", "⚙️ Paramètres"]
    },
    "commissaire": {
        "title": "⚖️ المفوض",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "💰 Comptabilité", "📉 Dépenses", "🎫 التيكيات", "📊 Analyses"]
    },
    "directeur_dipo": {
        "title": "🏭 مدير الديبو",
        "pages": ["📊 Dashboard", "📥 استيراد", "📩 الإشعارات", "🚌 الحافلات", "🧑‍✈️ الشوفورات", "🛠️ الصيانة", "📋 لوحة التقنية (DT)", "🎫 التيكيات", "📦 المخزون", "👥 Employés"]
    },
    "chef_service": {
        "title": "👨‍💼 شيف سرفيس",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "🧑‍✈️ الشوفورات", "📅 Planning", "🛠️ الصيانة", "📋 لوحة التقنية (DT)", "🎫 التيكيات"]
    },
    "chauffeur": {
        "title": "🚌 الشوفور",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "🚌 الحافلات", "📅 الوردية", "🛠️ الصيانة", "🎫 التيكيات"]
    },
    "syndicat": {
        "title": "🤝 السانديكا",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "🗣️ الشكاوى", "📜 الحقوق"]
    },
    "magasinier": {
        "title": "📦 المغازيني",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "📦 المخزون"]
    },
    "secretaire": {
        "title": "📝 السكريتير",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "👥 Employés", "📅 Planning"]
    },
    "comptable": {
        "title": "🧾 المحاسب",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "💰 Comptabilité", "📉 Dépenses", "🎫 التيكيات"]
    },
    "caissier": {
        "title": "💵 أمين الصندوق",
        "pages": ["📊 Dashboard", "📩 الإشعارات", "💰 Comptabilité"]
    }
}

def get_user_pages(role, business_type):
    if role in ORG_TREE:
        return ORG_TREE[role]["pages"]
    return ["📊 Dashboard", "📩 الإشعارات", "⚙️ Paramètres"]

# ═══════════════════════════════════════════════════════════
# CONFIG
# ═══════════════════════════════════════════════════════════
st.set_page_config(
    page_title=f"{COMPANY['name']} Pro",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ═══════════════════════════════════════════════════════════
# CSS (CLEAN LIGHT THEME + FORCE SIDEBAR)
# ═══════════════════════════════════════════════════════════
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    
    /* الخلفية البيضاء */
    [data-testid="stAppViewContainer"] { background-color: #ffffff; color: #1e293b; }
    
    /* إجبار الـ Sidebar تبان */
    [data-testid="stSidebar"] {
        display: block !important;
        visibility: visible !important;
        transform: none !important;
        min-width: 250px !important;
        background-color: #f8fafc !important;
        border-right: 1px solid #e2e8f0 !important;
    }
    [data-testid="stSidebar"] * { color: #1e293b !important; font-weight: 600; }
    
    /* إخفاء زر إغلاق الـ Sidebar */
    [data-testid="stSidebar"] button[kind="header"] { display: none !important; }

    /* زر فتح الـ Sidebar (السهم) */
    [data-testid="collapsedControl"] {
        display: block !important;
        visibility: visible !important;
    }

    /* الهيدر */
    .app-hero {
        background: linear-gradient(135deg, #1e3a5f, #3b82f6);
        color: white; border-radius: 16px; padding: 24px; text-align: center;
        box-shadow: 0 8px 32px rgba(59, 130, 246, 0.2);
        margin-bottom: 24px;
    }
    .app-hero h1 { margin: 0; font-size: 2rem; font-weight: 700; }
    .app-hero p { margin: 0.5rem 0 0; color: #dceffc; font-size: 1rem; }
    
    /* الأزرار */
    div[data-testid="stButton"] > button {
        background: linear-gradient(135deg, #3b82f6, #8b5cf6);
        color: white; border-radius: 12px; border: none; font-weight: 600;
        transition: all 0.3s ease; box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4);
    }
    div[data-testid="stButton"] > button:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(59, 130, 246, 0.6); }
    
    /* الحقول */
    .stTextInput input, .stNumberInput input, .stSelectbox select {
        background-color: #ffffff !important; color: #1e293b !important;
        border: 1px solid #cbd5e1 !important; border-radius: 8px !important;
    }
    .stDataFrame { border-radius: 12px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.05); }
    header {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# AUTHENTIFICATION
# ═══════════════════════════════════════════════════════════
def check_password() -> tuple[bool, str]:
    if st.session_state.get("password_correct", False):
        return True, st.session_state.get("username", "")

    if "auth_page" not in st.session_state:
        st.session_state["auth_page"] = "login"

    if st.session_state["auth_page"] == "login":
        st.markdown("## 🔐 AluBL Transport Pro")
        st.caption("دخّل الإيميل و كلمة السر")

        with st.form("login_form"):
            email = st.text_input("الإيميل", key="login_email")
            password = st.text_input("كلمة السر", type="password", key="login_password")
            submit = st.form_submit_button("دخول", type="primary", use_container_width=True)

            if submit:
                if not email or not password:
                    st.error("❌ عمّر الإيميل و كلمة السر")
                    return False, ""

                with st.spinner("جاري التحقق..."):
                    try:
                        reg_res = requests.post(
                            f"{API_URL}/api/auth/register",
                            json={
                                "email": email.strip(),
                                "password": password.strip(),
                                "name": "Admin",
                                "company_name": "ETSA",
                                "company_phone": "0555555555",
                                "business_type": "transport",
                            },
                            timeout=10,
                        )
                        
                        if reg_res.status_code in [200, 201]:
                            data = reg_res.json()
                        elif reg_res.status_code == 400:
                            login_res = requests.post(
                                f"{API_URL}/api/auth/login",
                                data={
                                    "grant_type": "password",
                                    "username": email.strip(),
                                    "password": password.strip(),
                                    "scope": "",
                                    "client_id": "string",
                                    "client_secret": "string",
                                },
                                headers={"Content-Type": "application/x-www-form-urlencoded"},
                                timeout=10,
                            )
                            if login_res.status_code == 200:
                                data = login_res.json()
                            else:
                                st.error("❌ الإيميل ولا كلمة السر غالطين")
                                return False, ""
                        else:
                            st.error(f"❌ مشكل: {reg_res.text}")
                            return False, ""

                        st.session_state.clear()
                        st.session_state["password_correct"] = True
                        st.session_state["username"] = email
                        st.session_state["token"] = data["access_token"]
                        st.session_state["tenant_id"] = data.get("tenant_id", None)
                        st.session_state["business_type"] = data.get("business_type", "transport")
                        st.session_state["role"] = data.get("role", "dg")
                        st.session_state["company_name"] = data.get("company_name", "ETSA")
                        
                        st.success("✅ تم الدخول!")
                        st.rerun()
                        return True, email
                        
                    except requests.exceptions.ConnectionError:
                        st.error("❌ السيرفر مشغول، عاود المحاولة من بعد")
                    except Exception as e:
                        st.error(f"❌ مشكل ف الاتصال: {e}")

        st.divider()
        if st.button("📝 سجل شركتك", use_container_width=True, type="secondary"):
            st.session_state["auth_page"] = "register"
            st.rerun()

    elif st.session_state["auth_page"] == "register":
        st.markdown("## 📝 تسجيل شركة جديدة")
        with st.form("register_form"):
            company_name = st.text_input("اسم الشركة")
            email = st.text_input("الإيميل")
            password = st.text_input("كلمة السر", type="password")
            phone = st.text_input("الهاتف")
            business_type = st.selectbox("نوع الشركة", ["transport", "aluminium", "hospital", "manufacturing"])
            
            if st.form_submit_button("✅ تسجيل", type="primary", use_container_width=True):
                if not company_name or not email or not password:
                    st.error("❌ عمّر كامل المعلومات")
                else:
                    try:
                        response = requests.post(
                            f"{API_URL}/api/auth/register",
                            json={"email": email.strip(), "password": password.strip(), "name": company_name, "company_name": company_name, "company_phone": phone, "business_type": business_type},
                            timeout=10,
                        )
                        if response.status_code in [200, 201]:
                            st.success("✅ تم التسجيل! دخل دوكا.")
                            st.session_state["auth_page"] = "login"
                            st.rerun()
                        else:
                            st.error(f"❌ مشكل: {response.text}")
                    except Exception as e:
                        st.error(f"❌ مشكل: {e}")
        
        if st.button("⬅️ رجوع للدخول", use_container_width=True):
            st.session_state["auth_page"] = "login"
            st.rerun()

    return False, ""

_authenticated, _username = check_password()
if not _authenticated:
    st.stop()

# ═══════════════════════════════════════════════════════════
# HEADER + LOGOUT (فوق على اليمين)
# ═══════════════════════════════════════════════════════════
_company = st.session_state.get("company_name", "ETSA")

col1, col2 = st.columns([8, 1])
with col1:
    st.markdown(f"""
    <div class="app-hero">
        <h1>🚌 {escape(_company)} Pro</h1>
        <p>نظام تسيير الحافلات والرحلات</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("<div style='margin-top: 30px;'></div>", unsafe_allow_html=True)
    if st.button("🚪 خروج", key="logout_top"):
        st.session_state.clear()
        st.rerun()

# ═══════════════════════════════════════════════════════════
# SIDEBAR NAVIGATION
# ═══════════════════════════════════════════════════════════
role = st.session_state.get("role", "owner")
pages_list = get_user_pages(role, st.session_state.get("business_type", "transport"))

with st.sidebar:
    st.markdown(f"### 🧭 {escape(_company)} Pro")
    if st.session_state.get("username"):
        st.caption(f"👤 مرحباً، **{escape(st.session_state['username'])}**")
    st.caption(f"🔹 {ORG_TREE.get(role, {}).get('title', 'مستخدم')}")
    
    page = st.radio("الصفحة", pages_list, label_visibility="collapsed")
    st.divider()
    if st.button("🚪 خروج", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# ═══════════════════════════════════════════════════════════
# ROUTER
# ═══════════════════════════════════════════════════════════
token = st.session_state.get("token")
headers = {"Authorization": f"Bearer {token}"}

with st.spinner("جاري التحميل..."):
    if page == "📊 Dashboard": render_dashboard()
    elif page == "👤 تسيير المستخدمين":
        st.subheader("👤 تسيير المستخدمين")
        with st.form("add_user_form"):
            name = st.text_input("الاسم")
            email = st.text_input("الإيميل")
            password = st.text_input("الباسورد", type="password")
            role_input = st.selectbox("الدور", ["drh", "dfc", "dt", "commissaire", "directeur_dipo", "chef_service", "chauffeur", "magasinier", "secretaire", "comptable", "caissier"])
            if st.form_submit_button("حفظ"):
                res = requests.post(f"{API_URL}/api/auth/users", json={"name": name, "email": email, "password": password, "role": role_input}, headers=headers)
                if res.status_code == 200: st.success("✅ تم إضافة المستخدم!")
                else: st.error(f"❌ فشل: {res.text}")
    elif page == "🛠️ الصيانة": render_maintenance()
    elif page == "📋 لوحة التقنية (DT)": render_dt_panel()
    elif page == "🎫 التيكيات": render_ticket_panel()
    elif page == "💰 Comptabilité": render_comptabilite()
    elif page == "📉 Dépenses": render_depenses()
    elif page == "💵 Salaires": render_salaires()
    elif page == "👥 Employés": render_employes()
    elif page == "📦 المخزون": render_stock()
    elif page == "⚙️ Paramètres": st.info("ℹ️ هاد الصفحة راهي في طور التحديث. غادي تكون متاحة فـ النسخة الجاية.")
    elif page == "📊 قاعدة البيانات": st.info("ℹ️ هاد الصفحة راهي في طور التحديث. غادي تكون متاحة فـ النسخة الجاية.")
    elif page == "📩 الإشعارات": st.info("صفحة الإشعارات (طور التطوير)")
    elif page == "🚌 الحافلات": st.info("صفحة الحافلات (طور التطوير)")
    else: st.info("الصفحة راهي في طور التطوير.")