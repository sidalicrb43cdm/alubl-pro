"""
Système 40 ELLIPSE — Menuiserie Battante (Profal/TPR)
14 types — Barre 6.5 m
"""

# ═══════════════════════════════════════════════════════════
# جدول Parclose (صفحة 84)
# ═══════════════════════════════════════════════════════════
PARCLOSE_TABLE = {
    "arrondie_v1": {
        6:  ("40 410", "N242", "N52 036"),
        8:  ("40 410", "N242", "N52 035"),
        10: ("40 410", "N242", "N52 034"),
        16: ("40 411", "N242", "N52 037"),
        18: ("40 411", "N242", "N52 036"),
        20: ("40 411", "N242", "N52 035"),
    },
    "arrondie_v2": {
        4:  ("40 134", "N242", "N52 035"),
        5:  ("40 134", "N242", "N52 034"),
        6:  ("40 166", "N242", "N52 035"),
        8:  ("40 168", "N242", "N52 037"),
        10: ("40 168", "N242", "N52 036"),
        12: ("40 168", "N242", "N52 035"),
        14: ("40 135", "N242", "N52 037"),
        16: ("40 135", "N242", "N52 036"),
        18: ("40 135", "N242", "N52 035"),
    },
    "droite_v3": {
        4:  ("40 109", "N242", "N52 035"),
        6:  ("40 139", "N242", "N52 035"),
        8:  ("40 110", "N242", "N52 037"),
        10: ("40 110", "N242", "N52 036"),
        12: ("40 110", "N242", "N52 035"),
        14: ("40 111", "N242", "N52 037"),
        16: ("40 111", "N242", "N52 036"),
        18: ("40 111", "N242", "N52 035"),
        22: ("40 129", "N242", "N52 037"),
        24: ("40 129", "N242", "N52 036"),
        26: ("40 129", "N242", "N52 035"),
    },
}


def get_parclose(epaisseur, variante="arrondie_v1"):
    """يرجع (parclose_ref, joint_ext, joint_int)."""
    return PARCLOSE_TABLE.get(variante, {}).get(epaisseur)


# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (14 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("F1V_LA_V1", "Fenêtre Battante 1 Vt LA (Var 1)"),
    ("F1V_LA_V2", "Fenêtre Battante 1 Vt LA (Var 2)"),
    ("F2V_LD",    "Fenêtre Battante 2 Vtx LD"),
    ("FS_LA",     "Fenêtre à Soufflet LA"),
    ("FS_LD",     "Fenêtre à Soufflet LD"),
    ("PB1V_LA",   "Porte Battante 1 Vt LA"),
    ("PB1V_LD",   "Porte Battante 1 Vt LD"),
    ("PB2V_LA",   "Porte Battante 2 Vtx LA"),
    ("PF1V_LA",   "Porte-Fenêtre 1 Vt LA"),
    ("PF1V_LD",   "Porte-Fenêtre 1 Vt LD"),
    ("PF2V_LA",   "Porte-Fenêtre 2 Vtx LA"),
    ("PF2V_LD",   "Porte-Fenêtre 2 Vtx LD"),
    ("PVV2V_LD",  "Porte Va et Vient 2 Vtx LD"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# الحساب الرئيسي
# ═══════════════════════════════════════════════════════════

def calculate_40ellipse(L, H, opening_type, type_code):
    """
    يحسب تفاصيل القص لنظام 40 ELLIPSE.
    
    Args:
        L: العرض (مم)
        H: الارتفاع (مم)
        opening_type: "interieur" أو "exterieur"
        type_code: كود النوع
    
    Returns:
        dict مع debitage, vitrage, accessories
    """
    result = {
        "debitage": [],
        "vitrage": {"formule": "", "quantite": 1},
        "accessories": [],
    }

    # ─── 1. Fenêtre Battante 1 Vt LA (Var 1) ───
    if type_code == "F1V_LA_V1":
        result["debitage"] = [
            ("40 402", "L", 2),
            ("40 402", "H + 70", 2),
            ("40 401", "L - 42", 2),
            ("40 401", "H - 42", 2),
            ("40 410", "L - 140", 2),
            ("40 410", "H - 140", 2),
            ("40 108", "L - 108", 1),
            ("40 107", "H - 252", 1),
        ]
        result["vitrage"] = {
            "formule": f"{L - 154:.0f} x {H - 154:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("732 40", "Vérin de pose", "pce", 6),
            ("364 40", "Équerre d'assemblage", "pce", 8),
            ("118 40", "Équerre d'alignement dormant", "pce", 4),
            ("108 40", "Équerre d'alignement ouvrant", "pce", 4),
            ("361 40", "Paumelle (téflon naturelle)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("176 40", "Renvoi de tringle", "pce", 2),
            ("370 40", "Embout de tringle", "pce", 2),
            ("034 40", "Gâche", "paire", 1),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("410 40", "Clip de parclose", "pce", 12),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint clé de vitrage", "m", "2L+2H"),
        ]

    # ─── 2. Fenêtre Battante 1 Vt LA (Var 2) ───
    elif type_code == "F1V_LA_V2":
        result["debitage"] = [
            ("40 407", "L", 2),
            ("40 407", "H", 2),
            ("40 401", "L - 42", 2),
            ("40 401", "H - 42", 2),
            ("40 410", "L - 140", 2),
            ("40 410", "H - 140", 2),
            ("40 108", "L - 108", 1),
            ("40 107", "H - 252", 1),
            ("TW60 3165", "L + 60", 2),
            ("TW60 3165", "H + 60", 2),
        ]
        result["vitrage"] = {
            "formule": f"{L - 154:.0f} x {H - 154:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 6),
            ("364 40", "Équerre d'assemblage", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("108 40", "Équerre d'alignement ouvrant", "pce", 4),
            ("361 40", "Paumelle", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("176 40", "Renvoi de tringle", "pce", 2),
            ("370 40", "Embout de tringle", "pce", 2),
            ("034 40", "Gâche", "paire", 1),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("410 40", "Clip de parclose", "pce", 12),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint clé de vitrage", "m", "2L+2H"),
        ]

    # ─── 3. Fenêtre Battante 2 Vtx LD ───
    elif type_code == "F2V_LD":
        result["debitage"] = [
            ("40 407", "L", 2),
            ("40 407", "H", 2),
            ("40 100", "(L - 47) / 2", 2),
            ("40 100", "H - 42", 2),
            ("40 112", "H - 108", 1),
            ("40 139", "(L - 243) / 2", 2),
            ("40 139", "H - 182", 2),
            ("40 107", "H - 252", 1),
            ("40 108", "(L - 139) / 2", 2),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 2),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 272) / 2 x H - 154 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 6),
            ("364 40", "Équerre d'assemblage", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("361 40", "Paumelle", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("176 40", "Renvoi de tringle", "pce", 2),
            ("370 40", "Embout de tringle", "pce", 2),
            ("034 40", "Gâche", "paire", 1),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("260 40", "Embout battement central", "pce", 1),
            ("479 40", "Kit semi fixe", "pce", 1),
            ("N243", "Joint de battement", "m", "4L+7H"),
            ("N242", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint clé de vitrage", "m", "4L+4H"),
        ]

    # ─── 4. Fenêtre à Soufflet LA ───
    elif type_code == "FS_LA":
        result["debitage"] = [
            ("40 402", "L + 70", 2),
            ("40 402", "H + 70", 2),
            ("40 401", "L - 42", 2),
            ("40 401", "H - 42", 2),
            ("40 410", "L - 140", 2),
            ("40 410", "H - 140", 2),
            ("40 108", "L - 108", 1),
        ]
        result["vitrage"] = {
            "formule": f"{L - 154:.0f} x {H - 154:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 6),
            ("364 40", "Équerre d'assemblage", "pce", 8),
            ("118 40", "Équerre d'alignement dormant", "pce", 4),
            ("108 40", "Équerre d'alignement ouvrant", "pce", 4),
            ("361 40", "Paumelle", "pce", 4),
            ("550 40", "Loqueteau soufflet", "pce", 1),
            ("180 40", "Compas d'arrêt", "pce", 1),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("410 40", "Clip de parclose", "pce", 12),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint clé de vitrage", "m", "2L+2H"),
        ]

    # ─── 5. Fenêtre à Soufflet LD ───
    elif type_code == "FS_LD":
        result["debitage"] = [
            ("40 407", "L", 2),
            ("40 407", "H", 2),
            ("40 100", "L - 42", 2),
            ("40 100", "H - 42", 2),
            ("40 139", "L - 140", 2),
            ("40 139", "H - 182", 2),
            ("TW60 3165", "L + 60", 2),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 2),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": f"{L - 154:.0f} x {H - 154:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 6),
            ("364 40", "Équerre d'assemblage", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("361 40", "Paumelle", "pce", 2),
            ("550 40", "Loqueteau soufflet", "pce", 1),
            ("180 40", "Compas d'arrêt", "pce", 1),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint clé de vitrage", "m", "2L+2H"),
        ]

    # ─── 6. Porte Battante 1 Vt LA ───
    elif type_code == "PB1V_LA":
        result["debitage"] = [
            ("40 402", "L + 70", 1),
            ("40 402", "H + 35", 2),
            ("40 403", "L - 42", 1),
            ("40 403", "H - 29", 2),
            ("40 131", "L - 46", 1),
            ("40 410", "L - 181", 2),
            ("40 410", "H - 167", 2),
            ("40 108", "L - 108", 1),
            ("40 107", "H - 239", 1),
        ]
        result["vitrage"] = {
            "formule": f"{L - 194:.0f} x {H - 181:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("A00 953", "Vérin", "pce", 2),
            ("732 40", "Vérin de pose", "pce", 10),
            ("364 40", "Équerre", "pce", 8),
            ("361 40", "Équerre", "pce", 3),
            ("EX45 A130", "Crémone", "pce", 1),
            ("176 40", "Rosace", "pce", 2),
            ("370 40", "Poignée", "pce", 2),
            ("034 40", "Paumelle", "paire", 1),
            ("EX60 A256", "Busette", "pce", 2),
            ("410 40", "Embase", "pce", 16),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint intérieur", "m", "2L+2H"),
        ]

    # ─── 7. Porte Battante 1 Vt LD ───
    elif type_code == "PB1V_LD":
        result["debitage"] = [
            ("40 408", "L", 2),
            ("40 408", "H", 2),
            ("40 150", "L - 42", 2),
            ("40 150", "H - 29", 2),
            ("40 121", "L - 196", 1),
            ("40 154", "L - 196", 1),
            ("40 139", "L - 206", 2),
            ("40 139", "H - 292", 2),
            ("40 161", "L - 30", 1),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("40 133", "(L - 190) / 2", 2),
        ]
        result["vitrage"] = {
            "formule": f"{L - 222:.0f} x {H - 255:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("A00 953", "Vis", "pce", 2),
            ("732 40", "Vérin de pose", "pce", 4),
            ("364 40", "Équerre", "pce", 8),
            ("EX45 A114", "Équerre", "pce", 4),
            ("362 40", "Paumelle porte", "pce", 4),
            ("831 40", "Serrure verticale", "pce", 1),
            ("882 40", "Cylindre", "pce", 1),
            ("EX45 A176", "Rosette", "pce", 1),
            ("037 40", "Gâche", "pce", 1),
            ("EX45 A165", "Béquille", "paire", 1),
            ("N243", "Joint de battement", "m", "2L+4H"),
            ("N242", "Joint de vitrage", "m", "4L+2H"),
            ("N52 035", "Joint intérieur", "m", "4L+2H"),
            ("031 22", "Joint brosse", "m", "2L"),
        ]

    # ─── 8. Porte Battante 2 Vtx LA ───
    elif type_code == "PB2V_LA":
        result["debitage"] = [
            ("40 402", "L + 70", 1),
            ("40 402", "H + 35", 2),
            ("40 403", "(L - 47) / 2", 2),
            ("40 403", "H - 29", 2),
            ("40 131", "L - 46", 1),
            ("40 112", "L - 51", 1),
            ("40 121", "(L - 305) / 2", 1),
            ("40 154", "(L - 305) / 2", 1),
            ("40 133", "(L - 190) / 2", 2),
            ("40 410", "(L - 325) / 2", 4),
            ("40 410", "H - 220", 4),
            ("40 107", "H - 252", 1),
            ("40 411", "(L - 325) / 2", 4),
        ]
        result["vitrage"] = {
            "formule": "(L - 351) / 2 x H - 233 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("A00 953", "Vis", "pce", 8),
            ("732 40", "Vérin de pose", "pce", 12),
            ("364 40", "Équerre", "pce", 8),
            ("EX45 A114", "Équerre", "pce", 2),
            ("108 40", "Équerre", "pce", 4),
            ("362 40", "Paumelle", "pce", 6),
            ("831 40", "Serrure", "pce", 1),
            ("882 40", "Cylindre", "pce", 1),
            ("EX45 A176", "Rosette", "pce", 1),
            ("037 40", "Gâche", "pce", 1),
            ("EX45 A165", "Béquille", "paire", 1),
            ("479 40", "Kit semi fixe", "pce", 1),
            ("034 40", "Gâche", "paire", 1),
            ("EX45 A175", "Gâche au sol", "pce", 1),
            ("410 40", "Clip parclose", "pce", 28),
            ("N243", "Joint de battement", "m", "2L+7H"),
            ("N242", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint intérieur", "m", "4L+4H"),
            ("031 22", "Joint brosse", "m", "2L"),
        ]

    # ─── 9. Porte-Fenêtre 1 Vt LA ───
    elif type_code == "PF1V_LA":
        result["debitage"] = [
            ("40 402", "L + 70", 1),
            ("40 402", "H + 35", 2),
            ("40 403", "L - 42", 1),
            ("40 403", "H - 29", 2),
            ("40 131", "L - 46", 1),
            ("40 104", "L - 170", 1),
            ("40 410", "L - 181", 2),
            ("40 410", "H - 167", 2),
            ("40 108", "L - 108", 1),
            ("40 107", "H - 239", 1),
        ]
        result["vitrage"] = {
            "formule": f"{L - 194:.0f} x {H - 181:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("A00 953", "Vérin", "pce", 2),
            ("732 40", "Vérin de pose", "pce", 10),
            ("364 40", "Équerre", "pce", 8),
            ("118 40", "Équerre alignement", "pce", 2),
            ("108 40", "Équerre", "pce", 4),
            ("361 40", "Équerre", "pce", 3),
            ("EX45 A130", "Crémone", "pce", 1),
            ("176 40", "Rosace", "pce", 2),
            ("370 40", "Poignée", "pce", 2),
            ("034 40", "Paumelle", "paire", 1),
            ("EX60 A256", "Busette", "pce", 2),
            ("410 40", "Embase", "pce", 16),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint intérieur", "m", "2L+2H"),
        ]

    # ─── 10. Porte-Fenêtre 1 Vt LD ───
    elif type_code == "PF1V_LD":
        result["debitage"] = [
            ("40 407", "L", 1),
            ("40 407", "H", 2),
            ("40 150", "L - 42", 1),
            ("40 150", "H - 29", 2),
            ("40 131", "L - 46", 1),
            ("40 104", "L - 164", 1),
            ("40 139", "L - 174", 2),
            ("40 139", "H - 203", 2),
            ("40 108", "L - 108", 1),
            ("40 107", "H - 239", 1),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
        ]
        result["vitrage"] = {
            "formule": f"{L - 188:.0f} x {H - 175:.0f} mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("A00 953", "Vis", "pce", 2),
            ("732 40", "Vérin de pose", "pce", 10),
            ("364 40", "Équerre", "pce", 8),
            ("118 40", "Équerre alignement", "pce", 2),
            ("108 40", "Équerre", "pce", 4),
            ("361 40", "Paumelle", "pce", 3),
            ("EX45 A130", "Crémone", "pce", 1),
            ("176 40", "Renvoi", "pce", 2),
            ("370 40", "Embout", "pce", 2),
            ("034 40", "Gâche", "paire", 1),
            ("EX60 A256", "Busette", "pce", 2),
            ("410 40", "Clip parclose", "pce", 16),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint intérieur", "m", "2L+2H"),
        ]

    # ─── 11. Porte-Fenêtre 2 Vtx LA ───
    elif type_code == "PF2V_LA":
        result["debitage"] = [
            ("40 402", "L + 70", 1),
            ("40 402", "H + 35", 2),
            ("40 403", "(L - 47) / 2", 2),
            ("40 403", "H - 29", 2),
            ("40 131", "L - 46", 1),
            ("40 112", "L - 51", 1),
            ("40 121", "(L - 305) / 2", 1),
            ("40 410", "(L - 325) / 2", 2),
            ("40 410", "H - 167", 2),
            ("40 108", "(L - 179) / 2", 2),
            ("40 107", "H - 239", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 352) / 2 x H - 181 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("A00 953", "Vérin", "pce", 2),
            ("732 40", "Vérin de pose", "pce", 12),
            ("364 40", "Équerre", "pce", 10),
            ("118 40", "Équerre alignement", "pce", 2),
            ("108 40", "Équerre", "pce", 8),
            ("362 40", "Équerre", "pce", 6),
            ("EX45 A130", "Crémone", "pce", 1),
            ("176 40", "Rosace", "pce", 2),
            ("370 40", "Poignée", "pce", 2),
            ("034 40", "Paumelle", "paire", 1),
            ("EX60 A256", "Busette", "pce", 2),
            ("260 40", "Cale", "pce", 1),
            ("479 40", "Cale", "pce", 1),
            ("410 40", "Embase", "pce", 28),
            ("N243", "Joint de battement", "m", "4L+7H"),
            ("N242", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint intérieur", "m", "4L+4H"),
        ]

    # ─── 12. Porte-Fenêtre 2 Vtx LD ───
    elif type_code == "PF2V_LD":
        result["debitage"] = [
            ("40 407", "L", 1),
            ("40 407", "H", 2),
            ("40 150", "(L - 47) / 2", 2),
            ("40 150", "H - 29", 2),
            ("40 131", "L - 46", 1),
            ("40 112", "H - 51", 1),
            ("40 121", "(L - 290) / 2", 1),
            ("40 139", "(L - 310) / 2", 2),
            ("40 139", "H - 203", 2),
            ("40 108", "(L - 179) / 2", 1),
            ("40 107", "H - 239", 1),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 339) / 2 x H - 175 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("A00 953", "Vis", "pce", 2),
            ("732 40", "Vérin de pose", "pce", 10),
            ("364 40", "Équerre", "pce", 10),
            ("EX45 A114", "Équerre alignement", "pce", 2),
            ("EX45 A130", "Crémone", "pce", 2),
            ("176 40", "Renvoi", "pce", 2),
            ("370 40", "Embout", "pce", 2),
            ("034 40", "Gâche", "paire", 2),
            ("260 40", "Embout battement central", "pce", 1),
            ("479 40", "Kit semi fixe", "pce", 1),
            ("N243", "Joint de battement", "m", "4L+7H"),
            ("N242", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint intérieur", "m", "4L+4H"),
        ]

    # ─── 13. Porte Va et Vient 2 Vtx LD ───
    elif type_code == "PVV2V_LD":
        result["debitage"] = [
            ("40 407", "L", 1),
            ("40 407", "H", 2),
            ("40 150", "(L - 47) / 2", 2),
            ("40 150", "H - 29", 2),
            ("40 131", "L - 46", 1),
            ("40 112", "H - 51", 1),
            ("40 139", "(L - 310) / 2", 2),
            ("40 139", "H - 203", 2),
            ("40 108", "(L - 179) / 2", 1),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 339) / 2 x H - 175 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 10),
            ("364 40", "Équerre d'assemblage", "pce", 12),
            ("EX45 A114", "Équerre", "pce", 2),
            ("EX45 A130", "Crémone", "pce", 2),
            ("176 40", "Rosace", "pce", 4),
            ("370 40", "Poignée", "pce", 4),
            ("465 40", "Pivot de sol", "pce", 2),
            ("466 40", "Pivot haut", "pce", 2),
            ("467 40", "Penture basse", "pce", 2),
            ("034 40", "Gâche", "paire", 2),
            ("479 40", "Kit semi fixe", "pce", 2),
            ("N243", "Joint de battement", "m", "4L+4H"),
            ("N242", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint intérieur", "m", "4L+4H"),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# API بسيط — نفس بنية snapen
# ═══════════════════════════════════════════════════════════
def get_accessories(type_code="F1V_LA_V1"):
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return calculate_40ellipse(1400, 2150, "interieur", type_code)["accessories"]