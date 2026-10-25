"""
Système SC68 — SNAPPEN Opening System
Menuiserie Aluminium Coulissante
7 types — Barre 6.5 m
Source: Catalogue SNAPPEN SC68
"""

# ═══════════════════════════════════════════════════════════
# 1️⃣ قائمة الأنواع (7 أنواع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("F2V_DROITE",     "↔️ Fenêtre coulissante 2 ouvrants (droite)"),
    ("F2V_PERIM",      "↔️ Fenêtre coulissante 2 ouvrants (périmétrale)"),
    ("F3V_3R_DROITE",  "↔️ Fenêtre coulissante 3 ouvrants 3 rails (droite)"),
    ("F3V_3R_PERIM",   "↔️ Fenêtre coulissante 3 ouvrants 3 rails (périmétrale)"),
    ("F3V_3R_RENF",    "↔️ Fenêtre coulissante 3 ouvrants (montant renforcé)"),
    ("COUVRE_JOINT_3C","🔲 Couvre-joint 3 côtés"),
    ("COUVRE_JOINT_4C","🔲 Couvre-joint 4 côtés"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# 2️⃣ Accessoires (ص 18-22)
# ═══════════════════════════════════════════════════════════
ACCESSOIRES_REF = {
    "GA110":   "Équerre d'assemblage dormant",
    "GA120":   "Équerre d'assemblage ouvrant",
    "GA140":   "Équerre d'alignement inox ouvrant périmétral",
    "GM710":   "Bouchon rejet d'eau",
    "GM715":   "Barrière anti-vents",
    "GM740":   "Bouchon montant renforcé G240",
    "GM760":   "Bouchon montant renforcé G240",
    "SCE220":  "Joint brosse",
    "68M615":  "Roulette ouvrant périmétral 68C260 (60kg/ouv)",
    "68M630":  "Roulette ouvrant périmétral 68C260 (120kg/ouv)",
    "68M620":  "Roulette ouvrant droit 68C230 (60kg/ouv)",
    "68M635":  "Roulette ouvrant droit 68C230 (120kg/ouv)",
    "68E330":  "Pièce d'étanchéité centrale ouvrant droit",
    "68E331":  "Pièce d'étanchéité centrale ouvrant périmétral",
    "68M712":  "Kit bouchon chicane ouvrant droit 68C220",
    "68M713":  "Kit bouchon chicane ouvrant périmétral 68C223",
    "68M720":  "Pièce fin course ouvrant droit 68C210",
    "68M721":  "Pièce fin course ouvrant périmétral 68C260",
    "68M415":  "Fermeture encastrée",
    "SCM220":  "Poignée coudée espagnolette gauche",
    "SCM230":  "Poignée coudée espagnolette droite",
    "SCM250":  "Poignée minimaliste espagnolette gauche",
    "SCM255":  "Poignée minimaliste espagnolette droite",
    "68M450":  "Espagnolette fermeture coulissante 2 points (60cm)",
    "68M460":  "Espagnolette fermeture coulissante 3 points (100cm)",
    "68M465":  "Espagnolette fermeture coulissante 4 points (180cm)",
    "SCM530":  "Gâche de fermeture espagnolette",
    "G610":    "Couvre-joint (L + 70 / H + 35)",
    "G620":    "Couvre-joint (L + 100 / H + 50)",
    "G630":    "Couvre-joint (L + 150 / H + 75)",
    "G815":    "Glissière (H)",
    "G816":    "Glissière (H)",
    "G820":    "Glissière (H)",
    "G821":    "Glissière (H)",
    "G830":    "Glissière (H)",
    "G831":    "Glissière (H)",
    "SBA130":  "Équerre d'alignement couvre-joint",
}


def get_accessoires():
    """يرجع قاموس الإكسسوارات."""
    return ACCESSOIRES_REF


# ═══════════════════════════════════════════════════════════
# 3️⃣ Joints + Parcloses (ص 23-24)
# ═══════════════════════════════════════════════════════════
PARCLOSE_TABLE = {
    # Avec réducteur (Feuillure = 13mm)
    4:  ("GE125", "GE125"),
    5:  ("GE125", "GE125"),
    6:  ("GE125", "GE125"),
    # Sans réducteur (Feuillure = 24mm)
    10: ("GEE140", "GE140"),
    12: ("GEE140", "GE140"),
    14: ("GEE135", "GE135"),
    16: ("GEE125", "GE125"),
    18: ("GEE125", "GE125"),
}


def get_parclose(epaisseur):
    """يرجع (joint_ext, joint_int) حسب سماكة الزجاج."""
    return PARCLOSE_TABLE.get(epaisseur)


JOINTS = {
    "GE125":  "Joint de vitrage 3 à 4 mm",
    "GE135":  "Joint de vitrage 5 à 6 mm",
    "GE140":  "Joint de vitrage 6 à 8 mm",
    "GEE125": "Joint extérieur double vitrage 16-18 mm",
    "GEE135": "Joint extérieur double vitrage 14 mm",
    "GEE140": "Joint extérieur double vitrage 10-12 mm",
    "SCE220": "Joint brosse",
    "033 22": "Joint brosse fin seal 6mm",
}


def get_joints():
    """يرجع قاموس Joints."""
    return JOINTS


# ═══════════════════════════════════════════════════════════
# 4️⃣ Désignation حسب Réf
# ═══════════════════════════════════════════════════════════
DESIGNATIONS = {
    "68C110": "Dormant 2 rails",
    "68C120": "Dormant 3 rails",
    "68C100": "Rail",
    "68C210": "Traverse ouvrant droit",
    "68C220": "Traverse ouvrant droit",
    "68C223": "Traverse ouvrant périmétral",
    "68C230": "Traverse ouvrant droit",
    "68C240": "Parclose",
    "68C260": "Montant ouvrant périmétral",
    "68C265": "Renfort espagnolette",
    "G260":   "Montant renforcé",
    "G240":   "Montant renforcé",
    "G237":   "Montant renforcé",
    "G610":   "Couvre-joint",
    "G620":   "Couvre-joint",
    "G630":   "Couvre-joint",
    "G815":   "Glissière",
    "G816":   "Glissière",
    "G820":   "Glissière",
    "G821":   "Glissière",
    "G830":   "Glissière",
    "G831":   "Glissière",
}


def get_designation(ref):
    """يرجع Désignation حسب Réf."""
    ref_str = str(ref).strip()
    if "voir" in ref_str.lower():
        return "Voir catalogue"
    return DESIGNATIONS.get(ref_str, ref_str)


# ═══════════════════════════════════════════════════════════
# 5️⃣ الحساب الرئيسي
# ═══════════════════════════════════════════════════════════
def calculate_sc68(L, H, opening_type, type_code="F2V_DROITE",
                    epaisseur_vitrage=6):
    """يحسب تفاصيل القص لنظام SC68."""

    result = {
        "debitage": [],
        "vitrage": {"formule": "", "quantite": 1},
        "accessories": [],
        "parclose": {},
    }

    # ─── Parclose حسب الزجاج ───
    pc = get_parclose(epaisseur_vitrage)
    if pc:
        result["parclose"] = {
            "joint_ext": pc[0],
            "joint_int": pc[1],
            "epaisseur": epaisseur_vitrage,
        }

    # ═══════════════════════════════════════════════════════
    # 1. F2V_DROITE — 2 ouvrants (droite)
    # ═══════════════════════════════════════════════════════
    if type_code == "F2V_DROITE":
        result["debitage"] = [
            ("68C110", "L", 2),
            ("68C110", "H", 2),
            ("68C100", "L - 89.5", 2),
            ("68C230", "(L - 80) / 2", 4),
            ("68C210", "H - 72", 2),
            ("68C220", "H - 72", 2),
            ("68C240", "(L - 223) / 2", 4),
            ("68C240", "H - 182.5", 4),
        ]
        result["vitrage"] = {"formule": "(L-182)/2 × H-162", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage dormant", "pce", 4),
            ("GM710", "Bouchon rejet d'eau", "pce", 2),
            ("GM715", "Barrière anti-vent", "pce", 1),
            ("SCE220", "Joint brosse", "m", "6H+4L"),
            ("68M620", "Roulette ouvrant droit (60kg)", "pce", 4),
            ("68E330", "Pièce d'étanchéité centrale droit", "pce", 2),
            ("68M712", "Kit bouchon chicane droit", "pce", 4),
            ("68M720", "Pièce fin course droit", "pce", 4),
            ("SCM230", "Poignée coudée espagnolette droite", "pce", 1),
            ("68M450", "Espagnolette 2 points (60cm)", "pce", 2),
            ("SCM530", "Gâche de fermeture espagnolette", "pce", 4),
            ("68M415", "Fermeture encastrée", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 2. F2V_PERIM — 2 ouvrants (périmétrale)
    # ═══════════════════════════════════════════════════════
    elif type_code == "F2V_PERIM":
        result["debitage"] = [
            ("68C110", "L", 2),
            ("68C110", "H", 2),
            ("68C100", "L - 89.5", 2),
            ("68C260", "(L - 7) / 2", 4),
            ("68C260", "H - 72", 4),
            ("68C223", "H - 172", 2),
            ("68C265", "H approx", 2),
            ("68C240", "(L - 279.5) / 2", 4),
            ("68C240", "H - 208.5", 4),
        ]
        result["vitrage"] = {"formule": "(L-238)/2 × H-188", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage dormant", "pce", 4),
            ("GA120", "Équerre d'assemblage ouvrant", "pce", 8),
            ("GM710", "Bouchon rejet d'eau", "pce", 2),
            ("GM715", "Barrière anti-vent", "pce", 1),
            ("SCE220", "Joint brosse", "m", "8H+4L"),
            ("GA140", "Équerre d'alignement inox", "pce", 16),
            ("68M615", "Roulette ouvrant périmétral (60kg)", "pce", 4),
            ("68E331", "Pièce d'étanchéité centrale périmétral", "pce", 2),
            ("68M713", "Kit bouchon chicane périmétral", "pce", 2),
            ("68M721", "Pièce fin course périmétral", "pce", 4),
            ("SCM230", "Poignée coudée espagnolette droite", "pce", 1),
            ("68M450", "Espagnolette 2 points (60cm)", "pce", 2),
            ("SCM530", "Gâche de fermeture espagnolette", "pce", 4),
            ("68M415", "Fermeture encastrée", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 3. F3V_3R_DROITE — 3 ouvrants 3 rails (droite)
    # ═══════════════════════════════════════════════════════
    elif type_code == "F3V_3R_DROITE":
        result["debitage"] = [
            ("68C120", "L", 2),
            ("68C120", "H", 2),
            ("68C100", "L - 89.5", 3),
            ("68C230", "(L - 42) / 3", 6),
            ("68C210", "H - 72", 2),
            ("68C220", "H - 72", 4),
            ("68C240", "(L - 256.5) / 3", 6),
            ("68C240", "H - 182.5", 6),
        ]
        result["vitrage"] = {"formule": "(L-202)/3 × H-162", "quantite": 3}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage dormant", "pce", 8),
            ("GM710", "Bouchon rejet d'eau", "pce", 3),
            ("GM715", "Barrière anti-vent", "pce", 2),
            ("SCE220", "Joint brosse", "m", "8H+4B"),
            ("68M620", "Roulette ouvrant droit (60kg)", "pce", 6),
            ("68E330", "Pièce d'étanchéité centrale droit", "pce", 4),
            ("68M712", "Kit bouchon chicane droit", "pce", 8),
            ("68M720", "Pièce fin course droit", "pce", 4),
            ("SCM230", "Poignée coudée droite", "pce", 1),
            ("68M450", "Espagnolette 2 points", "pce", 2),
            ("SCM530", "Gâche de fermeture", "pce", 4),
            ("68M415", "Fermeture encastrée", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 4. F3V_3R_PERIM — 3 ouvrants 3 rails (périmétrale)
    # ═══════════════════════════════════════════════════════
    elif type_code == "F3V_3R_PERIM":
        result["debitage"] = [
            ("68C120", "L", 2),
            ("68C120", "H", 2),
            ("68C100", "L - 89.5", 3),
            ("68C260", "(L + 60) / 3", 6),
            ("68C260", "H - 72", 6),
            ("68C223", "H - 172", 4),
            ("68C265", "H approx", 2),
            ("68C240", "(L - 348.5) / 3", 6),
            ("68C240", "H - 208.5", 6),
        ]
        result["vitrage"] = {"formule": "(L-287)/3 × H-188", "quantite": 3}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage dormant", "pce", 8),
            ("GA120", "Équerre d'assemblage ouvrant", "pce", 12),
            ("GM710", "Bouchon rejet d'eau", "pce", 3),
            ("GM715", "Barrière anti-vent", "pce", 2),
            ("SCE220", "Joint brosse", "m", "12H+4L"),
            ("GA140", "Équerre d'alignement inox", "pce", 24),
            ("68M615", "Roulette ouvrant périmétral (60kg)", "pce", 6),
            ("68E331", "Pièce d'étanchéité centrale périmétral", "pce", 4),
            ("68M713", "Kit bouchon chicane périmétral", "pce", 4),
            ("68M721", "Pièce fin course périmétral", "pce", 4),
            ("SCM230", "Poignée coudée droite", "pce", 1),
            ("68M450", "Espagnolette 2 points", "pce", 2),
            ("SCM530", "Gâche de fermeture", "pce", 4),
            ("68M415", "Fermeture encastrée", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 5. F3V_3R_RENF — 3 ouvrants (montant renforcé)
    # ═══════════════════════════════════════════════════════
    elif type_code == "F3V_3R_RENF":
        result["debitage"] = [
            ("68C120", "L", 2),
            ("68C120", "H", 2),
            ("68C100", "L - 89.5", 3),
            ("68C260", "(L + 60) / 3", 6),
            ("68C260", "H - 72", 6),
            ("68C223", "H - 172", 4),
            ("68C265", "H approx", 2),
            ("68C240", "(L - 348.5) / 3", 6),
            ("68C240", "H - 208.5", 6),
            ("G260", "H - 132", 4),
            ("G240", "H - 132", 4),
            ("G237", "H - 132", 4),
        ]
        result["vitrage"] = {"formule": "(L-287)/3 × H-188", "quantite": 3}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage dormant", "pce", 8),
            ("GA120", "Équerre d'assemblage ouvrant", "pce", 12),
            ("GM710", "Bouchon rejet d'eau", "pce", 3),
            ("GM715", "Barrière anti-vent", "pce", 2),
            ("SCE220", "Joint brosse", "m", "12H+4L"),
            ("GA140", "Équerre d'alignement inox", "pce", 24),
            ("GM740", "Bouchon montant renforcé G240", "pce", 8),
            ("GM760", "Bouchon montant renforcé G240", "pce", 8),
            ("68M630", "Roulette ouvrant périmétral (120kg)", "pce", 6),
            ("68E331", "Pièce d'étanchéité centrale périmétral", "pce", 4),
            ("68M713", "Kit bouchon chicane périmétral", "pce", 4),
            ("68M721", "Pièce fin course périmétral", "pce", 4),
            ("SCM230", "Poignée coudée multipoint droite", "pce", 1),
            ("68M450", "Espagnolette 2 points", "pce", 2),
            ("SCM530", "Crochet de fermeture espagnolette", "pce", 4),
            ("68M415", "Fermeture encastrée", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 6. COUVRE_JOINT_3C
    # ═══════════════════════════════════════════════════════
    elif type_code == "COUVRE_JOINT_3C":
        result["debitage"] = [
            ("G610", "L + 70", 1),
            ("G610", "H + 35", 1),
            ("G620", "L + 100", 1),
            ("G620", "H + 50", 1),
            ("G630", "L + 150", 1),
            ("G630", "H + 75", 1),
        ]
        result["vitrage"] = {"formule": "—", "quantite": 0}
        result["accessories"] = [
            ("SBA130", "Équerre d'alignement couvre-joint", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 7. COUVRE_JOINT_4C
    # ═══════════════════════════════════════════════════════
    elif type_code == "COUVRE_JOINT_4C":
        result["debitage"] = [
            ("G610", "L + 70", 2),
            ("G610", "H + 70", 2),
            ("G620", "L + 100", 2),
            ("G620", "H + 100", 2),
            ("G630", "L + 150", 2),
            ("G630", "H + 150", 2),
        ]
        result["vitrage"] = {"formule": "—", "quantite": 0}
        result["accessories"] = [
            ("SBA130", "Équerre d'alignement couvre-joint", "pce", 4),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# 6️⃣ API قديم (للتوافق)
# ═══════════════════════════════════════════════════════════
def calculate_snapen_sc68(L, H, opening_type="interieur", type_code="F2V_DROITE"):
    """الواجهة القديمة."""
    return calculate_sc68(L, H, opening_type, type_code)


def get_accessories():
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return ACCESSOIRES_REF