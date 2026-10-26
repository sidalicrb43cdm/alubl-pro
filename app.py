"""
AluBL Pro v4.4 — Main App (Login + Register + Paywall + Navigation + RBAC).
"""
import html
import os
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st
import requests
from dotenv import load_dotenv

from config import COMPANY
from modules.db import init_db, backup_db
from views.dashboard import render_dashboard
from views.bon_devis import render_bon_devis
from views.paiements import render_paiements
from views.employes import render_employes
from views.salaires import render_salaires
from views.stock import render_stock
from views.parametres import render_parametres
from views.bon_achat import render_bon_achat
from views.ordre_fabrication import render_ordre_fabrication
from views.comptabilite import render_comptabilite
from views.comptabilite_avancee import render_comptabilite_avancee
from views.rapports import render_rapports
from views.analyses import render_analyses
from views.database import render_database
from views.depenses import render_depenses
from views.planning import render_planning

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
        "pages": ["📊 Dashboard", "👥 Employés", "💵 Salaires", "💰 Comptabilité", "📈 Rapports", "📊 Analyses", "⚙️ Paramètres", "📊 قاعدة البيانات"]
    },
    "drh": {
        "title": "👥 الموارد البشرية",
        "pages": ["📊 Dashboard", "👥 Employés", "💵 Salaires", "🩺 الطبيب", "⚙️ Paramètres"]
    },
    "dfc": {
        "title": "💰 المالية",
        "pages": ["📊 Dashboard", "💰 Comptabilité", "📉 Dépenses", "📈 Rapports", "⚙️ Paramètres"]
    },
    "dt": {
        "title": "🛠️ التقنية",
        "pages": ["📊 Dashboard", "🚌 الحافلات", "🛠️ الصيانة", "📦 المخزون", "⚙️ Paramètres"]
    },
    "commissaire": {
        "title": "⚖️ المفوض",
        "pages": ["📊 Dashboard", "💰 Comptabilité", "📉 Dépenses", "📊 Analyses"]
    },
    "directeur_dipo": {
        "title": "🏭 مدير الديبو",
        "pages": ["📊 Dashboard", "🚌 الحافلات", "🧑‍✈️ الشوفورات", "🛠️ الصيانة", "📦 المخزون", "👥 Employés"]
    },
    "chef_service": {
        "title": "👨‍💼 شيف سرفيس",
        "pages": ["📊 Dashboard", "🧑‍✈️ الشوفورات", "📅 Planning", "🛠️ الصيانة"]
    },
    "chauffeur": {
        "title": "🚌 الشوفور",
        "pages": ["📊 Dashboard", "🚌 الحافلات", "📅 الوردية", "🛠️ الصيانة"]
    },
    "syndicat": {
        "title": "🤝 السانديكا",
        "pages": ["📊 Dashboard", "🗣️ الشكاوى", "📜 الحقوق"]
    }
}

# ═══════════════════════════════════════════════════════════
# 👇 2. دالة الصلاحيات (RBAC)
# ═══════════════════════════════════════════════════════════
def get_user_pages(role, business_type):
    if business_type == "transport":
        if role in ORG_TREE:
            return ORG_TREE[role]["pages"]
        else:
            return ["📊 Dashboard", "⚙️ Paramètres"]
    else:
        # قائمة Aluminium
        return ["📊 Dashboard", "📋 Bon Devis", "📦 المخزون", "👥 Employés", "💵 Salaires", "💰 Comptabilité", "⚙️ Paramètres"]

# ═══════════════════════════════════════════════════════════
# CONFIG + DB
# ═══════════════════════════════════════════════════════════
st.set_page_config(
    page_title=f"{COMPANY['name']} Pro",
    page_icon="🏭",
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
        st.markdown("## 🔐 AluBL Pro")
        st.caption("دخّل الإيميل و كلمة السر")

        email = st.text_input("الإيميل", key="login_email")
        password = st.text_input("كلمة السر", type="password", key="login_password")

        if st.button("دخول", type="primary", use_container_width=True):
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
                        st.session_state["business_type"] = data.get("business_type", "aluminium")
                        st.session_state["role"] = data.get("role", "owner") # 👈 هنا كنخزنو الدور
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

        company_name = st.text_input("اسم الشركة", key="reg_company")
        email = st.text_input("الإيميل", key="reg_email")
        password = st.text_input("كلمة السر", type="password", key="reg_password")
        phone = st.text_input("الهاتف", key="reg_phone")
        business_type = st.selectbox(
            "نوع الشركة",
            ["aluminium", "hospital", "transport", "manufacturing", "construction", "retail", "it_services"],
            key="reg_business_type"
        )
        role = st.selectbox(
            "الدور (Role)",
            ["dg", "drh", "dfc", "dt", "commissaire", "directeur_dipo", "chef_service", "chauffeur", "syndicat"],
            key="reg_role"
        )

        if st.button("✅ تسجيل", type="primary", use_container_width=True):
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
                            "role": role, # 👈 هنا كنبعثو الدور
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
                        st.session_state["business_type"] = data.get("business_type", "aluminium")
                        st.session_state["role"] = data.get("role", role) # 👈 كنخزنو الدور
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

st.markdown(
    f"""
    <div class="app-hero">
      <h1>🏭 {escape(COMPANY['name'])} Pro</h1>
      <p>{escape(COMPANY['tagline'])} · {escape(COMPANY['address'])} · {escape(COMPANY['phone'])}</p>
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

business_type = st.session_state.get("business_type", "aluminium")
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
    
    # 👇 هنا كنوري عنوان الدور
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
    elif page == "📈 Rapports":
        render_rapports()
    elif page == "📊 Analyses":
        render_analyses()
    elif page == "🏦 Comptabilité avancée":
        render_comptabilite_avancee()
    elif page == "📅 Planning":
        render_planning()
    elif page == "📋 Bon Devis":
        render_bon_devis()
    elif page == "🏭 Ordre de Fabrication":
        render_ordre_fabrication()
    elif page == "🛒 Bon Achat":
        render_bon_achat()
    elif page == "📦 المخزون":
        render_stock()
    elif page == "💵 Paiements":
        render_paiements()
    elif page == "📉 Dépenses":
        render_depenses()
    elif page == "💰 Comptabilité":
        render_comptabilite()
    elif page == "💵 Salaires":
        render_salaires()
    elif page == "👥 Employés":
        render_employes()
    elif page == "⚙️ Paramètres":
        render_parametres()
    elif page == "📊 قاعدة البيانات":
        render_database()
    elif page == "🚌 الحافلات":
        st.info("صفحة الحافلات (في طور التطوير)")
    elif page == "🧑‍✈️ الشوفورات":
        st.info("صفحة الشوفورات (في طور التطوير)")
    elif page == "🛠️ الصيانة":
        st.info("صفحة الصيانة (في طور التطوير)")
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