"""
Système TW60 CONFORT — Menuiserie Battante (Profal/TPR)
11 types — Barre 6.5 m
"""


def calculate_tw60(L, H, opening_type, type_code):
    """
    يحسب تفاصيل القص لنظام TW60 CONFORT.
    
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

    # ═══════════════════════════════════════════════════════════
    # 1. Fenêtre à la française 1 Vt LA
    # ═══════════════════════════════════════════════════════════
    if type_code == "FF1V_LA":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3210", "L - 84", 2),
            ("TW60 3210", "H - 84", 2),
            ("EX45 1310", "L - 194", 2),
            ("EX45 1310", "H - 194", 2),
            ("40 108", "L - 10", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 148 × H - 148 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 4),
            ("TW60 A330", "Radiateur à clipser", "pce", 2),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 2. Fenêtre à la française 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FF2V_LA":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3210", "(L - 157) / 2", 2),
            ("TW60 3210", "H - 84", 2),
            ("TW60 3220", "H - 110", 1),
            ("EX45 1310", "(L - 267) / 2", 2),
            ("EX45 1310", "H - 194", 2),
            ("40 108", "(L - 92) / 2", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 277) / 2 × H - 148 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 6),
            ("TW60 A330", "Radiateur à clipser", "pce", 4),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 3. Fenêtre à Soufflet LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FS_LA":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3210", "L - 84", 2),
            ("TW60 3210", "H - 84", 2),
            ("EX45 1310", "L - 194", 2),
            ("EX45 1310", "H - 194", 2),
            ("40 108", "L - 10", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 148 × H - 148 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 4),
            ("TW60 A330", "Radiateur à clipser", "pce", 2),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A126", "Compas à soufflet", "pce", 2),
            ("EX45 A160", "Loqueteau soufflet", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 4. Porte-Fenêtre à la française 1 Vt LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF1V_LA":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3230", "L - 84", 2),
            ("TW60 3230", "H - 84", 2),
            ("TW60 3140 (Option)", "L - 208", 1),
            ("TW60 3150 (Option)", "L - 208", 1),
            ("EX45 1310", "L - 190", 2),
            ("EX45 1310", "H - 190", 2),
            ("40 108", "L - 10", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 234 × H - 212 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 4),
            ("TW60 A330", "Radiateur à clipser", "pce", 2),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A175", "Gâche au sol", "pce", 1),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 5. Porte-Fenêtre à la française 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF2V_LA":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3230", "(L - 157) / 2", 2),
            ("TW60 3230", "H - 84", 2),
            ("TW60 3220", "H - 110", 1),
            ("EX45 1310", "(L - 267) / 2", 2),
            ("EX45 1310", "H - 190", 2),
            ("40 108", "(L - 92) / 2", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 369) / 2 × H - 212 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 6),
            ("TW60 A330", "Radiateur à clipser", "pce", 4),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A175", "Gâche au sol", "pce", 2),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 6. Fenêtre à la française 1 Vt LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FF1V_LD":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3216", "L - 84", 2),
            ("TW60 3216", "H - 84", 2),
            ("EX45 1312", "L - 194", 2),
            ("EX45 1312", "H - 194", 2),
            ("40 108", "L - 10", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 148 × H - 148 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 4),
            ("TW60 A330", "Radiateur à clipser", "pce", 2),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 7. Fenêtre à la française 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FF2V_LD":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3216", "(L - 157) / 2", 2),
            ("TW60 3216", "H - 84", 2),
            ("TW60 3220", "H - 110", 1),
            ("EX45 1312", "(L - 267) / 2", 2),
            ("EX45 1312", "H - 194", 2),
            ("40 108", "(L - 92) / 2", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 277) / 2 × H - 148 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 6),
            ("TW60 A330", "Radiateur à clipser", "pce", 4),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 8. Fenêtre à Soufflet LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FS_LD":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3216", "L - 84", 2),
            ("TW60 3216", "H - 84", 2),
            ("EX45 1312", "L - 194", 2),
            ("EX45 1312", "H - 194", 2),
            ("40 108", "L - 10", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 148 × H - 148 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 4),
            ("TW60 A330", "Radiateur à clipser", "pce", 2),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A126", "Compas à soufflet", "pce", 2),
            ("EX45 A160", "Loqueteau soufflet", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 9. Porte-Fenêtre à la française 1 Vt LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF1V_LD":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3236", "L - 84", 2),
            ("TW60 3236", "H - 84", 2),
            ("TW60 3140 (Option)", "L - 208", 1),
            ("TW60 3150 (Option)", "L - 208", 1),
            ("EX45 1312", "L - 190", 2),
            ("EX45 1312", "H - 190", 2),
            ("40 108", "L - 10", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 234 × H - 212 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 4),
            ("TW60 A330", "Radiateur à clipser", "pce", 2),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A175", "Gâche au sol", "pce", 1),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 10. Porte-Fenêtre à la française 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF2V_LD":
        result["debitage"] = [
            ("TW60 3126", "L", 2),
            ("TW60 3126", "H", 2),
            ("TW60 3236", "(L - 157) / 2", 2),
            ("TW60 3236", "H - 84", 2),
            ("TW60 3220", "H - 110", 1),
            ("EX45 1312", "(L - 267) / 2", 2),
            ("EX45 1312", "H - 190", 2),
            ("40 108", "(L - 92) / 2", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 369) / 2 × H - 212 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 6),
            ("TW60 A330", "Radiateur à clipser", "pce", 4),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A175", "Gâche au sol", "pce", 2),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint de vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 11. Fenêtre à la française 1 Vt OC (Oscillo-Coulissante)
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FF1V_OC":
        result["debitage"] = [
            ("TW60 3172", "L", 2),
            ("TW60 3172", "H", 2),
            ("TW60 3240", "L - 84", 2),
            ("TW60 3240", "H - 84", 2),
            ("TW60 3171", "L - 128", 2),
            ("TW60 3171", "H - 128", 2),
            ("40 108", "L - 10", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 128 × H - 128 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A329", "Équerre à sertir & visser", "pce", 4),
            ("TW60 A330", "Radiateur à clipser", "pce", 2),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A115", "Équerre d'alignement ouvrant", "pce", 4),
            ("EX45 A120", "Paumelle (téflon)", "pce", 4),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A256", "Busette d'évacuation", "pce", 2),
            ("TW60 N301", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint de vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (11 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("FF1V_LA",   "Fenêtre à la française 1 Vt LA"),
    ("FF2V_LA",   "Fenêtre à la française 2 Vtx LA"),
    ("FS_LA",     "Fenêtre à Soufflet LA"),
    ("PFF1V_LA",  "Porte-Fenêtre à la française 1 Vt LA"),
    ("PFF2V_LA",  "Porte-Fenêtre à la française 2 Vtx LA"),
    ("FF1V_LD",   "Fenêtre à la française 1 Vt LD"),
    ("FF2V_LD",   "Fenêtre à la française 2 Vtx LD"),
    ("FS_LD",     "Fenêtre à Soufflet LD"),
    ("PFF1V_LD",  "Porte-Fenêtre à la française 1 Vt LD"),
    ("PFF2V_LD",  "Porte-Fenêtre à la française 2 Vtx LD"),
    ("FF1V_OC",   "Fenêtre à la française 1 Vt OC"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# جدول Joints
# ═══════════════════════════════════════════════════════════
JOINTS = {
    "TW60 N301": "Joint central",
    "EX45 N103": "Joint de battement",
    "EX45 N105": "Joint de vitrage",
    "EX45 N107": "Joint brosse 8mm",
    "EX45 N108": "Joint brosse 16mm",
    "N52 034":   "Joint de bourrage -2mm",
    "N52 035":   "Joint de bourrage -3/4mm",
    "N52 036":   "Joint de bourrage -5/6mm",
    "N52 037":   "Joint de bourrage -7/8mm",
    "TW60 1314": "Tringle en polyamide",
}


def get_joints():
    """يرجع قاموس Joints."""
    return JOINTS


# ═══════════════════════════════════════════════════════════
# Kits OB/OF (من ملف EX45)
# ═══════════════════════════════════════════════════════════
KITS_OB_OF = {
    "TW60 A200": {"nom": "Kit OB 1 vantail droite T1", "type": "Oscillo-Battant"},
    "TW60 A201": {"nom": "Kit OB 1 vantail gauche T1", "type": "Oscillo-Battant"},
    "TW60 A202": {"nom": "Kit OF 1 vantail droite", "type": "Oscillo-Fixe"},
    "TW60 A203": {"nom": "Kit OF 1 vantail gauche", "type": "Oscillo-Fixe"},
    "TW60 A205": {"nom": "Kit OB 2 vantaux droite T1", "type": "Oscillo-Battant"},
    "TW60 A206": {"nom": "Kit OB 2 vantaux gauche T1", "type": "Oscillo-Battant"},
    "TW60 A208": {"nom": "Kit OF 2 vantaux droite", "type": "Oscillo-Fixe"},
    "TW60 A211": {"nom": "Kit OB 1 vantail droite T2", "type": "Oscillo-Battant"},
    "TW60 A212": {"nom": "Kit OB 1 vantail gauche T2", "type": "Oscillo-Battant"},
    "TW60 A215": {"nom": "Kit OB 2 vantaux gauche T2", "type": "Oscillo-Battant"},
    "TW60 A216": {"nom": "Kit OB 2 vantaux droite T2", "type": "Oscillo-Battant"},
    "TW60 A220": {"nom": "Gabarit pour OB", "type": "Accessoire"},
}


def get_kits_ob_of():
    """يرجع كيتات OB/OF."""
    return KITS_OB_OF


# ═══════════════════════════════════════════════════════════
# API — نفس بنية snapen
# ═══════════════════════════════════════════════════════════
def get_accessories(type_code="FF1V_LA"):
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return calculate_tw60(1400, 2150, "interieur", type_code)["accessories"]