"""
AluBL Transport Pro v1.0 — Main App (Login + Register + Navigation + RBAC + Notifications + Import + OCR + User Management + Vehicles + Maintenance + Tickets).
"""
import html
import os
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st
import requests
import pandas as pd
from dotenv import load_dotenv

# 👇 استيرادات OCR
from PIL import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

from config import COMPANY
from modules.db import init_db, backup_db
from views.dashboard import render_dashboard
from views.employes import render_employes
from views.salaires import render_salaires
from views.stock import render_stock
from views.parametres import render_parametres
from views.comptabilite import render_comptabilite
from views.depenses import render_depenses
from views.database import render_database
from views.maintenance import render_maintenance
from views.dt_panel import render_dt_panel
from views.ticket_panel import render_ticket_panel  # 👈 ربطنا التيكيات

# ═══════════════════════════════════════════════════════════
# ENVIRONMENT VARIABLES
# ═══════════════════════════════════════════════════════════
load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

# ═══════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════
DZ_TZ = ZoneInfo("Africa/Algiers")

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

# ═══════════════════════════════════════════════════════════
# 👇 2. دالة الصلاحيات (RBAC)
# ═══════════════════════════════════════════════════════════
def get_user_pages(role, business_type):
    if role in ORG_TREE:
        return ORG_TREE[role]["pages"]
    else:
        return ["📊 Dashboard", "📩 الإشعارات", "⚙️ Paramètres"]

# ═══════════════════════════════════════════════════════════
# CONFIG + DB
# ═══════════════════════════════════════════════════════════
st.set_page_config(
    page_title=f"{COMPANY['name']} Pro",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded",
)

@st.cache_resource
def _init_db_once():
    init_db()
    return True
_init_db_once()

if "last_auto_backup" not in st.session_state:
    st.session_state["last_auto_backup"] = None

_now = datetime.now(tz=DZ_TZ)
_last = st.session_state["last_auto_backup"]
if _last is None or (_now - _last).total_seconds() > 3600:
    backup_db()
    st.session_state["last_auto_backup"] = _now

# ═══════════════════════════════════════════════════════════
# AUTHENTIFICATION (Login + Register)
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
                        response = requests.post(
                            f"{API_URL}/api/auth/login",
                            data={
                                "grant_type": "password",
                                "username": email,
                                "password": password,
                                "scope": "",
                                "client_id": "string",
                                "client_secret": "string",
                            },
                            timeout=10,
                        )
                        if response.status_code == 200:
                            data = response.json()
                            st.session_state.clear()
                            
                            st.session_state["password_correct"] = True
                            st.session_state["username"] = email
                            st.session_state["token"] = data["access_token"]
                            st.session_state["tenant_id"] = data.get("tenant_id", None)
                            st.session_state["business_type"] = data.get("business_type", "transport")
                            st.session_state["role"] = data.get("role", "owner")
                            st.session_state["user_id"] = data.get("user_id", None)
                            st.session_state["logo_url"] = data.get("logo_url", "")
                            st.session_state["primary_color"] = data.get("primary_color", "#1e3a5f")
                            st.session_state["company_name"] = data.get("company_name", "")
                            st.session_state["address"] = data.get("address", "")
                            st.session_state["phone"] = data.get("phone", "")
                            st.session_state["email"] = data.get("email", "")
                            st.session_state["rc"] = data.get("rc", "")
                            st.session_state["nif"] = data.get("nif", "")
                            st.session_state["ai"] = data.get("ai", "")
                            st.session_state["bank"] = data.get("bank", "")
                            st.session_state["rib"] = data.get("rib", "")
                            st.session_state["capital"] = data.get("capital", "")
                            st.session_state["validity_days"] = data.get("validity_days", 30)
                            
                            st.success("✅ تم الدخول!")
                            st.rerun()
                            return True, email
                        else:
                            st.error("❌ الإيميل ولا كلمة السر غالطين")
                    except requests.exceptions.ConnectionError:
                        st.error("❌ السيرفر مشغول، عاود المحاولة من بعد")
                    except Exception as e:
                        st.error(f"❌ مشكل ف الاتصال: {e}")

        st.divider()
        st.caption("ما عندكش حساب؟")
        if st.button("📝 سجل شركتك", use_container_width=True, type="secondary"):
            st.session_state["auth_page"] = "register"
            st.rerun()

    elif st.session_state["auth_page"] == "register":
        st.markdown("## 📝 تسجيل شركة جديدة")
        st.caption("عمّر المعلومات باش تدير حسابك")

        with st.form("register_form"):
            company_name = st.text_input("اسم الشركة", key="reg_company")
            email = st.text_input("الإيميل", key="reg_email")
            password = st.text_input("كلمة السر", type="password", key="reg_password")
            phone = st.text_input("الهاتف", key="reg_phone")
            business_type = st.selectbox(
                "نوع الشركة",
                ["transport", "aluminium", "hospital", "manufacturing", "construction", "retail", "it_services"],
                key="reg_business_type"
            )
            submit_reg = st.form_submit_button("✅ تسجيل", type="primary", use_container_width=True)

            if submit_reg:
                if not company_name or not email or not password:
                    st.error("❌ عمّر كامل المعلومات")
                    return False, ""

                with st.spinner("جاري التسجيل..."):
                    try:
                        response = requests.post(
                            f"{API_URL}/api/auth/register",
                            json={
                                "email": email,
                                "password": password,
                                "name": company_name,
                                "company_name": company_name,
                                "company_phone": phone,
                                "business_type": business_type,
                            },
                            timeout=10,
                        )
                        
                        if response.status_code in [200, 201]:
                            data = response.json()
                            st.session_state.clear()
                            
                            st.session_state["password_correct"] = True
                            st.session_state["username"] = email
                            st.session_state["token"] = data.get("access_token", "")
                            st.session_state["tenant_id"] = data.get("tenant_id", None)
                            st.session_state["business_type"] = data.get("business_type", "transport")
                            st.session_state["role"] = data.get("role", "dg")
                            st.session_state["user_id"] = data.get("user_id", None)
                            st.session_state["logo_url"] = data.get("logo_url", "")
                            st.session_state["primary_color"] = data.get("primary_color", "#1e3a5f")
                            st.session_state["company_name"] = data.get("company_name", "")
                            st.session_state["address"] = data.get("address", "")
                            st.session_state["phone"] = data.get("phone", "")
                            st.session_state["email"] = data.get("email", "")
                            st.session_state["rc"] = data.get("rc", "")
                            st.session_state["nif"] = data.get("nif", "")
                            st.session_state["ai"] = data.get("ai", "")
                            st.session_state["bank"] = data.get("bank", "")
                            st.session_state["rib"] = data.get("rib", "")
                            st.session_state["capital"] = data.get("capital", "")
                            st.session_state["validity_days"] = data.get("validity_days", 30)
                            
                            st.success("✅ تم التسجيل! راح يوجهك دوكا.")
                            st.rerun()
                            return True, email
                        else:
                            try:
                                error_detail = response.json().get('detail', response.text)
                            except:
                                error_detail = response.text
                            st.error(f"❌ مشكل في السيرفر: {error_detail}")
                    except requests.exceptions.ConnectionError:
                        st.error("❌ السيرفر مشغول، عاود المحاولة من بعد")
                    except Exception as e:
                        st.error(f"❌ مشكل ف الاتصال بالسيرفر: {e}")

        st.divider()
        if st.button("⬅️ رجوع للدخول", use_container_width=True):
            st.session_state["auth_page"] = "login"
            st.rerun()

    return False, ""

_authenticated, _username = check_password()
if not _authenticated:
    st.stop()

# ═══════════════════════════════════════════════════════════
# PAYWALL (معطل مؤقتاً)
# ═══════════════════════════════════════════════════════════
token = st.session_state.get("token")
tenant_id = st.session_state.get("tenant_id")
sub_status = None

if token:
    try:
        res = requests.get(
            f"{API_URL}/api/subscription/check",
            headers={"Authorization": f"Bearer {token}"},
            timeout=5,
        )
        if res.status_code == 200:
            sub_data = res.json()
            sub_status = sub_data.get("status")
    except Exception:
        sub_status = None

if False:
    st.stop()

# ═══════════════════════════════════════════════════════════
# CSS
# ═══════════════════════════════════════════════════════════
st.markdown(
    """
    <style>
    :root { --alubl-blue: #1e3a5f; --alubl-green: #168b55; }
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #f7fbfe 0%, #eef5f9 100%);
    }
    .block-container { max-width: 1280px; padding: 1rem 1.2rem 3rem; }
    .app-hero {
        background: linear-gradient(135deg, #1e3a5f, #2d7fb8);
        color: white; border-radius: 24px; padding: 1.35rem 1.5rem;
        margin-bottom: 1rem; box-shadow: 0 12px 28px rgba(30, 58, 95, .18);
    }
    .app-hero h1 { margin: 0; font-size: 2rem; }
    .app-hero p { margin: .35rem 0 0; color: #dceffc; }
    div[data-testid="stButton"] > button {
        border-radius: 16px; font-weight: 700; min-height: 80px;
        font-size: 1.1rem; white-space: pre-line; line-height: 1.4;
    }
    .action-link {
        display: inline-block; padding: .78rem 1.2rem;
        border-radius: 12px; text-align: center;
        text-decoration: none !important; font-weight: 700;
        color: white !important; background: var(--alubl-green);
        margin: .3rem .3rem .3rem 0;
    }
    @media (max-width: 768px) {
        .app-hero h1 { font-size: 1.5rem; }
        .app-hero p { font-size: .85rem; }
        .block-container { padding: 0.5rem; }
        div[data-testid="stButton"] > button { min-height: 100px; font-size: 1.3rem; }
        .stTextInput input, .stNumberInput input, .stSelectbox select { min-height: 50px; font-size: 1.1rem; }
        h1 { font-size: 1.5rem !important; }
        h2 { font-size: 1.3rem !important; }
        h3 { font-size: 1.1rem !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ═══════════════════════════════════════════════════════════
# 👇 3. الهيدر (Header) حسب النوع
# ═══════════════════════════════════════════════════════════
_btype = st.session_state.get("business_type", "transport")

if _btype == "transport":
    _hero_title = "🚌 AluBL Transport Pro"
    _hero_sub = "نظام تسيير الحافلات والرحلات"
elif _btype == "hospital":
    _hero_title = "🏥 AluBL Hospital Pro"
    _hero_sub = "نظام تسيير المستشفيات"
else:
    _hero_title = f"🏭 {escape(COMPANY['name'])} Pro"
    _hero_sub = f"{escape(COMPANY['tagline'])} · {escape(COMPANY['address'])} · {escape(COMPANY['phone'])}"

st.markdown(
    f"""
    <div class="app-hero">
      <h1>{_hero_title}</h1>
      <p>{_hero_sub}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ═══════════════════════════════════════════════════════════
# NAVIGATION (مع RBAC)
# ═══════════════════════════════════════════════════════════
if "page_redirect" in st.session_state:
    redirect_page = st.session_state.pop("page_redirect")
else:
    redirect_page = None

business_type = st.session_state.get("business_type", "transport")
role = st.session_state.get("role", "owner")
pages_list = get_user_pages(role, business_type)

with st.sidebar:
    logo_url = st.session_state.get("logo_url", "")
    company_name = st.session_state.get("company_name", COMPANY['name'])
    
    if logo_url:
        st.image(logo_url, width=100)
    st.markdown(f"### 🧭 {escape(company_name)} Pro")
    
    if st.session_state.get("username"):
        st.caption(f"👤 مرحباً، **{escape(st.session_state['username'])}**")
    
    st.caption(f"🔹 {ORG_TREE.get(role, {}).get('title', 'مستخدم')}")

    default_index = 0
    if redirect_page and redirect_page in pages_list:
        default_index = pages_list.index(redirect_page)

    page = st.radio("الصفحة", pages_list, index=default_index, label_visibility="collapsed")
    st.divider()
    st.caption(f"📧 {escape(COMPANY['email'])}")
    st.caption(f"📞 {escape(COMPANY['phone'])}")
    st.divider()
    st.caption(f"🔧 **9** أنظمة متاحة")
    st.divider()

    st.markdown("#### 💾 النسخ الاحتياطي")
    if st.button("💾 نسخة احتياطية", use_container_width=True, key="btn_backup"):
        with st.spinner("جاري النسخ..."):
            path = backup_db()
        if path:
            st.success(f"✅ تم: {path}")
        else:
            st.error("❌ فشل النسخ")

    st.divider()
    st.markdown("#### 🚪 الجلسة")
    
    if st.button("🚪 خروج", use_container_width=True, key="btn_logout"):
        st.session_state.clear()
        st.rerun()

# ═══════════════════════════════════════════════════════════
# RENDER PAGE (Router)
# ═══════════════════════════════════════════════════════════
with st.spinner("جاري التحميل..."):
    if page == "📊 Dashboard":
        render_dashboard()
    elif page == "📥 استيراد":
        st.subheader("📥 استيراد البيانات (Excel / CSV / Photo)")
        
        st.markdown("### 📄 استيراد من Excel / CSV")
        uploaded_file = st.file_uploader("حمّل ملف Excel ولا CSV", type=["xlsx", "csv"], key="excel_uploader")
        
        if uploaded_file:
            try:
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)
                
                st.write("### 👇 هادي هي البيانات اللي قريناها:")
                st.dataframe(df)
                
                if st.button("✅ حفظ فـ قاعدة البيانات"):
                    success_count = 0
                    error_count = 0
                    
                    for index, row in df.iterrows():
                        payload = {
                            "name": str(row.get("name", "")),
                            "phone": str(row.get("phone", "")),
                            "role": str(row.get("role", "")),
                            "salaire": float(row.get("salaire", 0)),
                            "active": True,
                        }
                        
                        res = requests.post(
                            f"{API_URL}/api/employees/",
                            json=payload,
                            headers={"Authorization": f"Bearer {token}"},
                        )
                        if res.status_code == 200:
                            success_count += 1
                        else:
                            error_count += 1
                    
                    st.success(f"✅ تم حفظ {success_count} موظف.")
                    if error_count > 0:
                        st.warning(f"⚠️ فشل حفظ {error_count} موظف.")
            except Exception as e:
                st.error(f"❌ مشكل ف قراءة الملف: {e}")
        
        st.divider()
        
        st.markdown("### 📸 استيراد من صورة (OCR)")
        uploaded_img = st.file_uploader("حمّل صورة الورقة", type=["jpg", "jpeg", "png"], key="img_uploader")
        
        if uploaded_img:
            try:
                img = Image.open(uploaded_img)
                st.image(img, caption="الصورة اللي رفعتيها", use_column_width=True)
                
                if st.button("🔍 استخراج النص"):
                    text = pytesseract.image_to_string(img, lang="ara+fra")
                    st.text_area("النص المستخرج", text, height=200)
            except Exception as e:
                st.error(f"❌ مشكل ف OCR: {e}")
    elif page == "👤 تسيير المستخدمين":
        st.subheader("👤 تسيير المستخدمين")
        
        with st.form("add_user_form"):
            st.markdown("### ➕ إضافة مستخدم جديد")
            name = st.text_input("الاسم")
            email = st.text_input("الإيميل")
            password = st.text_input("الباسورد", type="password")
            role = st.selectbox(
                "الدور",
                ["drh", "dfc", "dt", "commissaire", "directeur_dipo", "chef_service", "chauffeur", "magasinier", "secretaire", "comptable", "caissier"]
            )
            
            submit = st.form_submit_button("حفظ")
            
            if submit:
                if not name or not email or not password:
                    st.error("❌ عمّر كامل المعلومات")
                else:
                    res = requests.post(
                        f"{API_URL}/api/auth/users",
                        json={"name": name, "email": email, "password": password, "role": role},
                        headers={"Authorization": f"Bearer {token}"},
                    )
                    if res.status_code == 200:
                        st.success("✅ تم إضافة المستخدم!")
                    else:
                        st.error(f"❌ فشل: {res.text}")
        
        st.divider()
        
        st.markdown("### 📋 لائحة المستخدمين")
        res_users = requests.get(
            f"{API_URL}/api/auth/users",
            headers={"Authorization": f"Bearer {token}"},
        )
        if res_users.status_code == 200:
            users = res_users.json()
            if users:
                df_users = pd.DataFrame(users)
                st.dataframe(df_users[["id", "name", "email", "role"]], use_container_width=True)
            else:
                st.info("ما كاين حتى شي مستخدم.")
        else:
            st.error("❌ فشل جلب المستخدمين")
    elif page == "📩 الإشعارات":
        st.subheader("📩 الإشعارات")
        
        with st.expander("📤 إرسال إشعار جديد"):
            receiver_id = st.number_input("رقم المستلم (ID)", min_value=1, step=1, key="notif_receiver")
            target_unit = st.selectbox(
                "الديبو (الوحدة)", 
                ["EL HARRACH", "HBB", "SAAD", "HRAOUA", "STAOUELI", "BMR"], 
                key="notif_unit"
            )
            msg = st.text_area("نص الإشعار", key="notif_msg")
            if st.button("إرسال", key="btn_send_notif"):
                if msg:
                    res = requests.post(
                        f"{API_URL}/api/notifications/send",
                        json={"receiver_id": receiver_id, "target_unit": target_unit, "message": msg},
                        headers={"Authorization": f"Bearer {token}"},
                    )
                    if res.status_code == 200:
                        st.success("✅ تم الإرسال!")
                        st.rerun()
                    else:
                        st.error("❌ فشل الإرسال")
                else:
                    st.warning("⚠️ كتب نص الإشعار أولاً.")
        
        st.divider()
        
        response = requests.get(
            f"{API_URL}/api/notifications/my",
            headers={"Authorization": f"Bearer {token}"},
        )
        if response.status_code == 200:
            notifs = response.json()
            if notifs:
                for notif in notifs:
                    time_str = notif['created_at'][:16] if notif['created_at'] else "غير معروف"
                    st.info(
                        f"📩 **{notif['message']}**\n\n"
                        f"👤 من: {notif['sender_name']} | "
                        f"🏭 الديبو: {notif['target_unit']} | "
                        f"🕒 {time_str}"
                    )
            else:
                st.warning("ما كاين حتى شي إشعار.")
        else:
            st.error("❌ فشل جلب الإشعارات")
    elif page == "🚌 الحافلات":
        st.subheader("🚌 تسيير الحافلات")
        
        with st.form("add_vehicle_form"):
            st.markdown("### ➕ إضافة حافلة جديدة")
            plate = st.text_input("رقم اللوحة (Plate Number)")
            status = st.selectbox("الحالة", ["active", "maintenance", "reserve"])
            submit = st.form_submit_button("حفظ")
            
            if submit:
                if not plate:
                    st.error("❌ عمّر رقم اللوحة")
                else:
                    res = requests.post(
                        f"{API_URL}/api/vehicles/",
                        json={"plate_number": plate, "status": status},
                        headers={"Authorization": f"Bearer {token}"},
                    )
                    if res.status_code == 200:
                        st.success("✅ تم إضافة الحافلة!")
                        st.rerun()
                    else:
                        st.error(f"❌ فشل: {res.text}")
        
        st.divider()
        
        st.markdown("### 📋 لائحة الحافلات")
        res = requests.get(
            f"{API_URL}/api/vehicles/",
            headers={"Authorization": f"Bearer {token}"},
        )
        if res.status_code == 200:
            vehicles = res.json()
            if vehicles:
                df = pd.DataFrame(vehicles)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("ما كاين حتى شي حافلة.")
        else:
            st.error("❌ فشل جلب الحافلات")
    elif page == "🛠️ الصيانة":
        render_maintenance()
    elif page == "📋 لوحة التقنية (DT)":
        render_dt_panel()
    elif page == "🎫 التيكيات":
        render_ticket_panel()  # 👈 هنا ربطنا صفحة التيكيات
    elif page == "💰 Comptabilité":
        render_comptabilite()
    elif page == "📉 Dépenses":
        render_depenses()
    elif page == "💵 Salaires":
        render_salaires()
    elif page == "👥 Employés":
        render_employes()
    elif page == "📦 المخزون":
        render_stock()
    elif page == "⚙️ Paramètres":
        render_parametres()
    elif page == "📊 قاعدة البيانات":
        render_database()
    elif page == "🧑‍✈️ الشوفورات":
        st.info("صفحة الشوفورات (في طور التطوير)")
    elif page == "⛽ الوقود":
        st.info("صفحة الوقود (في طور التطوير)")
    elif page == "🩺 الطبيب":
        st.info("صفحة الطبيب (في طور التطوير)")
    elif page == "📅 الوردية":
        st.info("صفحة الوردية (في طور التطوير)")
    elif page == "🗣️ الشكاوى":
        st.info("صفحة الشكاوى (في طور التطوير)")
    elif page == "📜 الحقوق":
        st.info("صفحة الحقوق (في طور التطوير)")
    elif page == "📦 الطلبيات":
        st.info("صفحة الطلبيات (في طور التطوير)")
    elif page == "🗺️ الرحلات":
        st.info("صفحة الرحلات (في طور التطوير)")
    else:
        st.info("الصفحة راهي في طور التطوير.")