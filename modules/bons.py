"""توليد الـ Bons كصور PNG."""
from datetime import datetime, timedelta, timezone
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from config import COMPANY, CURRENCY, FONTS_DIR, LOGO_FILE


def svg_to_png(svg_string: str, output_width: int = 500) -> bytes:
    """يحوّل SVG → PNG."""
    try:
        import cairosvg
        return cairosvg.svg2png(
            bytestring=svg_string.encode("utf-8"),
            output_width=output_width,
        )
    except (ImportError, OSError, ValueError):
        return b""


FONT_CANDIDATES = [
    (FONTS_DIR / "Cairo.ttf", FONTS_DIR / "Cairo.ttf"),
    (Path(r"C:\Windows\Fonts\arialbd.ttf"),
     Path(r"C:\Windows\Fonts\arial.ttf")),
    (Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
     Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")),
]


def get_font(size: int, bold: bool = False):
    for bold_path, reg_path in FONT_CANDIDATES:
        chosen = bold_path if bold else reg_path
        if chosen.exists():
            try:
                return ImageFont.truetype(str(chosen), size)
            except OSError:
                continue
    return ImageFont.load_default()


def today_date():
    return datetime.now(tz=timezone.utc).date()


# ═══════════════════════════════════════════════════════════
# Désignation حسب Réf
# ═══════════════════════════════════════════════════════════
def get_designation(ref):
    ref = str(ref).upper().strip()

    if ref.startswith("40B"):
        if ref in ("40B110", "40B130"):
            return "Dormant"
        if ref in ("40B211", "40B221", "40B222"):
            return "Ouvrant"
        if ref in ("40B230", "40B320", "40B330"):
            return "Traverse"
        if ref in ("40B510", "40B520", "40B530"):
            return "Parclose"
        if ref == "40B540":
            return "Seuil"
        return "Profilé SB40"

    if ref.startswith("68C"):
        if ref in ("68C110", "68C115"):
            return "Dormant 2 rails"
        if ref == "68C120":
            return "Dormant 3 rails"
        if ref == "68C100":
            return "Rail"
        if ref in ("68C210", "68C220", "68C223", "68C230"):
            return "Traverse"
        if ref == "68C240":
            return "Parclose"
        if ref == "68C260":
            return "Montant ouvrant"
        if ref == "68C265":
            return "Renfort espagnolette"
        return "Profilé SC68"

    if ref.startswith("40 "):
        if ref in ("40 402", "40 407", "40 408"):
            return "Dormant"
        if ref in ("40 401", "40 403", "40 100", "40 150"):
            return "Ouvrant"
        if ref in ("40 410", "40 411", "40 139"):
            return "Parclose"
        if ref == "40 107":
            return "Tringle"
        if ref == "40 108":
            return "Rejet d'eau"
        if ref in ("40 104", "40 121", "40 112"):
            return "Traverse"
        if ref in ("40 131", "40 161"):
            return "Seuil"
        if ref == "40 154":
            return "Socle"
        return "Profilé 40 ELLIPSE"

    if ref.startswith("67 "):
        if ref.startswith("67 1"):
            return "Dormant"
        if ref.startswith("67 2"):
            return "Ouvrant"
        if ref.startswith("67 N"):
            return "Joint"
        return "Profilé 67 ELLIPSE"

    if ref.startswith("EX45"):
        if ref in ("EX45 1125", "EX45 1126", "EX45 1132"):
            return "Dormant"
        if ref.startswith(("EX45 121", "EX45 122")):
            return "Ouvrant"
        if ref.startswith("EX45 131"):
            return "Parclose"
        if ref in ("EX45 1115", "EX45 1116"):
            return "Seuil"
        if ref == "EX45 1114":
            return "Socle"
        return "Profilé EX45"

    if ref.startswith("EX60"):
        if ref in ("EX60 2117", "EX60 2118", "EX60 2119",
                   "EX60 2121", "EX60 2122", "EX60 2123"):
            return "Dormant 2 rails"
        if ref == "EX60 2126":
            return "Dormant 3 rails"
        if ref.startswith("EX60 221"):
            return "Montant/Traverse"
        if ref.startswith("EX60 231"):
            return "Rejet d'eau"
        return "Profilé EX60"

    if ref.startswith("TW60"):
        if ref in ("TW60 3126", "TW60 3135"):
            return "Dormant"
        if ref in ("TW60 3210", "TW60 3216", "TW60 3230", "TW60 3236"):
            return "Ouvrant"
        if ref == "TW60 3140":
            return "Traverse 72mm"
        if ref == "TW60 3171":
            return "Parclose ouvrant caché"
        if ref == "TW60 3167":
            return "Seuil"
        return "Profilé TW60"

    if ref.startswith("TS60"):
        if ref in ("TS60 4125", "TS60 4130", "TS60 4135",
                   "TS60 4145", "TS60 4150"):
            return "Dormant"
        if ref in ("TS60 4210", "TS60 4220", "TS60 4230",
                   "TS60 4250", "TS60 4260", "TS60 4270", "TS60 4280"):
            return "Ouvrant"
        if ref in ("TS60 4271", "TS60 4272"):
            return "Profil Galandage"
        if ref == "TS60 4170":
            return "Dormant Galandage"
        return "Profilé TS60"

    if ref.startswith("16 "):
        if ref == "16 101":
            return "Dormant"
        if ref in ("16 102", "16 104", "16 105"):
            return "Traverse"
        if ref == "16 108":
            return "Parclose"
        return "Profilé TPR16"

    if "voir" in ref.lower():
        return "Voir catalogue"

    if ref == "VITRAGE":
        return "Vitrage"

    return ref


def _draw_header(draw, width, title, subtitle=""):
    navy = "#1e3a5f"
    light_blue = "#2d7fb8"
    grey = "#526273"

    regular = get_font(22)
    bold_sm = get_font(26, bold=True)
    bold = get_font(36, bold=True)
    title_font = get_font(48, bold=True)

    draw.rectangle((0, 0, width, 14), fill=navy)
    draw.rectangle((0, 14, width, 22), fill=light_blue)

    if LOGO_FILE.exists():
        try:
            logo = Image.open(LOGO_FILE).convert("RGBA")
            logo_h = 120
            ratio = logo_h / logo.height
            logo_w = int(logo.width * ratio)
            logo = logo.resize((logo_w, logo_h), Image.LANCZOS)
            draw._image.paste(logo, (40, 50), logo)
        except (OSError, ValueError):
            _draw_logo_text(draw, 60, 60, title_font, bold_sm, navy, light_blue)
    else:
        _draw_logo_text(draw, 60, 60, title_font, bold_sm, navy, light_blue)

    draw.text((width - 620, 50), title, font=bold, fill=navy)
    if subtitle:
        draw.text((width - 620, 100), subtitle, font=bold_sm, fill=grey)

    draw.text((width - 620, 150),
              f"Tel : {COMPANY['phone']}", font=regular, fill=grey)
    draw.text((width - 620, 180),
              f"Email : {COMPANY['email']}", font=regular, fill=grey)
    draw.text((width - 620, 210),
              f"Adresse : {COMPANY['address']}", font=regular, fill=grey)

    draw.line((40, 270, width - 40, 270), fill=navy, width=3)


def _draw_logo_text(draw, x, y, title_font, bold_sm, navy, light_blue):
    draw.text((x, y), "ALUBL", font=title_font, fill=navy)
    draw.text((x, y + 60), "Aluminium & PVC", font=bold_sm, fill=light_blue)


# ═══════════════════════════════════════════════════════════
# جدول Débitage
# ═══════════════════════════════════════════════════════════
def _draw_debitage_table(draw, x_start, y_start, width, debitage, vitrage):
    navy = "#1e3a5f"
    white = "#ffffff"
    dark = "#172033"

    small = get_font(18)
    bold_sm = get_font(20, bold=True)

    col_ref = x_start + 20
    col_des = x_start + 200
    col_formule = x_start + 450
    col_coupe = x_start + 750
    col_qte = x_start + width - 100

    row_h = 40

    draw.rectangle(
        (x_start, y_start, x_start + width, y_start + row_h),
        fill=navy,
    )
    draw.text((col_ref, y_start + 10), "Réf",
              font=bold_sm, fill=white)
    draw.text((col_des, y_start + 10), "Désignation",
              font=bold_sm, fill=white)
    draw.text((col_formule, y_start + 10), "Formule",
              font=bold_sm, fill=white)
    draw.text((col_coupe, y_start + 10), "Coupe (mm)",
              font=bold_sm, fill=white)
    draw.text((col_qte, y_start + 10), "Qté",
              font=bold_sm, fill=white)

    y = y_start + row_h
    for idx, row in enumerate(debitage):
        if len(row) == 4:
            ref, formule, coupe, qte = row
        elif len(row) == 3:
            ref, formule, qte = row
            coupe = "-"
        elif len(row) == 5:
            ref = row[0]
            formule = row[2] if len(row) > 2 else "-"
            coupe = row[3] if len(row) > 3 else "-"
            qte = row[4] if len(row) > 4 else 0
        else:
            ref = str(row[0]) if row else ""
            formule = "-"
            coupe = "-"
            qte = 0

        designation = get_designation(ref)

        bg = "#eaf3fb" if idx % 2 == 0 else white
        draw.rectangle(
            (x_start, y, x_start + width, y + row_h),
            fill=bg,
            outline="#dbe4f0",
        )
        draw.text((col_ref, y + 10), str(ref),
                  font=small, fill=navy)
        draw.text((col_des, y + 10), designation,
                  font=small, fill="#168b55")
        draw.text((col_formule, y + 10), str(formule),
                  font=small, fill=dark)
        draw.text((col_coupe, y + 10), str(coupe),
                  font=small, fill="#dc2626")
        draw.text((col_qte, y + 10), str(qte),
                  font=small, fill="#dc2626")
        y += row_h

    bg = "#e0f2fe"
    draw.rectangle(
        (x_start, y, x_start + width, y + row_h),
        fill=bg,
        outline="#dbe4f0",
    )
    draw.text((col_ref, y + 10), "Vitrage", font=small, fill=navy)
    draw.text((col_des, y + 10), "Vitrage", font=small, fill="#168b55")
    draw.text((col_formule, y + 10),
              vitrage.get("formule", ""), font=small, fill=dark)
    draw.text((col_coupe, y + 10),
              vitrage.get("coupe", "-"), font=small, fill="#dc2626")
    draw.text((col_qte, y + 10),
              str(vitrage.get("quantite", 0)), font=small, fill="#dc2626")
    y += row_h

    return y


def _draw_accessories_table(draw, x_start, y_start, width, accessories):
    navy = "#1e3a5f"
    light_blue = "#eaf3fb"
    white = "#ffffff"
    dark = "#172033"

    small = get_font(18)
    bold_sm = get_font(20, bold=True)

    col_ref = x_start + 20
    col_des = x_start + 220
    col_un = x_start + width - 180
    col_qte = x_start + width - 100

    row_h = 36

    draw.rectangle(
        (x_start, y_start, x_start + width, y_start + row_h),
        fill=navy,
    )
    draw.text((col_ref, y_start + 8), "Réf",
              font=bold_sm, fill=white)
    draw.text((col_des, y_start + 8), "Acc + Joints",
              font=bold_sm, fill=white)
    draw.text((col_un, y_start + 8), "UN",
              font=bold_sm, fill=white)
    draw.text((col_qte, y_start + 8), "QTE",
              font=bold_sm, fill=white)

    y = y_start + row_h
    for idx, row in enumerate(accessories):
        if len(row) == 4:
            ref, designation, unite, qte = row
        elif len(row) == 3:
            ref, designation, qte = row
            unite = "pce"
        else:
            ref = str(row[0]) if row else ""
            designation = "-"
            unite = "pce"
            qte = 0

        bg = light_blue if idx % 2 == 0 else white
        draw.rectangle(
            (x_start, y, x_start + width, y + row_h),
            fill=bg,
            outline="#dbe4f0",
        )
        draw.text((col_ref, y + 8), str(ref),
                  font=small, fill=navy)
        draw.text((col_des, y + 8), str(designation),
                  font=small, fill=dark)
        draw.text((col_un, y + 8), str(unite),
                  font=small, fill=dark)
        draw.text((col_qte, y + 8), str(qte),
                  font=small, fill="#dc2626")
        y += row_h

    return y


# ═══════════════════════════════════════════════════════════
# BON DEVIS — كل الـ Devis تاع الزبون في جدول وحد
# ═══════════════════════════════════════════════════════════
def make_bon_devis(
    customer_name,
    customer_phone,
    customer_address,
    rows,
    total,
    discount=0,
    system_name=None,
    type_code=None,
    L_mm=None,
    H_mm=None,
    opening_type="interieur",
) -> bytes:
    """Bon Devis للزبون — كل الـ Devis في جدول وحد."""
    width = 1400
    height = 1200 + max(len(rows), 1) * 70

    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw._image = img

    regular = get_font(26)
    small = get_font(22)
    bold = get_font(32, bold=True)
    bold_lg = get_font(42, bold=True)

    navy = "#1e3a5f"
    grey = "#526273"
    white = "#ffffff"

    _draw_header(draw, width, "BON DEVIS", "Facture proforma")

    # ═══ 1. معلومات الزبون ═══
    y = 320
    draw.text((60, y), f"Client : {customer_name}",
              font=bold, fill=navy)
    draw.text((60, y + 50), f"Telephone : {customer_phone}",
              font=regular, fill=grey)
    draw.text((60, y + 95), f"Adresse : {customer_address}",
              font=regular, fill=grey)

    today = today_date()
    valid_until = today + timedelta(days=COMPANY["validity_days"])
    draw.text((width - 500, y),
              f"Date : {today.strftime('%d/%m/%Y')}",
              font=regular, fill=grey)
    draw.text((width - 500, y + 45),
              f"Validite : {COMPANY['validity_days']} jours",
              font=small, fill="#dc2626")
    draw.text((width - 500, y + 85),
              f"(jusqu'au {valid_until.strftime('%d/%m/%Y')})",
              font=small, fill="#dc2626")

    # ═══ 2. جدول DETAIL ═══
    y_table = 520
    draw.text((60, y_table), "DETAIL:",
              font=bold_lg, fill=navy)
    y_table += 60

    columns = [60, 200, 500, 800, 1050, 1230]
    headers = ["#", "Produit", "Dimensions", "Type", "Qté", "Total"]

    for i, (x, header) in enumerate(zip(columns, headers)):
        x_end = columns[i + 1] if i + 1 < len(columns) else width - 60
        draw.rectangle((x, y_table, x_end, y_table + 60),
                       fill=navy)
        draw.text((x + 15, y_table + 18), header,
                  font=small, fill=white)

    y_table += 60

    # ✅ نعرضو كل سجل في سطر
    for idx, row in enumerate(rows):
        sys_name = str(row.get("system_name", "") or "")
        typ_code = str(row.get("type_code", "") or "")
        w_cm = float(row.get("width_cm", 0))
        h_cm = float(row.get("height_cm", 0))
        qty = float(row.get("qty", 1))
        tot = float(row.get("total", 0))

        values = [
            str(idx + 1),
            sys_name or "—",
            f"{w_cm * 10:.0f} × {h_cm * 10:.0f} mm",
            typ_code or "—",
            f"{qty:g}",
            f"{tot:,.2f} {CURRENCY}",
        ]

        bg = "#eaf3fb" if idx % 2 == 0 else white
        draw.rectangle(
            (60, y_table, width - 60, y_table + 60),
            fill=bg,
            outline="#dbe4f0",
        )
        for x, value in zip(columns, values):
            draw.text((x + 15, y_table + 20), str(value),
                      font=small, fill="#172033")
        y_table += 60

    # ═══ 3. المجموع ═══
    total_y = y_table + 40
    if discount > 0:
        draw.text((width - 500, total_y),
                  f"Sous-total : {total:,.2f} {CURRENCY}",
                  font=regular, fill=grey)
        draw.text((width - 500, total_y + 45),
                  f"Remise : -{discount:,.2f} {CURRENCY}",
                  font=regular, fill="#dc2626")
        draw.text((width - 500, total_y + 105),
                  f"TOTAL : {total - discount:,.2f} {CURRENCY}",
                  font=bold_lg, fill=navy)
    else:
        draw.text((width - 500, total_y + 40),
                  f"TOTAL : {total:,.2f} {CURRENCY}",
                  font=bold_lg, fill=navy)

    draw.line((60, height - 150, width - 60, height - 150),
              fill=navy, width=2)
    draw.text((60, height - 130),
              "Merci pour votre confiance",
              font=bold, fill=navy)
    draw.text((60, height - 90),
              f"Validite : {COMPANY['validity_days']} jours",
              font=small, fill=grey)

    out = BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()


# ═══════════════════════════════════════════════════════════
# ORDRE DE FABRICATION
# ═══════════════════════════════════════════════════════════
def make_ordre_fabrication(
    employee,
    product_type,
    L_mm,
    H_mm,
    details: dict,
    notes: str = "",
    schema_png: bytes | None = None,
) -> bytes:
    width = 1400
    height = 2200

    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw._image = img

    regular = get_font(24)
    bold = get_font(28, bold=True)
    bold_lg = get_font(34, bold=True)

    navy = "#1e3a5f"
    grey = "#526273"

    _draw_header(draw, width, "ORDRE DE FABRICATION",
                 "Plan de fabrication")

    y_schema = 320
    if schema_png:
        try:
            schema_img = Image.open(BytesIO(schema_png)).convert("RGBA")
            schema_w = 500
            ratio = schema_w / schema_img.width
            schema_h = int(schema_img.height * ratio)
            schema_img = schema_img.resize(
                (schema_w, schema_h), Image.LANCZOS
            )
            img.paste(schema_img,
                      (width - schema_w - 60, y_schema + 40),
                      schema_img)
            draw.text((width - schema_w - 60, y_schema),
                      "SCHEMA:", font=bold, fill=navy)
        except (OSError, ValueError):
            pass

    y = 320
    draw.text((60, y), f"Employe : {employee}",
              font=bold, fill=navy)
    draw.text((60, y + 45), f"Produit : {product_type}",
              font=regular, fill=grey)
    draw.text((60, y + 85),
              f"Dimensions : {L_mm:.0f} x {H_mm:.0f} mm",
              font=regular, fill=grey)

    y_table = 620
    draw.text((60, y_table), "DEBITAGE:",
              font=bold_lg, fill=navy)
    y_table = _draw_debitage_table(
        draw, 60, y_table + 50, width - 120,
        details["debitage"], details["vitrage"],
    )

    y_acc = y_table + 40
    draw.text((60, y_acc), "FOURNITURES:",
              font=bold_lg, fill=navy)
    y_acc = _draw_accessories_table(
        draw, 60, y_acc + 50, width - 120,
        details["accessories"],
    )

    y_notes = y_acc + 40
    draw.text((60, y_notes), "NOTES:",
              font=bold_lg, fill=navy)
    draw.text((80, y_notes + 55), notes or "-",
              font=regular, fill=grey)

    draw.line((width - 500, height - 150, width - 60, height - 150),
              fill=navy, width=2)
    draw.text((width - 500, height - 130),
              "Signature employe :",
              font=get_font(20), fill=grey)

    out = BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()


# ═══════════════════════════════════════════════════════════
# BON ACHAT
# ═══════════════════════════════════════════════════════════
def make_bon_achat(
    supplier,
    supplier_phone,
    invoice_no,
    items: list,
    notes: str = "",
) -> bytes:
    width, row_height = 1400, 100
    height = 1000 + max(len(items), 1) * row_height

    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    draw._image = img

    regular = get_font(26)
    small = get_font(22)
    bold = get_font(32, bold=True)
    bold_lg = get_font(42, bold=True)

    navy = "#1e3a5f"
    light_blue = "#eaf3fb"
    grey = "#526273"

    _draw_header(draw, width, "BON D'ACHAT", "Marchandise")

    y = 320
    draw.text((60, y), f"Fournisseur : {supplier}",
              font=bold, fill=navy)
    draw.text((60, y + 50), f"Telephone : {supplier_phone}",
              font=regular, fill=grey)
    draw.text((width - 500, y),
              f"Date : {today_date().strftime('%d/%m/%Y')}",
              font=regular, fill=grey)
    if invoice_no:
        draw.text((width - 500, y + 45),
                  f"Facture N : {invoice_no}",
                  font=regular, fill=grey)

    table_top = 510
    columns = [60, 340, 600, 760, 940, 1140, 1290]
    headers = ["#", "Article", "Unite", "Qte",
               "Prix achat", "Prix vente", "Total"]
    for i, (x, header) in enumerate(zip(columns, headers)):
        x_end = columns[i + 1] if i + 1 < len(columns) else width - 60
        draw.rectangle((x, table_top, x_end, table_top + 60),
                       fill=light_blue)
        draw.text((x + 8, table_top + 18), header,
                  font=small, fill=navy)

    total_buy = 0.0
    total_sell = 0.0

    for idx, it in enumerate(items):
        y = table_top + 60 + idx * row_height
        qty = float(it.get("qty", 0))
        pb = float(it.get("price_buy", 0))
        ps = float(it.get("price_sell", 0))
        tb = qty * pb
        ts = qty * ps
        total_buy += tb
        total_sell += ts

        values = [
            str(idx + 1),
            str(it.get("item", "")),
            str(it.get("unit", "")),
            f"{qty:g}",
            f"{pb:,.0f}",
            f"{ps:,.0f}",
            f"{tb:,.2f}",
        ]
        for x, v in zip(columns, values):
            draw.text((x + 8, y + 30), v,
                      font=small, fill="#172033")
        draw.line((60, y + row_height, width - 60, y + row_height),
                  fill="#dbe4f0", width=2)

    profit = total_sell - total_buy
    ty = table_top + 80 + len(items) * row_height
    draw.text((width - 500, ty),
              f"Total achat : {total_buy:,.2f} {CURRENCY}",
              font=bold, fill=navy)
    draw.text((width - 500, ty + 50),
              f"Total vente : {total_sell:,.2f} {CURRENCY}",
              font=bold, fill="#168b55")
    draw.text((width - 500, ty + 110),
              f"Benefice : {profit:,.2f} {CURRENCY}",
              font=bold_lg, fill="#168b55")

    out = BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()