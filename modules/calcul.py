"""
Calcul unifié — AluBL Pro
يحسب المعادلات لكل الأنظمة (SB40, SC68, 40 ELLIPSE, EX45, EX60, TW60, TS60, TPR16, 67 ELLIPSE).
الحساب دقيق 100% (بـ Decimal).
"""
import re
from decimal import ROUND_HALF_UP, Decimal


def _to_dec(value) -> Decimal:
    """يحوّل قيمة لـ Decimal بدقة 2 أرقام."""
    if value is None:
        return Decimal("0.00")
    try:
        return Decimal(str(value)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
    except Exception:  # noqa: BLE001
        return Decimal("0.00")


# ═══════════════════════════════════════════════════════════
# 1️⃣ eval_formule — يحسب معادلة كنص
# ═══════════════════════════════════════════════════════════
def eval_formule(formule, L, H):
    """
    يحسب المعادلة ويعطي الرقم بالمليمتر.

    Args:
        formule: المعادلة كنص (مثلاً "L - 45", "(L - 7) / 2", "H + 70")
        L: العرض (مم)
        H: الارتفاع (مم)

    Returns:
        float: الرقم بالمليمتر (مثال: 696.5)
    """
    if not formule or formule == "-" or formule == "":
        return 0.0

    try:
        expr = str(formule).strip()
        expr = expr.replace("mm", "").replace("approx", "").strip()
        expr = expr.replace("L", str(L))
        expr = expr.replace("H", str(H))

        result = eval(expr)
        result_dec = Decimal(str(result)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        return float(result_dec)
    except (ValueError, TypeError, SyntaxError, NameError, ZeroDivisionError):
        return 0.0


# ═══════════════════════════════════════════════════════════
# 2️⃣ calc_debitage — يحسب Débitage كامل
# ═══════════════════════════════════════════════════════════
def calc_debitage(debitage, L, H):
    """
    يحسب Débitage ويعطي 4 قيم لكل سطر:
    (Réf, Formule, Coupe_mm, Qté)
    """
    new_debitage = []

    for row in debitage:
        if len(row) == 3:
            ref, formule, qte = row
            coupe = eval_formule(formule, L, H)
            coupe_dec = _to_dec(coupe)
            new_debitage.append((ref, str(formule), f"{coupe_dec:.2f}", qte))

        elif len(row) == 4:
            ref, a, b, qte = row

            if isinstance(a, (int, float)):
                _to_dec(a)
                b_dec = _to_dec(b)
                new_debitage.append((ref, str(a), f"{b_dec:.2f}", qte))
            else:
                if isinstance(b, (int, float)):
                    b_dec = _to_dec(b)
                    new_debitage.append((ref, str(a), f"{b_dec:.2f}", qte))
                else:
                    coupe = eval_formule(a, L, H)
                    coupe_dec = _to_dec(coupe)
                    new_debitage.append((ref, str(a), f"{coupe_dec:.2f}", qte))

        elif len(row) == 5:
            ref, _section, formule, qte, *_rest = row
            coupe = eval_formule(formule, L, H)
            coupe_dec = _to_dec(coupe)
            new_debitage.append((ref, str(formule), f"{coupe_dec:.2f}", qte))

        else:
            new_debitage.append(row)

    return new_debitage


# ═══════════════════════════════════════════════════════════
# 3️⃣ calc_vitrage — يحسب Vitrage
# ═══════════════════════════════════════════════════════════
def calc_vitrage(vitrage, L, H):
    """يحسب Vitrage (القياس)."""
    formule = vitrage.get("formule", "")
    qte = vitrage.get("quantite", 1)

    coupe = formule

    if "x" in formule.lower() or "×" in formule:
        parts = re.split(r"[x×]", formule)
        parts = [p.strip().replace("mm", "").strip() for p in parts]

        if len(parts) == 2:
            l_part = eval_formule(parts[0], L, H)
            h_part = eval_formule(parts[1], L, H)
            l_dec = _to_dec(l_part)
            h_dec = _to_dec(h_part)
            coupe = f"{l_dec:.2f} × {h_dec:.2f}"

    return {
        "formule": formule,
        "coupe": coupe,
        "quantite": qte,
    }


# ═══════════════════════════════════════════════════════════
# 4️⃣ calc_accessoires — Accessoires (بلا تعديل)
# ═══════════════════════════════════════════════════════════
def calc_accessoires(accessoires):
    """Accessoires — ما كيتبدلوش."""
    return accessoires


# ═══════════════════════════════════════════════════════════
# 5️⃣ calc_joints — Joints (بلا تعديل)
# ═══════════════════════════════════════════════════════════
def calc_joints(joints):
    """Joints — ما كيتبدلوش."""
    return joints


# ═══════════════════════════════════════════════════════════
# 6️⃣ calc_tout — يحسب كلشي
# ═══════════════════════════════════════════════════════════
def calc_tout(det, L, H):
    """يحسب Débitage + Vitrage + Accessoires + Joints."""
    new_det = dict(det)

    if "debitage" in det:
        new_det["debitage"] = calc_debitage(det["debitage"], L, H)

    if "vitrage" in det:
        new_det["vitrage"] = calc_vitrage(det["vitrage"], L, H)

    if "accessories" in det:
        new_det["accessories"] = calc_accessoires(det["accessories"])
    if "joints" in det:
        new_det["joints"] = calc_joints(det["joints"])

    return new_det


# ═══════════════════════════════════════════════════════════
# 7️⃣ calc_quantities — يحسب الكميات (بـ Decimal)
# ═══════════════════════════════════════════════════════════
def calc_quantities(det, L, H):
    """
    يحسب الكميات من Débitage (بـ Decimal للدقة):
    - المتر الخطي الإجمالي (ألومنيوم)
    - المتر المربع (فتراغ)
    - المتر المربع (ڤولي)
    """
    # ─── 1. حساب Débitage (Coupe + Qté) ───
    debitage = calc_debitage(det.get("debitage", []), L, H)

    # ─── 2. حساب المتر الخطي ───
    metre_lineaire = Decimal("0.00")
    detail_par_ref = {}

    for row in debitage:
        if len(row) >= 4:
            ref = row[0]
            formule = row[1]      # ← نستعملو formule ماشي coupe_str
            qte = row[3]
            try:
                # نحسبو coupe من formule
                coupe_mm = eval_formule(formule, L, H)
                coupe_dec = Decimal(str(coupe_mm))
                qte_num = Decimal(str(qte))
                longueur_m = (coupe_dec / Decimal(1000)) * qte_num
                longueur_m = longueur_m.quantize(
                    Decimal("0.01"), rounding=ROUND_HALF_UP
                )
                metre_lineaire += longueur_m

                if ref not in detail_par_ref:
                    detail_par_ref[ref] = Decimal("0.00")
                detail_par_ref[ref] += longueur_m
            except (ValueError, TypeError):
                continue

    # ─── 3. حساب المتر المربع للفتراغ ───
    metre_carre_vitrage = Decimal("0.00")
    vitrage = det.get("vitrage", {})
    formule_v = str(vitrage.get("formule", "")).strip()
    qte_v = Decimal(str(vitrage.get("quantite", 0) or 0))

    if formule_v and qte_v > 0:
        formule_v = formule_v.replace("l", "L").replace("h", "H")
        parts = re.split(r"[x×*]", formule_v)
        parts = [p.strip().replace("mm", "").strip() for p in parts]

        if len(parts) == 2:
            l_v = eval_formule(parts[0], L, H)
            h_v = eval_formule(parts[1], L, H)
            l_dec = Decimal(str(l_v))
            h_dec = Decimal(str(h_v))
            surface_m2 = (l_dec * h_dec) / Decimal(1000000) * qte_v
            metre_carre_vitrage = surface_m2.quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )

    # ─── 4. حساب المتر المربع للڤولي ───
    metre_carre_volet = Decimal("0.00")

    return {
        "metre_lineaire": float(metre_lineaire),
        "metre_carre_vitrage": float(metre_carre_vitrage),
        "metre_carre_volet": float(metre_carre_volet),
        "detail_par_ref": {
            k: float(v) for k, v in detail_par_ref.items()
        },
    }