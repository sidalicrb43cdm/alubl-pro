"""AluBL Pro — Config (معلومات الشركة + الأنظمة + المسارات + DB)."""
import os
from pathlib import Path

# ═══════════════════════════════════════════════════════════
# 1. معلومات الشركة
# ═══════════════════════════════════════════════════════════
COMPANY = {
    "name": "AluBL Pro",
    "tagline": "Aluminium & PVC",
    "address": "34 rue des écoles impasse 11 badjarah, Alger",
    "phone": "0555 80 67 00",
    "email": "boudasidali43@gmail.com",
    "validity_days": 30,
    "rc": "16/00-1234567 B 24",
    "nif": "000016123456789",
    "ai": "16123456789",
    "bank": "BNA - Agence Badjarah",
    "rib": "001 00234 5678912345 67",
    "capital": "100 000 DA",
}
CURRENCY = "دج"
DZ_CODE = "+213"

# ═══════════════════════════════════════════════════════════
# 2. قاعدة البيانات (Database)
# ═══════════════════════════════════════════════════════════
def get_database_url() -> str:
    url = os.getenv("DATABASE_URL", "")
    if url:
        return url
    try:
        import streamlit as st
        url = st.secrets.get("supabase", {}).get("database_url", "")
        if url:
            return url
    except (ImportError, KeyError, FileNotFoundError, AttributeError):
        pass
    return ""

DB_URL = get_database_url()

# ═══════════════════════════════════════════════════════════
# 3. مسارات الملفات (Fonts + Logo)
# ═══════════════════════════════════════════════════════════
BASE_DIR = Path(__file__).resolve().parent
FONTS_DIR = BASE_DIR / "assets" / "fonts"
LOGO_FILE = BASE_DIR / "assets" / "logo.png"

# ═══════════════════════════════════════════════════════════
# 4. الأنظمة (SYSTEMS) — بلا تكرار
# ═══════════════════════════════════════════════════════════
def build_systems_dict():
    systems = {}
    
    # SB40
    try:
        from modules import snapen
        systems["SB40"] = {"module": snapen, "func": snapen.calculate_sb40, "types_func": snapen.get_types}
    except ImportError: pass
    
    # SC68
    try:
        from modules import snapen_sc68
        systems["SC68"] = {"module": snapen_sc68, "func": snapen_sc68.calculate_sc68, "types_func": snapen_sc68.get_types}
    except ImportError: pass
    
    # 40 ELLIPSE
    try:
        from modules import profal_40ellipse
        systems["40 ELLIPSE"] = {"module": profal_40ellipse, "func": profal_40ellipse.calculate_40ellipse, "types_func": profal_40ellipse.get_types}
    except ImportError: pass
    
    # 67 ELLIPSE
    try:
        from modules import profal_67ellipse
        systems["67 ELLIPSE"] = {"module": profal_67ellipse, "func": profal_67ellipse.calculate_67ellipse, "types_func": profal_67ellipse.get_types}
    except ImportError: pass
    
    # EX45
    try:
        from modules import profal_ex45
        systems["EX45 PRESTIGE"] = {"module": profal_ex45, "func": profal_ex45.calculate_ex45, "types_func": profal_ex45.get_types}
    except ImportError: pass
    
    # EX60
    try:
        from modules import profal_ex60
        systems["EX60 PRESTIGE"] = {"module": profal_ex60, "func": profal_ex60.calculate_ex60, "types_func": profal_ex60.get_types}
    except ImportError: pass
    
    # TW60
    try:
        from modules import tw60_confort
        systems["TW60 CONFORT"] = {"module": tw60_confort, "func": tw60_confort.calculate_tw60, "types_func": tw60_confort.get_types}
    except ImportError: pass
    
    # TS60
    try:
        from modules import ts60_confort
        systems["TS60 CONFORT"] = {"module": ts60_confort, "func": ts60_confort.calculate_ts60, "types_func": ts60_confort.get_types}
    except ImportError: pass
    
    # TPR16
    try:
        from modules import tpr16_cloison
        systems["TPR16"] = {"module": tpr16_cloison, "func": tpr16_cloison.calculate_tpr16, "types_func": tpr16_cloison.get_types}
    except ImportError: pass
    
    return systems

SYSTEMS = build_systems_dict()

def calc_det(system_name, L, H, opening, type_code):
    sys = SYSTEMS[system_name]
    det = sys["func"](L, H, opening, type_code)
    from modules.calcul import calc_tout
    return calc_tout(det, L, H)