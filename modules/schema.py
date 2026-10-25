"""
رسم 2D Schema — AluBL Pro
نسخة الكتالوج — أبيض وأسود، خطوط فقط، مطابق 100% للكتالوج
"""
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from config import FONTS_DIR

BLACK = "#000000"
WHITE = "#ffffff"
GRAY = "#888888"

_FONTS = [
    (FONTS_DIR / "Cairo.ttf", FONTS_DIR / "Cairo.ttf"),
    (Path(r"C:\Windows\Fonts\arialbd.ttf"),
     Path(r"C:\Windows\Fonts\arial.ttf")),
    (Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
     Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")),
]


def _font(size: int, bold: bool = False):
    for bp, rp in _FONTS:
        p = bp if bold else rp
        if p.exists():
            try:
                return ImageFont.truetype(str(p), size)
            except OSError:
                continue
    return ImageFont.load_default()


def _rect(d, x, y, w, h, width=2, fill=WHITE):
    if w <= 0 or h <= 0:
        return
    d.rectangle((x, y, x + w, y + h),
                fill=fill, outline=BLACK, width=width)


def _line(d, x1, y1, x2, y2, width=2, fill=BLACK):
    d.line((x1, y1, x2, y2), fill=fill, width=width)


def _txt(d, cx, cy, text, font, fill=BLACK):
    bb = d.textbbox((0, 0), text, font=font)
    d.text((cx - (bb[2] - bb[0]) / 2,
            cy - (bb[3] - bb[1]) / 2 - bb[1]),
           text, font=font, fill=fill)


def _diag_x(d, x, y, w, h):
    """رسم X (خطين قطرية) في الزجاج — كيما الكتالوج للأنواع Battante"""
    if w <= 10 or h <= 10:
        return
    _line(d, x, y, x + w, y + h, 1, GRAY)
    _line(d, x + w, y, x, y + h, 1, GRAY)


def _fleche_h(d, cx, cy, size=25, direction="right"):
    if direction == "right":
        _line(d, cx - size, cy, cx + size, cy, 2)
        _line(d, cx + size, cy, cx + size - 8, cy - 6, 2)
        _line(d, cx + size, cy, cx + size - 8, cy + 6, 2)
    else:
        _line(d, cx - size, cy, cx + size, cy, 2)
        _line(d, cx - size, cy, cx - size + 8, cy - 6, 2)
        _line(d, cx - size, cy, cx - size + 8, cy + 6, 2)


def _fleche_v(d, cx, cy, size=25, direction="down"):
    if direction == "down":
        _line(d, cx, cy - size, cx, cy + size, 2)
        _line(d, cx, cy + size, cx - 6, cy + size - 8, 2)
        _line(d, cx, cy + size, cx + 6, cy + size - 8, 2)
    else:
        _line(d, cx, cy - size, cx, cy + size, 2)
        _line(d, cx, cy - size, cx - 6, cy - size + 8, 2)
        _line(d, cx, cy - size, cx + 6, cy - size + 8, 2)


def _draw_dimensions(d, x0, y0, L, H):
    font = _font(22, True)
    dy = y0 - 35
    _line(d, x0, dy, x0 + L, dy, 1)
    _line(d, x0, dy - 6, x0, dy + 6, 1)
    _line(d, x0 + L, dy - 6, x0 + L, dy + 6, 1)
    _txt(d, x0 + L / 2, dy - 15, f"L = {L:.0f}", font)

    dx = x0 + L + 35
    _line(d, dx, y0, dx, y0 + H, 1)
    _line(d, dx - 6, y0, dx + 6, y0, 1)
    _line(d, dx - 6, y0 + H, dx + 6, y0 + H, 1)
    _txt(d, dx + 35, y0 + H / 2, f"H = {H:.0f}", font)


# ═══════════════════════════════════════════════════════════
# 26 دالة رسم — مطابقة للكتالوج
# ═══════════════════════════════════════════════════════════

# ─── 40 ELLIPSE (Battante) ───

def _draw_fixe(d, x0, y0, L, H):
    """Châssis fixe: إطار بسيط بلا X"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    _rect(d, x0 + f, y0 + f, L - 2 * f, H - 2 * f, 1)


def _draw_soufflet(d, x0, y0, L, H, opening_type="interieur"):
    """Châssis à soufflet: X في الوسط، فتحة من التحت (سهم للتحت)"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    ix, iy, iw, ih = x0 + f, y0 + f, L - 2 * f, H - 2 * f
    _rect(d, ix, iy, iw, ih, 1)
    _diag_x(d, ix, iy, iw, ih)
    # سهم للتحت في الوسط
    _fleche_v(d, ix + iw / 2, iy + ih / 2, size=20, direction="down")


def _draw_1v(d, x0, y0, L, H, opening_type="interieur"):
    """Fenêtre à la française 1vt: X في الوسط + سهم"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    ox, oy, ow, oh = x0 + f, y0 + f, L - 2 * f, H - 2 * f
    _rect(d, ox, oy, ow, oh, 2)
    _diag_x(d, ox, oy, ow, oh)
    _fleche_h(d, ox + ow / 2, oy + oh / 2 - 15, size=20,
              direction="right" if opening_type == "interieur" else "left")


def _draw_1v_gt(d, x0, y0, L, H, opening_type="interieur"):
    _draw_1v(d, x0, y0, L, H, opening_type)


def _draw_2v(d, x0, y0, L, H, opening_type="interieur"):
    """Fenêtre à la française 2vt: زوج كوادر، كل واحد فيه X + أسهم"""
    _rect(d, x0, y0, L, H, 2)
    cx = x0 + L / 2
    f = 25
    mid_w = 15
    ox1, oy1 = x0 + f, y0 + f
    ow1 = L / 2 - f - mid_w / 2
    oh1 = H - 2 * f
    _rect(d, ox1, oy1, ow1, oh1, 2)
    _diag_x(d, ox1, oy1, ow1, oh1)
    ox2 = cx + mid_w / 2
    _rect(d, ox2, oy1, ow1, oh1, 2)
    _diag_x(d, ox2, oy1, ow1, oh1)
    _rect(d, cx - mid_w / 2, y0 + f, mid_w, H - 2 * f, 2)
    _fleche_h(d, ox1 + ow1 / 2, oy1 + oh1 / 2 - 15, size=20, direction="right")
    _fleche_h(d, ox2 + ow1 / 2, oy1 + oh1 / 2 - 15, size=20, direction="left")


def _draw_2v_gt(d, x0, y0, L, H, opening_type="interieur"):
    _draw_2v(d, x0, y0, L, H, opening_type)


def _draw_ob_1v(d, x0, y0, L, H):
    """Chassis oscillo-battant 1vt: X + سهمين (Oscillo + Battant)"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    ox, oy, ow, oh = x0 + f, y0 + f, L - 2 * f, H - 2 * f
    _rect(d, ox, oy, ow, oh, 2)
    _diag_x(d, ox, oy, ow, oh)
    cx = ox + ow / 2
    cy = oy + oh / 2
    _line(d, cx - 20, cy, cx + 20, cy, 2)
    _line(d, cx, cy - 20, cx, cy + 20, 2)


def _draw_ob_2v(d, x0, y0, L, H):
    """Fenêtre à la française et oscillo-battante: كادر 1vt + كادر ob_1v"""
    _rect(d, x0, y0, L, H, 2)
    cx0 = x0 + L / 2
    f = 25
    mid_w = 15
    ox1, oy1 = x0 + f, y0 + f
    ow1 = L / 2 - f - mid_w / 2
    oh1 = H - 2 * f
    _rect(d, ox1, oy1, ow1, oh1, 2)
    _diag_x(d, ox1, oy1, ow1, oh1)
    _fleche_h(d, ox1 + ow1 / 2, oy1 + oh1 / 2 - 15, size=20, direction="right")
    ox2 = cx0 + mid_w / 2
    _rect(d, ox2, oy1, ow1, oh1, 2)
    _diag_x(d, ox2, oy1, ow1, oh1)
    cx = ox2 + ow1 / 2
    cy = oy1 + oh1 / 2
    _line(d, cx - 15, cy, cx + 15, cy, 2)
    _line(d, cx, cy - 15, cx, cy + 15, 2)
    _rect(d, cx0 - mid_w / 2, y0 + f, mid_w, H - 2 * f, 2)


def _draw_pf_1v(d, x0, y0, L, H, opening_type="interieur"):
    """Porte-Fenêtre 1vt: X + سهم + عتبة تحت"""
    _rect(d, x0, y0, L, H, 2)
    seuil_h = 20
    _rect(d, x0, y0 + H - seuil_h, L, seuil_h, 2)
    f = 25
    ox, oy = x0 + f, y0 + f
    ow = L - 2 * f
    oh = H - 2 * f - seuil_h
    _rect(d, ox, oy, ow, oh, 2)
    _diag_x(d, ox, oy, ow, oh)
    _fleche_h(d, ox + ow / 2, oy + oh / 2 - 15, size=20,
              direction="right" if opening_type == "interieur" else "left")


def _draw_pf_2v(d, x0, y0, L, H, opening_type="interieur"):
    """Porte-Fenêtre 2vt: زوج كوادر + X + عتبة تحت"""
    _rect(d, x0, y0, L, H, 2)
    seuil_h = 20
    _rect(d, x0, y0 + H - seuil_h, L, seuil_h, 2)
    f = 25
    mid_w = 15
    cx = x0 + L / 2
    ox1, oy1 = x0 + f, y0 + f
    ow1 = L / 2 - f - mid_w / 2
    oh1 = H - 2 * f - seuil_h
    _rect(d, ox1, oy1, ow1, oh1, 2)
    _diag_x(d, ox1, oy1, ow1, oh1)
    _fleche_h(d, ox1 + ow1 / 2, oy1 + oh1 / 2 - 15, size=20, direction="right")
    ox2 = cx + mid_w / 2
    _rect(d, ox2, oy1, ow1, oh1, 2)
    _diag_x(d, ox2, oy1, ow1, oh1)
    _fleche_h(d, ox2 + ow1 / 2, oy1 + oh1 / 2 - 15, size=20, direction="left")
    _rect(d, cx - mid_w / 2, y0 + f, mid_w, oh1, 2)


def _draw_porte_1v(d, x0, y0, L, H, opening_type="interieur"):
    """Porte 1 vantail: X + سهم"""
    _draw_pf_1v(d, x0, y0, L, H, opening_type)


def _draw_porte_2v(d, x0, y0, L, H, opening_type="interieur"):
    """Porte 2 vantaux: زوج كوادر + X + أسهم"""
    _draw_pf_2v(d, x0, y0, L, H, opening_type)


def _draw_vv_1v(d, x0, y0, L, H):
    """Porte va et vient 1 vantail: X + نقطتين (Pivot)"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    ox, oy, ow, oh = x0 + f, y0 + f, L - 2 * f, H - 2 * f
    _rect(d, ox, oy, ow, oh, 2)
    _diag_x(d, ox, oy, ow, oh)
    r = 6
    cx_mid = ox + ow / 2
    d.ellipse((cx_mid - r, oy + 15 - r, cx_mid + r, oy + 15 + r), fill=BLACK)
    d.ellipse((cx_mid - r, oy + oh - 15 - r, cx_mid + r, oy + oh - 15 + r), fill=BLACK)


def _draw_vv_2v(d, x0, y0, L, H):
    """Porte va et vient 2 vantaux: زوج كوادر + X + نقط"""
    _rect(d, x0, y0, L, H, 2)
    cx = x0 + L / 2
    f = 25
    mid_w = 10
    ox1, oy1 = x0 + f, y0 + f
    ow1 = L / 2 - f - mid_w / 2
    oh1 = H - 2 * f
    _rect(d, ox1, oy1, ow1, oh1, 2)
    _diag_x(d, ox1, oy1, ow1, oh1)
    ox2 = cx + mid_w / 2
    _rect(d, ox2, oy1, ow1, oh1, 2)
    _diag_x(d, ox2, oy1, ow1, oh1)
    _rect(d, cx - mid_w / 2, y0 + f, mid_w, H - 2 * f, 2)


# ─── Coulissante (EX60/EX45/SC68/67/TS60) ───

def _draw_coul_2v(d, x0, y0, L, H):
    """Fenêtre 2 vantaux: زوج كوادر + أسهم"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    rail_h = 10
    ix, iy = x0 + f, y0 + f
    iw, ih = L - 2 * f, H - 2 * f
    _line(d, ix, iy, ix + iw, iy, rail_h)
    mid_w = 10
    cx = x0 + L / 2
    ox1 = ix
    oy1 = iy + rail_h
    ow1 = L / 2 - f - mid_w / 2
    oh1 = ih - rail_h
    _rect(d, ox1, oy1, ow1, oh1, 2)
    ox2 = cx + mid_w / 2
    _rect(d, ox2, oy1, ow1, oh1, 2)
    _fleche_h(d, ox1 + ow1 / 2, oy1 + oh1 - 15, size=15, direction="right")
    _fleche_h(d, ox2 + ow1 / 2, oy1 + oh1 - 15, size=15, direction="left")


def _draw_coul_3v(d, x0, y0, L, H):
    """Fenêtre 3 vantaux O-O-O: كادر ثابت في الوسط + زوج كوادر يفتحو"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    rail_h = 10
    ix, iy = x0 + f, y0 + f
    iw, ih = L - 2 * f, H - 2 * f
    third_w = iw / 3
    v_h = ih - rail_h
    _rect(d, ix, iy, third_w, v_h, 1)  # Fixe
    _rect(d, ix + third_w, iy, third_w, v_h, 2)  # Ouvrant
    _rect(d, ix + 2 * third_w, iy, third_w, v_h, 2)  # Ouvrant
    _fleche_h(d, ix + third_w + third_w / 2, iy + v_h - 15, size=12, direction="right")
    _fleche_h(d, ix + 2 * third_w + third_w / 2, iy + v_h - 15, size=12, direction="left")


def _draw_coul_4v(d, x0, y0, L, H):
    """Fenêtre 4 vantaux O-O-O-O: 2 ثابتين + 2 يفتحو"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    rail_h = 10
    ix, iy = x0 + f, y0 + f
    iw, ih = L - 2 * f, H - 2 * f
    q_w = iw / 4
    v_h = ih - rail_h
    _rect(d, ix, iy, q_w, v_h, 1)  # Fixe
    _rect(d, ix + q_w, iy, q_w, v_h, 2)  # Ouvrant
    _rect(d, ix + 2 * q_w, iy, q_w, v_h, 2)  # Ouvrant
    _rect(d, ix + 3 * q_w, iy, q_w, v_h, 1)  # Fixe
    _fleche_h(d, ix + q_w + q_w / 2, iy + v_h - 15, size=12, direction="right")
    _fleche_h(d, ix + 2 * q_w + q_w / 2, iy + v_h - 15, size=12, direction="left")


def _draw_coul_2v_perim(d, x0, y0, L, H):
    """Fenêtre coulissante coupe périmétrale 2 vantaux"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    ix, iy = x0 + f, y0 + f
    iw, ih = L - 2 * f, H - 2 * f
    _rect(d, ix, iy, iw, ih, 2)
    cx = x0 + L / 2
    _rect(d, cx - 8, iy, 16, ih, 2)


def _draw_coul_pf_2v(d, x0, y0, L, H):
    """Porte-fenêtre 2 vantaux O-O: زوج كوادر + عتبة + أسهم"""
    _rect(d, x0, y0, L, H, 2)
    seuil_h = 20
    _rect(d, x0, y0 + H - seuil_h, L, seuil_h, 2)
    f = 25
    ix, iy = x0 + f, y0 + f
    ih = H - 2 * f - seuil_h
    mid_w = 10
    cx = x0 + L / 2
    ow1 = L / 2 - f - mid_w / 2
    _rect(d, ix, iy, ow1, ih, 2)
    _rect(d, cx + mid_w / 2, iy, ow1, ih, 2)
    _fleche_h(d, ix + ow1 / 2, iy + ih - 15, size=15, direction="right")
    _fleche_h(d, cx + mid_w / 2 + ow1 / 2, iy + ih - 15, size=15, direction="left")


def _draw_coul_pf_3v(d, x0, y0, L, H):
    """Porte-fenêtre 3 vantaux O-O-O"""
    _rect(d, x0, y0, L, H, 2)
    seuil_h = 20
    _rect(d, x0, y0 + H - seuil_h, L, seuil_h, 2)
    f = 25
    ix, iy = x0 + f, y0 + f
    ih = H - 2 * f - seuil_h
    third_w = (L - 2 * f) / 3
    _rect(d, ix, iy, third_w, ih, 1)
    _rect(d, ix + third_w, iy, third_w, ih, 2)
    _rect(d, ix + 2 * third_w, iy, third_w, ih, 2)


def _draw_coul_pf_4v(d, x0, y0, L, H):
    """Porte-fenêtre 4 vantaux O-O-O-O"""
    _rect(d, x0, y0, L, H, 2)
    seuil_h = 20
    _rect(d, x0, y0 + H - seuil_h, L, seuil_h, 2)
    f = 25
    ix, iy = x0 + f, y0 + f
    ih = H - 2 * f - seuil_h
    q_w = (L - 2 * f) / 4
    _rect(d, ix, iy, q_w, ih, 1)
    _rect(d, ix + q_w, iy, q_w, ih, 2)
    _rect(d, ix + 2 * q_w, iy, q_w, ih, 2)
    _rect(d, ix + 3 * q_w, iy, q_w, ih, 1)


def _draw_coul_imposte(d, x0, y0, L, H):
    """Fenêtre 2 vantaux avec imposte série EX45: كادر ثابت فوق + 2 كوادر تحت"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    imposte_h = (H - 2 * f) * 0.25
    _rect(d, x0 + f, y0 + f, L - 2 * f, imposte_h, 1)
    y_win = y0 + f + imposte_h + 8
    h_win = H - 2 * f - imposte_h - 8
    _draw_coul_2v(d, x0 + f, y_win, L - 2 * f, h_win)


def _draw_coul_allege(d, x0, y0, L, H):
    """Fenêtre 2 vantaux sur allège série EX45: 2 كوادر فوق + كادر ثابت تحت"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    allege_h = (H - 2 * f) * 0.25
    y_win = y0 + f
    h_win = H - 2 * f - allege_h - 8
    _draw_coul_2v(d, x0 + f, y_win, L - 2 * f, h_win)
    _rect(d, x0 + f, y0 + f + h_win + 8, L - 2 * f, allege_h, 1)


def _draw_coul_fixe(d, x0, y0, L, H):
    """Fenêtre 2 vantaux avec fixe série EX45: كادر ثابت في الجنب + 2 كوادر"""
    _rect(d, x0, y0, L, H, 2)
    f = 25
    fixe_w = (L - 2 * f) * 0.3
    y_win = y0 + f
    h_win = H - 2 * f
    _rect(d, x0 + f, y_win, fixe_w, h_win, 1)
    _draw_coul_2v(d, x0 + f + fixe_w + 8, y_win,
                  L - 2 * f - fixe_w - 8, h_win)


def _draw_galandage_1v(d, x0, y0, L, H):
    _rect(d, x0, y0, L, H, 2)
    f = 25
    mid = L / 2
    ox = x0 + f
    oy = y0 + f
    ow = mid - f
    oh = H - 2 * f
    _rect(d, ox, oy, ow, oh, 2)
    _diag_x(d, ox, oy, ow, oh)


def _draw_galandage_2v(d, x0, y0, L, H):
    _rect(d, x0, y0, L, H, 2)
    f = 25
    mid = L / 2
    ox = x0 + f
    oy = y0 + f
    ow = mid - f
    oh = H - 2 * f
    _rect(d, ox, oy, ow, oh, 2)
    _diag_x(d, ox, oy, ow, oh)
    _rect(d, ox + ow + 6, oy, ow - 6, oh, 2)


def _draw_couvre_3c(d, x0, y0, L, H):
    _rect(d, x0, y0, L, H, 2)
    f = 25
    _rect(d, x0 + f, y0 + f, L - 2 * f, H - 2 * f, 2)
    cj = 10
    _rect(d, x0 + f, y0 + f, L - 2 * f, cj, 1)
    _rect(d, x0 + f, y0 + f, cj, H - 2 * f, 1)
    _rect(d, x0 + L - f - cj, y0 + f, cj, H - 2 * f, 1)


def _draw_couvre_4c(d, x0, y0, L, H):
    _rect(d, x0, y0, L, H, 2)
    f = 25
    _rect(d, x0 + f, y0 + f, L - 2 * f, H - 2 * f, 2)
    cj = 10
    _rect(d, x0 + f, y0 + f, L - 2 * f, cj, 1)
    _rect(d, x0 + f, y0 + H - f - cj, L - 2 * f, cj, 1)
    _rect(d, x0 + f, y0 + f, cj, H - 2 * f, 1)
    _rect(d, x0 + L - f - cj, y0 + f, cj, H - 2 * f, 1)


# ═══════════════════════════════════════════════════════════
# جدول الأنظمة والأنواع
# ═══════════════════════════════════════════════════════════
SYSTEM_TYPES = {
    "40 ELLIPSE": {
        "F1V_LA_V1": "1v", "F1V_LA_V2": "1v", "F2V_LD": "2v",
        "FS_LA": "soufflet", "FS_LD": "soufflet",
        "PB1V_LA": "pf_1v", "PB1V_LD": "pf_1v", "PB2V_LA": "pf_2v",
        "PF1V_LA": "pf_1v", "PF1V_LD": "pf_1v",
        "PF2V_LA": "pf_2v", "PF2V_LD": "pf_2v", "PVV2V_LD": "vv_2v",
    },
    "EX60 PRESTIGE": {
        "F2V_LA": "coul_2v", "F3V_LA": "coul_3v", "F4V_LA": "coul_4v",
        "F2V_LD": "coul_2v", "F3V_LD": "coul_3v", "F4V_LD": "coul_4v",
        "F3V_3R_LD": "coul_3v", "F4V_2R_LD": "coul_4v", "F6V_LD": "coul_4v",
        "PF2V_LA": "coul_pf_2v", "PF3V_LA": "coul_pf_3v",
        "PF2V_LD": "coul_pf_2v", "PF3V_LD": "coul_pf_3v",
        "PF4V_LD": "coul_pf_4v", "PF6V_LD": "coul_pf_4v",
        "SL_F2V_LA": "coul_2v", "SL_F2V_LD": "coul_2v",
        "SL_PF2V_LD": "coul_pf_2v", "GAL2V_LA": "galandage_2v",
    },
    "SC68": {
        "F2V_DROITE": "coul_2v", "F2V_PERIM": "coul_2v_perim",
        "F3V_3R_DROITE": "coul_3v", "F3V_3R_PERIM": "coul_3v",
        "F3V_3R_RENF": "coul_3v",
        "COUVRE_JOINT_3C": "couvre_3c", "COUVRE_JOINT_4C": "couvre_4c",
    },
    "SB40": {
        "FEN_1V": "1v", "FEN_1V_GT": "1v_gt",
        "FEN_2V": "2v", "FEN_2V_GT": "2v_gt",
        "FEN_OB_1V": "ob_1v", "FEN_OB_2V": "ob_2v",
        "PORTE_1V_INT_COMPL": "porte_1v",
        "PORTE_1V_EXT_COMPL": "porte_1v",
        "PORTE_1V_INT_PLINTHE": "porte_1v",
        "PORTE_1V_EXT_PLINTHE": "porte_1v",
        "PORTE_2V_INT_COMPL": "porte_2v",
        "PORTE_2V_INT_COMPL_TUB": "porte_2v",
        "PORTE_2V_EXT_COMPL": "porte_2v",
        "PORTE_2V_INT_PLINTHE": "porte_2v",
        "PORTE_2V_EXT_PLINTHE": "porte_2v",
        "PORTE_1V_FIXE_EXT": "pf_1v",
        "COUVRE_JOINT_3C": "couvre_3c", "COUVRE_JOINT_4C": "couvre_4c",
    },
    "67 ELLIPSE": {
        "F2V_LA": "coul_2v", "F2V_LA_OPT2": "coul_2v",
        "F3V_LA": "coul_3v", "F4V_LA": "coul_4v",
        "PF2V_LA": "coul_pf_2v", "PF3V_LA": "coul_pf_3v",
        "F2V_40": "coul_2v", "F2V_LD": "coul_2v",
        "F3V_LD": "coul_3v", "F4V_LD": "coul_4v", "F3V_3R_LD": "coul_3v",
        "PF2V_LD": "coul_pf_2v", "PF3V_LD": "coul_pf_3v", "PF4V_LD": "coul_pf_4v",
        "GAL1V_LA": "galandage_1v", "GAL2V_LA": "galandage_2v",
    },
    "EX45 PRESTIGE": {
        "FF1V_LA": "1v", "FF2V_LA": "2v", "FF2V_LD": "2v",
        "FS_LA": "soufflet", "FS_LD": "soufflet", "FP_LA": "ob_1v",
        "PFF1V_LA": "pf_1v", "PFF1V_LD": "pf_1v",
        "PFF2V_LA": "pf_2v", "PFF2V_LD": "pf_2v",
        "P1V_LA": "porte_1v", "P2V_LA": "porte_2v", "P2V_LD": "porte_2v",
        "PVV1V_LA": "vv_1v", "PVV1V_LA_V2": "vv_1v",
        "PVV2V_LA": "vv_2v", "PVV2V_LA_V2": "vv_2v",
    },
    "TW60 CONFORT": {
        "FF1V_LA": "1v", "FF2V_LA": "2v", "FS_LA": "soufflet",
        "PFF1V_LA": "pf_1v", "PFF2V_LA": "pf_2v",
        "FF1V_LD": "1v", "FF2V_LD": "2v", "FS_LD": "soufflet",
        "PFF1V_LD": "pf_1v", "PFF2V_LD": "pf_2v", "FF1V_OC": "ob_1v",
    },
    "TS60 CONFORT": {
        "F2V_LD": "coul_2v", "F3V_LD": "coul_3v", "F4V_LD": "coul_4v",
        "PF2V_LD": "coul_pf_2v", "PF3V_LD": "coul_pf_3v",
        "PF4V_LD": "coul_pf_4v", "PF6V_LD": "coul_pf_4v",
        "F2V_LA": "coul_2v", "F3V_LA": "coul_3v", "F4V_LA": "coul_4v",
        "F3V_3R_LA": "coul_3v", "F6V_LA": "coul_4v",
        "GAL1V": "galandage_1v", "GAL2V": "galandage_2v",
        "PF_ANGLE": "coul_pf_2v",
    },
    "TPR16": {},
}


def _get_kind(system_name, type_code):
    if not system_name or not type_code:
        return "1v"
    sys_info = SYSTEM_TYPES.get(system_name, {})
    return sys_info.get(type_code, "1v")


# ═══════════════════════════════════════════════════════════
# render_schema_png — الدالة الرئيسية
# ═══════════════════════════════════════════════════════════
def render_schema_png(L, H, opening_type="interieur",
                       type_code=None, system_name=None, **kwargs):
    margin = 150
    W = int(L + 2 * margin)
    Hh = int(H + 2 * margin + 80)

    img = Image.new("RGB", (W, Hh), WHITE)
    d = ImageDraw.Draw(img)

    x0 = margin
    y0 = margin

    kind = _get_kind(system_name, type_code)

    drawer = {
        "fixe":          lambda: _draw_fixe(d, x0, y0, L, H),
        "soufflet":      lambda: _draw_soufflet(d, x0, y0, L, H, opening_type),
        "1v":            lambda: _draw_1v(d, x0, y0, L, H, opening_type),
        "1v_gt":         lambda: _draw_1v_gt(d, x0, y0, L, H, opening_type),
        "2v":            lambda: _draw_2v(d, x0, y0, L, H, opening_type),
        "2v_gt":         lambda: _draw_2v_gt(d, x0, y0, L, H, opening_type),
        "ob_1v":         lambda: _draw_ob_1v(d, x0, y0, L, H),
        "ob_2v":         lambda: _draw_ob_2v(d, x0, y0, L, H),
        "pf_1v":         lambda: _draw_pf_1v(d, x0, y0, L, H, opening_type),
        "pf_2v":         lambda: _draw_pf_2v(d, x0, y0, L, H, opening_type),
        "porte_1v":      lambda: _draw_porte_1v(d, x0, y0, L, H, opening_type),
        "porte_2v":      lambda: _draw_porte_2v(d, x0, y0, L, H, opening_type),
        "vv_1v":         lambda: _draw_vv_1v(d, x0, y0, L, H),
        "vv_2v":         lambda: _draw_vv_2v(d, x0, y0, L, H),
        "coul_2v":       lambda: _draw_coul_2v(d, x0, y0, L, H),
        "coul_3v":       lambda: _draw_coul_3v(d, x0, y0, L, H),
        "coul_4v":       lambda: _draw_coul_4v(d, x0, y0, L, H),
        "coul_2v_perim": lambda: _draw_coul_2v_perim(d, x0, y0, L, H),
        "coul_pf_2v":    lambda: _draw_coul_pf_2v(d, x0, y0, L, H),
        "coul_pf_3v":    lambda: _draw_coul_pf_3v(d, x0, y0, L, H),
        "coul_pf_4v":    lambda: _draw_coul_pf_4v(d, x0, y0, L, H),
        "coul_imposte":  lambda: _draw_coul_imposte(d, x0, y0, L, H),
        "coul_allege":   lambda: _draw_coul_allege(d, x0, y0, L, H),
        "coul_fixe":     lambda: _draw_coul_fixe(d, x0, y0, L, H),
        "galandage_1v":  lambda: _draw_galandage_1v(d, x0, y0, L, H),
        "galandage_2v":  lambda: _draw_galandage_2v(d, x0, y0, L, H),
        "couvre_3c":     lambda: _draw_couvre_3c(d, x0, y0, L, H),
        "couvre_4c":     lambda: _draw_couvre_4c(d, x0, y0, L, H),
    }

    drawer.get(kind, lambda: _draw_1v(d, x0, y0, L, H, opening_type))()

    _draw_dimensions(d, x0, y0, L, H)

    out = BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()