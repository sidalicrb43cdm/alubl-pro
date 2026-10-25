"""AluBL Pro — Helpers (دوال مساعدة)."""
import html
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from zoneinfo import ZoneInfo
import streamlit as st

DZ_TZ = ZoneInfo("Africa/Algiers")

def d(value) -> Decimal:
    """يحول قيمة لـ Decimal."""
    try:
        return Decimal(str(value or 0))
    except Exception:
        return Decimal("0.00")

def round2(value: Decimal) -> Decimal:
    """يقرب لـ 2 أرقام بعد الفاصلة."""
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def escape(text) -> str:
    """يهرب النص من HTML."""
    return html.escape(str(text or ""))

def today_str() -> str:
    """يرجع تاريخ اليوم (YYYY-MM-DD)."""
    return datetime.now(tz=DZ_TZ).date().strftime("%Y-%m-%d")

def safe_insert(table: str, data: dict) -> bool:
    """يحاول يحفظ في جدول، ويرجع True/False."""
    from modules.db import insert_row
    try:
        insert_row(table, data)
        return True
    except Exception as exc:
        st.error(f"❌ خطأ في حفظ {table}: {exc}")
        return False