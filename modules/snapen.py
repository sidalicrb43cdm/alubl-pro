"""
Système SB40 — SNAPPEN Opening System
Menuiserie Aluminium Battante
18 types — Barre 6.5 m
Source: Catalogue SNAPPEN SB40
"""

# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (18 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("FEN_1V",             "🪟 Fenêtre battante 1 vantail"),
    ("FEN_1V_GT",          "🪟 Fenêtre battante 1 Vt (dormant grand tub.)"),
    ("FEN_2V",             "🪟 Fenêtre battante 2 vantaux"),
    ("FEN_2V_GT",          "🪟 Fenêtre battante 2 Vtx (dormant grand tub.)"),
    ("FEN_OB_1V",          "🪟 Fenêtre oscillo-battante 1 vantail"),
    ("FEN_OB_2V",          "🪟 Fenêtre oscillo-battante 2 vantaux"),
    ("PORTE_1V_INT_COMPL", "🚪 Porte 1 Vt (int.) + complément"),
    ("PORTE_1V_EXT_COMPL", "🚪 Porte 1 Vt (ext.) + complément"),
    ("PORTE_1V_INT_PLINTHE","🚪 Porte 1 Vt (int.) + plinthe"),
    ("PORTE_1V_EXT_PLINTHE","🚪 Porte 1 Vt (ext.) + plinthe"),
    ("PORTE_2V_INT_COMPL", "🚪 Porte 2 Vtx (int.) + complément"),
    ("PORTE_2V_INT_COMPL_TUB","🚪 Porte 2 Vtx (int.) + compl. petit tub."),
    ("PORTE_2V_EXT_COMPL", "🚪 Porte 2 Vtx (ext.) + complément"),
    ("PORTE_2V_INT_PLINTHE","🚪 Porte 2 Vtx (int.) + plinthe"),
    ("PORTE_2V_EXT_PLINTHE","🚪 Porte 2 Vtx (ext.) + plinthe"),
    ("PORTE_1V_FIXE_EXT",  "🚪 Porte 1 Vt + Fixe (ext.)"),
    ("COUVRE_JOINT_3C",    "🔲 Couvre-joint 3 côtés"),
    ("COUVRE_JOINT_4C",    "🔲 Couvre-joint 4 côtés"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# جدول Parclose (ص 30)
# ═══════════════════════════════════════════════════════════
PARCLOSE_TABLE = {
    # Simple vitrage (Feuillure = 14.7mm)
    4:  ("SB421", "SBE110", "GE140"),
    5:  ("SB421", "SBE110", "GE140"),
    6:  ("SB421", "SBE110", "GE135"),
    8:  ("SB421", "SBE110", "GE125"),
    # Double vitrage (Feuillure = 26.7mm)
    16: ("SB409", "SBE110", "GE140"),
    18: ("SB409", "SBE110", "GE135"),
    20: ("SB409", "SBE110", "GE125"),
}


def get_parclose(epaisseur):
    """يرجع (parclose, joint_ext, joint_int) حسب سماكة الزجاج."""
    return PARCLOSE_TABLE.get(epaisseur)


# ═══════════════════════════════════════════════════════════
# Accessoires (ص 22-27)
# ═══════════════════════════════════════════════════════════
ACCESSOIRES_REF = {
    "GA110":   "Équerre d'assemblage",
    "GM710":   "Bouchon rejet d'eau",
    "SBA210":  "Tasseau traverse 40B310",
    "SBA220":  "Tasseau traverse 40B320",
    "SBE110":  "Joint de battement et vitrage extérieur",
    "GE125":   "Joint de vitrage 3 à 4 mm",
    "GE135":   "Joint de vitrage 5 à 6 mm",
    "GE140":   "Joint de vitrage 6 à 8 mm",
    "SBE120":  "Joint central",
    "SBE310":  "Angle de joint central",
    "SBM721":  "Kit fermeture 1 vantail",
    "SBM730":  "Kit fermeture 2 vantaux",
    "SBM735":  "Kit fermeture 2 vantaux avec verrou central",
    "SBM110":  "Paumelle deux corps",
    "SBM520":  "Gâche point de fermeture additionnel",
    "SBM210":  "Crémone",
    "SBM401":  "Fermeture vasistas",
    "SBM550":  "Bras vasistas 156 mm (H=260-800)",
    "SBM555":  "Bras vasistas 236 mm (H=600-1600)",
    "SBM470":  "Cylindre à clé",
    "SBM480":  "Cylindre à bouton rond avec clé",
    "SBM481":  "Cylindre à bouton oval avec clé",
    "SBM495":  "Verrou vantail secondaire porte avec gâche",
    "SBM525":  "Plaque de verrouillage au sol de la porte",
    "SBM540":  "Cache cylindre",
    "SBM220":  "Béquille de porte",
    "SBM560":  "Serrure à rouleau avec gâche réglable",
    "SBM425":  "Serrure porte avec gâche réglable",
    "SBM310":  "Kit oscillo-battant L=402-750",
    "SBM320":  "Kit oscillo-battant L=562-1200",
    "SBM330":  "Kit oscillo-battant L=816-1600",
    "SBM350":  "Kit vantail secondaire oscillo-battant",
    "SBM130":  "Kit paumelles vantail secondaire oscillo-battant",
    "40M711":  "Jeu d'embout battement central",
    "40M740":  "Jeu bouchon complément ouvrant 40B530",
    "40M741":  "Jeu bouchon compliment ouvrant",
    "G610":    "Couvre-joint (L + 70 / H + 35)",
    "G620":    "Couvre-joint (L + 100 / H + 50)",
    "G630":    "Couvre-joint (L + 150 / H + 75)",
    "G815":    "Glissière (H)",
    "G816":    "Glissière (H)",
    "G820":    "Glissière (H)",
    "G821":    "Glissière (H)",
    "G830":    "Glissière (H)",
    "G831":    "Glissière (H)",
    "SBA130":  "Équerre d'alignement dormant et couvre-joint",
    "SBA140":  "Équerre d'alignement intérieur d'ouvrant",
    "SBA141":  "Équerre d'alignement extérieur d'ouvrant",
}


def get_accessoires():
    """يرجع قاموس الإكسسوارات."""
    return ACCESSOIRES_REF


# ═══════════════════════════════════════════════════════════
# Joints (ص 23)
# ═══════════════════════════════════════════════════════════
JOINTS = {
    "SBE110": "Joint de battement et vitrage extérieur",
    "SBE120": "Joint central",
    "SBE310": "Angle de joint central",
    "GE125":  "Joint de vitrage 3 à 4 mm",
    "GE135":  "Joint de vitrage 5 à 6 mm",
    "GE140":  "Joint de vitrage 6 à 8 mm",
}


def get_joints():
    """يرجع قاموس Joints."""
    return JOINTS


# ═══════════════════════════════════════════════════════════
# Désignation حسب Réf
# ═══════════════════════════════════════════════════════════
DESIGNATIONS = {
    "40B110": "Dormant petit tubulaire",
    "40B130": "Dormant grand tubulaire",
    "40B211": "Ouvrant petit tubulaire",
    "40B221": "Ouvrant (intérieur)",
    "40B222": "Ouvrant (extérieur)",
    "40B230": "Traverse",
    "40B320": "Traverse 40B320",
    "40B330": "Traverse 40B330",
    "40B510": "Parclose",
    "40B520": "Parclose",
    "40B530": "Parclose",
    "40B540": "Seuil",
    "SB510":  "Parclose (page 30)",
}


def get_designation(ref):
    """يرجع Désignation حسب Réf."""
    ref_str = str(ref).strip()
    if "voir" in ref_str.lower():
        return "Voir catalogue"
    return DESIGNATIONS.get(ref_str, ref_str)


# ═══════════════════════════════════════════════════════════
# حساب Débitage لكل نوع
# ═══════════════════════════════════════════════════════════
def calculate_sb40(L, H, opening_type, type_code="FEN_1V",
                    epaisseur_vitrage=6):
    """يحسب تفاصيل القص لنظام SB40 (18 نوع)."""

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
            "parclose": pc[0],
            "joint_ext": pc[1],
            "joint_int": pc[2],
            "epaisseur": epaisseur_vitrage,
        }

    # ═══════════════════════════════════════════════════════
    # 1. FEN_1V — Fenêtre battante 1 vantail
    # ═══════════════════════════════════════════════════════
    if type_code == "FEN_1V":
        result["debitage"] = [
            ("40B110", "L", 2),
            ("40B110", "H", 2),
            ("40B211", "L - 45", 2),
            ("40B211", "H - 45", 2),
            ("voir page 30", "L - 137", 2),
            ("voir page 30", "H - 179", 2),
            ("SB510", "H approx", 1),
        ]
        result["vitrage"] = {"formule": "L-154 × H-154", "quantite": 1}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 8),
            ("GM710", "Bouchon rejet d'eau", "pce", 2),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+4H"),
            ("SBE120", "Joint central", "m", "2L+2H"),
            ("SBE310", "Angle de joint central", "pce", 4),
            ("SBM110", "Paumelle deux corps", "pce", 2),
            ("SBM520", "Gâche point de fermeture", "pce", 1),
            ("SBM721", "Kit fermeture 1 vantail", "pce", 1),
            ("SBM210", "Crémone", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 4),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 4),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 4),
        ]

    # ═══════════════════════════════════════════════════════
    # 2. FEN_1V_GT — Fenêtre battante 1 Vt (grand tub.)
    # ═══════════════════════════════════════════════════════
    elif type_code == "FEN_1V_GT":
        result["debitage"] = [
            ("40B130", "L", 2),
            ("40B130", "H", 2),
            ("40B211", "L - 77", 2),
            ("40B211", "H - 77", 2),
            ("voir page 30", "L - 169", 2),
            ("voir page 30", "H - 211", 2),
            ("SB510", "H approx", 1),
        ]
        result["vitrage"] = {"formule": "L-187 × H-187", "quantite": 1}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 8),
            ("GM710", "Bouchon rejet d'eau", "pce", 2),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+4H"),
            ("SBE120", "Joint central", "m", "2L+2H"),
            ("SBE310", "Angle de joint central", "pce", 4),
            ("SBM110", "Paumelle deux corps", "pce", 3),
            ("SBM520", "Gâche point de fermeture", "pce", 1),
            ("SBM721", "Kit fermeture 1 vantail", "pce", 1),
            ("SBM210", "Crémone", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 4),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 4),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 4),
        ]

    # ═══════════════════════════════════════════════════════
    # 3. FEN_2V — Fenêtre battante 2 vantaux
    # ═══════════════════════════════════════════════════════
    elif type_code == "FEN_2V":
        result["debitage"] = [
            ("40B110", "L", 2),
            ("40B110", "H", 2),
            ("40B211", "(L - 50) / 2", 4),
            ("40B211", "H - 45", 4),
            ("voir page 30", "(L - 234) / 2", 4),
            ("voir page 30", "H - 179", 4),
            ("SB510", "H approx", 4),
            ("40B230", "H - 113", 1),
        ]
        result["vitrage"] = {"formule": "(L-269)/2 × H-154", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 12),
            ("GM710", "Bouchon rejet d'eau", "pce", 3),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+8H"),
            ("SBE120", "Joint central", "m", "2L+3H"),
            ("SBE310", "Angle de joint central", "pce", 4),
            ("40M711", "Jeu battement central", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 4),
            ("SBM520", "Gâche point de fermeture", "pce", 1),
            ("SBM721", "Kit fermeture 1 vantail", "pce", 1),
            ("SBM210", "Crémone", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 4),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 8),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 8),
        ]

    # ═══════════════════════════════════════════════════════
    # 4. FEN_2V_GT — Fenêtre battante 2 Vtx (grand tub.)
    # ═══════════════════════════════════════════════════════
    elif type_code == "FEN_2V_GT":
        result["debitage"] = [
            ("40B130", "L", 2),
            ("40B130", "H", 2),
            ("40B211", "(L - 82) / 2", 4),
            ("40B211", "H - 77", 4),
            ("voir page 30", "(L - 266) / 2", 4),
            ("voir page 30", "H - 211", 4),
            ("SB510", "H approx", 4),
            ("40B230", "H - 145", 1),
        ]
        result["vitrage"] = {"formule": "(L-300)/2 × H-186", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 12),
            ("GM710", "Bouchon rejet d'eau", "pce", 3),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+8H"),
            ("SBE120", "Joint central", "m", "2L+3H"),
            ("SBE310", "Angle de joint central", "pce", 4),
            ("40M711", "Jeu battement central", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 6),
            ("SBM520", "Gâche point de fermeture", "pce", 1),
            ("SBM721", "Kit fermeture 1 vantail", "pce", 1),
            ("SBM210", "Crémone", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 4),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 8),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 8),
        ]

    # ═══════════════════════════════════════════════════════
    # 5. FEN_OB_1V — Fenêtre oscillo-battante 1 vantail
    # ═══════════════════════════════════════════════════════
    elif type_code == "FEN_OB_1V":
        result["debitage"] = [
            ("40B110", "L", 2),
            ("40B110", "H", 2),
            ("40B211", "L - 45", 2),
            ("40B211", "H - 45", 2),
            ("voir page 30", "L - 137", 2),
            ("voir page 30", "H - 179", 2),
            ("SB510", "L approx", 1),
            ("SB510", "H approx", 1),
        ]
        result["vitrage"] = {"formule": "L-154 × H-154", "quantite": 1}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 8),
            ("GM710", "Bouchon rejet d'eau", "pce", 2),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+4H"),
            ("SBE120", "Joint central", "m", "2L+2H"),
            ("SBE310", "Angle de joint central", "pce", 4),
            ("SBM310", "Kit oscillo-battant L=402-750", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 4),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 4),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 4),
        ]

    # ═══════════════════════════════════════════════════════
    # 6. FEN_OB_2V — Fenêtre oscillo-battante 2 vantaux
    # ═══════════════════════════════════════════════════════
    elif type_code == "FEN_OB_2V":
        result["debitage"] = [
            ("40B110", "L", 2),
            ("40B110", "H", 2),
            ("40B211", "(L - 50) / 2", 4),
            ("40B211", "H - 45", 4),
            ("voir page 30", "(L - 234) / 2", 4),
            ("voir page 30", "H - 179", 4),
            ("SB510", "(1/2) L approx", 1),
            ("SB510", "H approx", 1),
            ("40B230", "H - 113", 1),
        ]
        result["vitrage"] = {"formule": "(L-269)/2 × H-154", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 12),
            ("GM710", "Bouchon rejet d'eau", "pce", 3),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+8H"),
            ("SBE120", "Joint central", "m", "2L+3H"),
            ("SBE310", "Angle de joint central", "pce", 4),
            ("40M711", "Jeu battement central", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 6),
            ("SBM520", "Gâche point de fermeture", "pce", 1),
            ("SBM721", "Kit fermeture 1 vantail", "pce", 1),
            ("SBM210", "Crémone", "pce", 1),
            ("SBM310", "Kit oscillo-battant L=402-750", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 4),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 8),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 8),
        ]

    # ═══════════════════════════════════════════════════════
    # 7. PORTE_1V_INT_COMPL — Porte 1 Vt int. + compl.
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_1V_INT_COMPL":
        result["debitage"] = [
            ("40B110", "L", 1),
            ("40B110", "H", 1),
            ("40B221", "L - 45", 2),
            ("40B221", "H - 31", 2),
            ("voir page 30", "L - 193", 2),
            ("voir page 30", "H - 211", 2),
            ("40B530", "L - 113", 1),
        ]
        result["vitrage"] = {"formule": "L-211 × H-196", "quantite": 1}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 6),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+4H"),
            ("SBE120", "Joint central", "m", "1L+2H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("SBM110", "Paumelle deux corps", "pce", 3),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 4),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 4),
            ("40M740", "Jeu bouchon complément ouvrant", "pce", 1),
        ]

    # ═══════════════════════════════════════════════════════
    # 8. PORTE_1V_EXT_COMPL — Porte 1 Vt ext. + compl.
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_1V_EXT_COMPL":
        result["debitage"] = [
            ("40B130", "L", 1),
            ("40B130", "H", 1),
            ("40B222", "L - 77", 2),
            ("40B222", "H - 47", 2),
            ("voir page 30", "L - 225", 2),
            ("voir page 30", "H - 237", 2),
            ("40B530", "L - 145", 1),
        ]
        result["vitrage"] = {"formule": "L-242 × H-212", "quantite": 1}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 8),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+4H"),
            ("SBE120", "Joint central", "m", "1L+2H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("SBM110", "Paumelle deux corps", "pce", 3),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 4),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 4),
            ("40M741", "Jeu bouchon compliment ouvrant", "pce", 1),
        ]

    # ═══════════════════════════════════════════════════════
    # 9. PORTE_1V_INT_PLINTHE — Porte 1 Vt int. + plinthe
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_1V_INT_PLINTHE":
        result["debitage"] = [
            ("40B130", "L", 1),
            ("40B130", "H", 1),
            ("40B221", "L - 77", 2),
            ("40B221", "H - 47", 1),
            ("voir page 30", "L - 225", 1),
            ("voir page 30", "H - 262", 2),
            ("40B330", "1disq: L-225", 1),
            ("40B330", "3disq: L-216", 1),
            ("40B520", "L - 225", 1),
        ]
        result["vitrage"] = {"formule": "L-242 × H-237", "quantite": 1}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 6),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "3L+4H"),
            ("SBE120", "Joint central", "m", "1L+2H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("SBM110", "Paumelle deux corps", "pce", 3),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 2),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 10. PORTE_1V_EXT_PLINTHE — Porte 1 Vt ext. + plinthe
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_1V_EXT_PLINTHE":
        result["debitage"] = [
            ("40B130", "L", 1),
            ("40B130", "H", 1),
            ("40B222", "L - 77", 2),
            ("40B222", "H - 47", 1),
            ("voir page 30", "L - 225", 1),
            ("voir page 30", "H - 262", 2),
            ("40B330", "1disq: L-225", 1),
            ("40B330", "3disq: L-216", 1),
            ("40B520", "L - 225", 1),
        ]
        result["vitrage"] = {"formule": "L-242 × H-237", "quantite": 1}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 6),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "3L+4H"),
            ("SBE120", "Joint central", "m", "1L+2H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("SBM110", "Paumelle deux corps", "pce", 3),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 2),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 11. PORTE_2V_INT_COMPL — Porte 2 Vtx int. + compl.
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_2V_INT_COMPL":
        result["debitage"] = [
            ("40B130", "L", 1),
            ("40B130", "H", 1),
            ("40B221", "(L - 82) / 2", 4),
            ("40B221", "H - 47", 4),
            ("voir page 30", "(L - 378) / 2", 4),
            ("voir page 30", "H - 237", 4),
            ("40B230", "H - 81", 1),
            ("40B530", "(L - 218) / 2", 2),
        ]
        result["vitrage"] = {"formule": "(L-413)/2 × H-212", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 10),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+8H"),
            ("SBE120", "Joint central", "m", "1L+3H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("40M711", "Jeu battement central", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 6),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM495", "Verrou vantail secondaire", "pce", 2),
            ("SBM525", "Plaque de verrouillage au sol", "pce", 1),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 8),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 8),
            ("40M740", "Jeu bouchon complément ouvrant", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 12. PORTE_2V_INT_COMPL_TUB — Porte 2 Vtx int. + compl. (petit tub.)
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_2V_INT_COMPL_TUB":
        result["debitage"] = [
            ("40B110", "H", 1),
            ("40B110", "L", 1),
            ("40B211", "(L - 50) / 2", 1),
            ("40B211", "H - 31", 4),
            ("voir page 30", "(L - 346) / 2", 4),
            ("voir page 30", "H - 211", 4),
            ("40B230", "H - 65", 1),
            ("40B530", "(L - 186) / 2", 1),
        ]
        result["vitrage"] = {"formule": "(L-382)/2 × H-196", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 10),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+8H"),
            ("SBE120", "Joint central", "m", "1L+3H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("40M711", "Jeu bouchon de battement", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 6),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM495", "Verrouillage vantail secondaire", "pce", 2),
            ("SBM525", "Plaque de verrouillage au sol", "pce", 1),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 8),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 8),
            ("40M741", "Jeu bouchon compliment ouvrant", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 13. PORTE_2V_EXT_COMPL — Porte 2 Vtx ext. + compl.
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_2V_EXT_COMPL":
        result["debitage"] = [
            ("40B130", "L", 1),
            ("40B130", "H", 1),
            ("40B222", "(L - 82) / 2", 4),
            ("40B222", "H - 47", 4),
            ("voir page 30", "(L - 378) / 2", 4),
            ("voir page 30", "H - 237", 4),
            ("40B230", "H - 81", 1),
            ("40B530", "(L - 218) / 2", 2),
        ]
        result["vitrage"] = {"formule": "(L-413)/2 × H-212", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 10),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "4L+8H"),
            ("SBE120", "Joint central", "m", "1L+3H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("40M711", "Jeu battement central", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 6),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM495", "Verrou vantail secondaire", "pce", 2),
            ("SBM525", "Plaque de verrouillage au sol", "pce", 1),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 8),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 8),
            ("40M740", "Jeu bouchon complément ouvrant", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 14. PORTE_2V_INT_PLINTHE — Porte 2 Vtx int. + plinthe
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_2V_INT_PLINTHE":
        result["debitage"] = [
            ("40B130", "L", 1),
            ("40B130", "H", 1),
            ("40B221", "(L - 82) / 2", 2),
            ("40B221", "H - 47", 2),
            ("voir page 30", "(L - 378) / 2", 4),
            ("voir page 30", "H - 262", 4),
            ("40B230", "H - 81", 1),
            ("40B330", "1disq: (L-378)/2", 2),
            ("40B330", "3disq: (L-360)/2", 2),
            ("40B520", "(L - 378) / 2", 2),
        ]
        result["vitrage"] = {"formule": "(L-413)/2 × H-237", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 6),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "3L+8H"),
            ("SBE120", "Joint central", "m", "1L+3H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("40M711", "Jeu battement central", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 6),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM495", "Verrou vantail secondaire", "pce", 2),
            ("SBM525", "Plaque de verrouillage au sol", "pce", 1),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 4),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 4),
        ]

    # ═══════════════════════════════════════════════════════
    # 15. PORTE_2V_EXT_PLINTHE — Porte 2 Vtx ext. + plinthe
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_2V_EXT_PLINTHE":
        result["debitage"] = [
            ("40B130", "L", 1),
            ("40B130", "H", 1),
            ("40B222", "(L - 82) / 2", 2),
            ("40B222", "H - 47", 2),
            ("voir page 30", "(L - 378) / 2", 4),
            ("voir page 30", "H - 262", 4),
            ("40B230", "H - 81", 1),
            ("40B330", "1disq: (L-378)/2", 2),
            ("40B330", "3disq: (L-360)/2", 2),
            ("40B520", "(L - 378) / 2", 2),
        ]
        result["vitrage"] = {"formule": "(L-413)/2 × H-237", "quantite": 2}
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 6),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "3L+8H"),
            ("SBE120", "Joint central", "m", "1L+3H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("40M711", "Jeu battement central", "pce", 1),
            ("SBM110", "Paumelle deux corps", "pce", 6),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM495", "Verrou vantail secondaire", "pce", 2),
            ("SBM525", "Plaque de verrouillage au sol", "pce", 1),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA130", "Équerre d'alignement dormant", "pce", 2),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 4),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 4),
        ]

    # ═══════════════════════════════════════════════════════
    # 16. PORTE_1V_FIXE_EXT — Porte 1 Vt + Fixe (ext.)
    # ═══════════════════════════════════════════════════════
    elif type_code == "PORTE_1V_FIXE_EXT":
        result["debitage"] = [
            ("40B130", "1disq: L1-26", 1),
            ("40B130", "3disq: L1-21.5", 1),
            ("40B130", "H", 1),
            ("40B130", "L", 1),
            ("40B222", "L2-117", 1),
            ("40B222", "H-76", 1),
            ("voir page 30", "L2-265", 2),
            ("voir page 30", "H-291", 2),
            ("voir page 30", "L1-70", 2),
            ("voir page 30", "H-130", 2),
            ("40B540", "L2-61", 1),
            ("40B540", "H-39.5", 1),
            ("40B320", "1disq: H-44", 1),
            ("40B330", "3disq: H-39.5", 1),
            ("40B330", "1disq: L2-265", 1),
            ("40B520", "3disq: L2-256", 1),
        ]
        result["vitrage"] = {
            "formule": "Fixe: L1-88 × H-106 | Ouvrant: L2-283 × H-267",
            "quantite": 2,
        }
        result["accessories"] = [
            ("GA110", "Équerre d'assemblage", "pce", 5),
            ("SBE110", "Joint de battement et vitrage extérieur", "m", "3L+6H"),
            ("SBE120", "Joint central", "m", "1L+2H"),
            ("SBE310", "Angle de joint central", "pce", 2),
            ("SBM110", "Paumelle deux corps", "pce", 3),
            ("SBM425", "Serrure porte avec gâche réglable", "pce", 1),
            ("SBM540", "Cache cylindre", "pce", 2),
            ("SBM220", "Béquille de porte", "pce", 1),
            ("SBA220", "Tasseau traverse 40B320", "pce", 2),
            ("SBA130", "Équerre d'alignement dormant", "pce", 3),
            ("SBA140", "Équerre d'alignement intérieur", "pce", 2),
            ("SBA141", "Équerre d'alignement extérieur", "pce", 2),
        ]

    # ═══════════════════════════════════════════════════════
    # 17. COUVRE_JOINT_3C — Couvre-joint 3 côtés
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
    # 18. COUVRE_JOINT_4C — Couvre-joint 4 côtés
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
# API قديم (للتوافق)
# ═══════════════════════════════════════════════════════════
def calculate_snapen_sb40_door(L, H, opening_type):
    """الواجهة القديمة — ترجع نوع افتراضي."""
    return calculate_sb40(L, H, opening_type, "PORTE_1V_INT_PLINTHE")


def get_accessories():
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return ACCESSOIRES_REF