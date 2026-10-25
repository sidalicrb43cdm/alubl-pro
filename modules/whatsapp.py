"""WhatsApp helpers — تطبيع أرقام + إنشاء روابط."""
import re
from urllib.parse import quote

from config import DZ_CODE


def normalize_dz_phone(phone: str) -> str:
    """يحوّل رقم هاتف جزائري إلى الصيغة الدولية."""
    if not phone:
        return ""

    digits = re.sub(r"\D", "", str(phone))
    if not digits:
        return ""

    digits = digits.removeprefix("00")

    if digits.startswith(DZ_CODE):
        return digits[:12] if len(digits) >= 12 else digits

    digits = digits.removeprefix("0")

    if len(digits) == 9:
        return DZ_CODE + digits

    if len(digits) > 9:
        return DZ_CODE + digits[-9:]

    return ""


def whatsapp_link(phone: str, message: str) -> str:
    """يرجع رابط WhatsApp جاهز للإرسال."""
    p = normalize_dz_phone(phone)
    if not p:
        return ""
    return f"https://wa.me/{p}?text={quote(message)}"