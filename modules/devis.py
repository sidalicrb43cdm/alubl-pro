"""حسابات Devis (عروض الأسعار)."""


def calc_linear_meters(
    w_cm: float, h_cm: float,
    w_sides: int, h_sides: int,
) -> float:
    """
    يحسب المتر الخطي للألومنيوم.
    
    مثال: عرض 130cm، ارتفاع 209cm
    - العرض: 1.30m × 4 جوانب = 5.20m
    - الارتفاع: 2.09m × 6 جوانب = 12.54m
    - المجموع: 17.74m
    """
    return (w_cm / 100) * w_sides + (h_cm / 100) * h_sides


def calc_square_meters(w_cm: float, h_cm: float) -> float:
    """
    يحسب المتر المربع للزجاج والڤولي.
    
    مثال: 130 × 209 cm = 1.30 × 2.09 = 2.717 m²
    """
    return (w_cm / 100) * (h_cm / 100)


def calc_total(
    linear_m: float, surface_m2: float,
    p_alu: float, p_vit: float, p_vol: float,
    qty: int, disc_pct: float,
) -> dict:
    """
    يحسب الإجمالي النهائي مع الخصم.
    
    Args:
        linear_m: المتر الخطي للألومنيوم
        surface_m2: المتر المربع للزجاج والڤولي
        p_alu: سعر الألومنيوم (دج/م)
        p_vit: سعر الزجاج (دج/م²)
        p_vol: سعر الڤولي (دج/م²)
        qty: الكمية
        disc_pct: نسبة الخصم (%)
    
    Returns:
        dict فيه كل التفاصيل
    """
    alu_cost = linear_m * p_alu * qty
    vitrage_cost = surface_m2 * p_vit * qty
    volet_cost = surface_m2 * p_vol * qty
    subtotal = alu_cost + vitrage_cost + volet_cost
    discount_amount = subtotal * (disc_pct / 100)
    final_total = subtotal - discount_amount

    return {
        "alu_cost": alu_cost,
        "vitrage_cost": vitrage_cost,
        "volet_cost": volet_cost,
        "subtotal": subtotal,
        "discount_amount": discount_amount,
        "final_total": final_total,
    }


def material_label(value) -> str:
    """يحوّل اسم المادة للعرض بالفرنسية."""
    v = str(value or "").strip().lower()
    if v in {"ألومنيوم", "الومنيوم", "aluminium", "aluminum"}:
        return "Aluminium"
    if v in {"بلاستيك", "pvc"}:
        return "PVC"
    return str(value).strip() or "Aluminium"