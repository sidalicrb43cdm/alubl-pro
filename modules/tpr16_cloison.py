"""
Système TPR 16 — Cloison Traditionnelle & Lisse
12 types — Barre 6.5 m
"""


def calculate_tpr16(L, H, opening_type, type_code):
    """
    يحسب تفاصيل القص لنظام TPR 16 (Cloison).
    
    Args:
        L: العرض (مم)
        H: الارتفاع (مم)
        opening_type: ماشي مستعمل (Cloison ما فيهاش فتحة)
        type_code: كود النوع
    
    Returns:
        dict مع debitage, vitrage, accessories
    """
    result = {
        "debitage": [],
        "vitrage": {"formule": "", "quantite": 1},
        "accessories": [],
    }

    # ═══════════════════════════════════════════════════════════
    # 1. TRAD_V1 — Intercalaire H-80 + Remplissage H-64
    # ═══════════════════════════════════════════════════════════
    if type_code == "TRAD_V1":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 48", 1),
            ("16 104", "L - 70", 2),
            ("16 105", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 48", 2),
            ("N16 01", "L - 70", 2),
            ("N16 01", "H - 48", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 70) × (H - 80)",
            "quantite": 1,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu dormant", "pce", 4),
            ("101 16", "Plince de traverse", "pce", 2),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("200 16", "Cale de vitrage 28x10x3", "pce", 4),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face 3.2x6", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 04", "Goulotte électrique", "m", "1L"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 2. TRAD_V2 — Remplissage h2-32 + Intercalaire h1-62
    # ═══════════════════════════════════════════════════════════
    elif type_code == "TRAD_V2":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 48", 1),
            ("16 104", "L - 70", 2),
            ("16 105", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 48", 2),
            ("N16 01", "L - 70", 2),
            ("N16 01", "H - 48", 2),
        ]
        result["vitrage"] = {
            "formule": "Mixte: Vitrage (L-70)×(H-62) + Remplissage (L-70)×(H-32)",
            "quantite": 2,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu dormant", "pce", 4),
            ("101 16", "Plince de traverse", "pce", 2),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("200 16", "Cale de vitrage", "pce", 8),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 3. TRAD_V3 — Intercalaire H-105 + Vitrage H-78
    # ═══════════════════════════════════════════════════════════
    elif type_code == "TRAD_V3":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 144", 1),
            ("16 104", "L - 70", 2),
            ("16 105", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 144", 2),
            ("N16 01", "L - 70", 2),
            ("N16 01", "H - 144", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 70) × (H - 105)",
            "quantite": 1,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu dormant", "pce", 4),
            ("101 16", "Plince de traverse", "pce", 2),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("200 16", "Cale de vitrage", "pce", 4),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 4. TRAD_V4 — Remplissage h-34 + Intercalaire H-85
    # ═══════════════════════════════════════════════════════════
    elif type_code == "TRAD_V4":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 144", 1),
            ("16 104", "L - 70", 2),
            ("16 105", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 144", 2),
            ("N16 01", "L - 70", 2),
            ("N16 01", "H - 144", 2),
        ]
        result["vitrage"] = {
            "formule": "Mixte: Vitrage (L-70)×(H-85) + Remplissage (L-70)×(H-34)",
            "quantite": 2,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu dormant", "pce", 4),
            ("101 16", "Plince de traverse", "pce", 2),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("200 16", "Cale de vitrage", "pce", 8),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 5. TRAD_V5 — Intercalaire H-130 + Vitrage H-98
    # ═══════════════════════════════════════════════════════════
    elif type_code == "TRAD_V5":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 198", 1),
            ("16 104", "L - 70", 2),
            ("16 105", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 198", 2),
            ("N16 01", "L - 70", 2),
            ("N16 01", "H - 198", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 70) × (H - 130)",
            "quantite": 1,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu dormant", "pce", 4),
            ("101 16", "Plince de traverse", "pce", 2),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("200 16", "Cale de vitrage", "pce", 4),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 6. TRAD_V6 — Remplissage h-64 + Intercalaire h-60
    # ═══════════════════════════════════════════════════════════
    elif type_code == "TRAD_V6":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 198", 1),
            ("16 104", "L - 70", 2),
            ("16 105", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 198", 2),
            ("N16 01", "L - 70", 2),
            ("N16 01", "H - 198", 2),
        ]
        result["vitrage"] = {
            "formule": "Mixte: Vitrage (L-70)×(H-60) + Remplissage (L-70)×(H-64)",
            "quantite": 2,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu dormant", "pce", 4),
            ("101 16", "Plince de traverse", "pce", 2),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("200 16", "Cale de vitrage", "pce", 8),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 7. LISSE_GLASS — Cloison Lisse Vitrage 5mm
    # ═══════════════════════════════════════════════════════════
    elif type_code == "LISSE_GLASS":
        result["debitage"] = [
            ("16 201", "L", 2),
            ("16 201", "H", 2),
            ("16 204", "L - 82", 2),
            ("16 204", "H - 82", 2),
            ("16 205", "L - 82", 1),
            ("16 205", "H - 82", 2),
            ("16 207", "L - 82", 1),
            ("N16 01", "L - 82", 2),
            ("N16 01", "H - 82", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 82) × (H - 82)",
            "quantite": 1,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu", "pce", 4),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("200 16", "Cale de vitrage", "pce", 4),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("TPR 716", "Cornière 60x20x2 (faux plafond)", "m", "1L"),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 8. LISSE_PANEL — Cloison Lisse Panneau 16mm
    # ═══════════════════════════════════════════════════════════
    elif type_code == "LISSE_PANEL":
        result["debitage"] = [
            ("16 201", "L", 2),
            ("16 201", "H", 2),
            ("16 204", "L - 82", 2),
            ("16 204", "H - 82", 2),
            ("16 205", "L - 82", 1),
            ("16 205", "H - 82", 2),
            ("16 207", "L - 82", 1),
            ("N16 05", "L - 82", 2),
            ("N16 05", "H - 82", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 82) × (H - 82) — Panneau plein 16mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu", "pce", 4),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("303 16", "Vis de fixation 4.8x30", "pce", 4),
            ("TPR 716", "Cornière 60x20x2 (faux plafond)", "m", "1L"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 9. PORTE_BOIS_35 — Porte bois 35mm
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PORTE_BOIS_35":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 48", 1),
            ("16 104", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 48", 2),
            ("16 207", "L - 35", 2),
            ("16 207", "H - 35", 2),
            ("N16 03", "L - 35", 2),
            ("N16 03", "H - 35", 2),
        ]
        result["vitrage"] = {
            "formule": "Porte en bois 35mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu dormant", "pce", 4),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("103 16", "Paumelle (porte en bois)", "pce", 3),
            ("104 16", "Paumelle (porte en glace)", "pce", 2),
            ("105 16", "Serrure avec canon à béquille", "pce", 1),
            ("106 16", "Gâche", "pce", 1),
            ("107 16", "Loqueteau à bouton", "pce", 1),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse 4.2x19", "pce", 8),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 8),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux 3x30mm", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 10. PORTE_VITREE — Porte vitrée
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PORTE_VITREE":
        result["debitage"] = [
            ("16 101", "L", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 48", 1),
            ("16 104", "L - 70", 2),
            ("16 108", "L - 70", 1),
            ("16 108", "H - 48", 2),
            ("16 207", "L - 40", 2),
            ("16 207", "H - 40", 2),
            ("N16 01", "L - 40", 2),
            ("N16 01", "H - 40", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 40) × (H - 40)",
            "quantite": 1,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu", "pce", 4),
            ("102 16", "Équerre de fixation", "pce", 4),
            ("104 16", "Paumelle (porte en glace)", "pce", 3),
            ("105 16", "Serrure avec canon à béquille", "pce", 1),
            ("106 16", "Gâche", "pce", 1),
            ("107 16", "Loqueteau à bouton", "pce", 1),
            ("200 16", "Cale de vitrage", "pce", 4),
            ("202 16", "Crochet", "pce", 2),
            ("201 16", "Coulisseau", "pce", 2),
            ("300 16", "Vis autoperceuse", "pce", 8),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 11. ANGLE_90 — Angle 90°
    # ═══════════════════════════════════════════════════════════
    elif type_code == "ANGLE_90" or type_code == "ANGLE_45_135":
        result["debitage"] = [
            ("16 101", "L1", 2),
            ("16 101", "L2", 2),
            ("16 101", "H", 2),
            ("16 102", "H - 48", 1),
            ("16 104", "L1 - 70", 2),
            ("16 104", "L2 - 70", 2),
            ("16 108", "L1 - 70", 1),
            ("16 108", "L2 - 70", 1),
            ("16 113", "H", 2),
            ("N16 01", "L1 - 70", 2),
            ("N16 01", "L2 - 70", 2),
        ]
        result["vitrage"] = {
            "formule": "(L1 - 70) × (H) | (L2 - 70) × (H)",
            "quantite": 2,
        }
        result["accessories"] = [
            ("004 16", "Équerre à visser en Alu", "pce", 8),
            ("101 16", "Plince de traverse", "pce", 2),
            ("102 16", "Équerre de fixation", "pce", 8),
            ("200 16", "Cale de vitrage", "pce", 8),
            ("202 16", "Crochet", "pce", 4),
            ("201 16", "Coulisseau", "pce", 4),
            ("300 16", "Vis autoperceuse", "pce", 16),
            ("301 16", "Vis autoperceuse 4.2x38", "pce", 16),
            ("303 16", "Vis de fixation 4.8x30", "pce", 8),
            ("N16 01", "Joint de vitrage 4-8mm", "m", "2L+2H"),
            ("N16 02", "Adésif double face", "m", "2L+2H"),
            ("N16 03", "Guide en plastique 6mm", "m", "2L+2H"),
            ("N16 05", "Joint de panneaux vitrés 6mm", "m", "2L+2H"),
            ("N16 06", "Ruban mousseux", "m", "2L+2H"),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (12 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("TRAD_V1",       "Cloison Trad. V1 — Intercalaire + Remplissage"),
    ("TRAD_V2",       "Cloison Trad. V2 — Remplissage + Vitrage"),
    ("TRAD_V3",       "Cloison Trad. V3 — Vitrage Large"),
    ("TRAD_V4",       "Cloison Trad. V4 — Vitrage + Remplissage"),
    ("TRAD_V5",       "Cloison Trad. V5 — Vitrage XL"),
    ("TRAD_V6",       "Cloison Trad. V6 — Mixte XL"),
    ("LISSE_GLASS",   "Cloison Lisse — Vitrage 5mm"),
    ("LISSE_PANEL",   "Cloison Lisse — Panneau 16mm"),
    ("PORTE_BOIS_35", "Porte Bois 35mm"),
    ("PORTE_VITREE",  "Porte Vitrée"),
    ("ANGLE_90",      "Angle 90°"),
    ("ANGLE_45_135",  "Angle 45° / 135°"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# Accessoires
# ═══════════════════════════════════════════════════════════
ACCESSOIRES = {
    "004 16": "Équerre à visser en Alu pour dormant de porte",
    "101 16": "Plince de traverse",
    "102 16": "Équerre de fixation",
    "103 16": "Paumelle pour porte en bois",
    "104 16": "Paumelle pour porte en glace",
    "105 16": "Serrure avec canon à béquille",
    "106 16": "Gâche pour porte en glace à 2 vantaux",
    "107 16": "Loqueteau à bouton pour porte en glace",
    "108 16": "Serrure tubulaire pour porte en bois",
    "109 16": "Kit placard",
    "200 16": "Cale de vitrage 28x10x3",
    "201 16": "Coulisseau",
    "202 16": "Crochet",
    "203 16": "Équerre d'assemblage panneaux vitrés",
    "204 16": "Équerre d'alignement panneaux vitrés",
    "300 16": "Vis autoperceuse 4.2x19",
    "301 16": "Vis autoperceuse 4.2x38",
    "302 16": "Vis autoperceuse 4.6x50",
    "303 16": "Vis de fixation 4.8x30",
    "TPR 260": "Simple rail",
    "TPR 261": "Double rail",
    "TPR 716": "Cornière 60x20x2",
}


def get_accessoires():
    return ACCESSOIRES


# ═══════════════════════════════════════════════════════════
# Joints
# ═══════════════════════════════════════════════════════════
JOINTS = {
    "N16 01": "Joint de vitrage 4 à 8mm",
    "N16 02": "Adésif double face 3.2 x 6",
    "N16 03": "Guide en plastique 6mm",
    "N16 04": "Goulotte électrique",
    "N16 05": "Joint de panneaux vitrés 6mm",
    "N16 06": "Ruban mousseux 3x30mm",
}


def get_joints():
    return JOINTS


# ═══════════════════════════════════════════════════════════
# API
# ═══════════════════════════════════════════════════════════
def get_accessories(type_code="TRAD_V1"):
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return calculate_tpr16(2000, 2500, "interieur", type_code)["accessories"]