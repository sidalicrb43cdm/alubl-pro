"""
Système EX45 PRESTIGE — Menuiserie Battante (Profal/TPR)
17 types — Barre 6.5 m
"""


def calculate_ex45(L, H, opening_type, type_code):
    """
    يحسب تفاصيل القص لنظام EX45 PRESTIGE.
    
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
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1210", "L - 44", 2),
            ("EX45 1210", "H - 44", 2),
            ("EX45 1311", "L - 134", 2),
            ("EX45 1311", "H - 154", 2),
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
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 2. Fenêtre à la française 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FF2V_LA" or type_code == "FF2V_LD":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1210", "(L - 87) / 2", 2),
            ("EX45 1210", "H - 44", 2),
            ("EX45 1211", "H - 110", 1),
            ("EX45 1311", "(L - 177) / 2", 2),
            ("EX45 1311", "H - 154", 2),
            ("40 108", "(L - 92) / 2", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 257) / 2 × H - 148 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint clé vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 4. Fenêtre à Soufflet LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FS_LA":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1210", "L - 44", 2),
            ("EX45 1210", "H - 44", 2),
            ("EX45 1311", "L - 134", 2),
            ("EX45 1311", "H - 154", 2),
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
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A140", "Compas à soufflet", "pce", 2),
            ("EX45 A160", "Loqueteau soufflet", "pce", 1),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 5. Fenêtre à Soufflet LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FS_LD":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1210", "L - 44", 2),
            ("EX45 1210", "H - 44", 2),
            ("EX45 1319", "L - 134", 2),
            ("EX45 1319", "H - 154", 2),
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
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A140", "Compas à soufflet", "pce", 2),
            ("EX45 A160", "Loqueteau soufflet", "pce", 1),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 6. Fenêtre Pivotante LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "FP_LA":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1217", "L - 44", 2),
            ("EX45 1217", "H - 44", 2),
            ("EX45 1311", "L - 134", 2),
            ("EX45 1311", "H - 154", 2),
            ("40 108", "L - 10", 1),
            ("EX45 1119", "H - 100", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 242 × H - 242 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A1119", "Inverseur pivotante", "pce", 1),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 7. Porte-Fenêtre à la française 1 Vt LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF1V_LA":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1212", "L - 44", 2),
            ("EX45 1212", "H - 44", 2),
            ("EX45 1311", "L - 134", 2),
            ("EX45 1311", "H - 154", 2),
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
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 8. Porte-Fenêtre à la française 1 Vt LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF1V_LD":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1212", "L - 44", 2),
            ("EX45 1212", "H - 44", 2),
            ("EX45 1319", "L - 134", 2),
            ("EX45 1319", "H - 154", 2),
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
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 9. Porte-Fenêtre à la française 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF2V_LA":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1212", "(L - 87) / 2", 2),
            ("EX45 1212", "H - 44", 2),
            ("EX45 1211", "H - 110", 1),
            ("EX45 1311", "(L - 177) / 2", 2),
            ("EX45 1311", "H - 154", 2),
            ("40 108", "(L - 92) / 2", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 257) / 2 × H - 148 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint clé vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 10. Porte-Fenêtre à la française 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PFF2V_LD":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1212", "(L - 87) / 2", 2),
            ("EX45 1212", "H - 44", 2),
            ("EX45 1211", "H - 110", 1),
            ("EX45 1319", "(L - 177) / 2", 2),
            ("EX45 1319", "H - 154", 2),
            ("40 108", "(L - 92) / 2", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 257) / 2 × H - 148 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint clé vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 11. Porte à la française 1 Vt LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "P1V_LA":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1213", "L - 44", 2),
            ("EX45 1213", "H - 44", 2),
            ("EX45 1115", "L - 44", 1),
            ("EX45 1116", "L - 44", 1),
            ("EX45 1311", "L - 134", 2),
            ("EX45 1311", "H - 154", 2),
            ("EX45 1410", "H - 143", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 148 × H - 276 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A175", "Gâche au sol", "pce", 1),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 12. Porte à la française 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "P2V_LA":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1213", "(L - 87) / 2", 2),
            ("EX45 1213", "H - 44", 2),
            ("EX45 1214", "H - 110", 1),
            ("EX45 1115", "L - 44", 1),
            ("EX45 1116", "L - 44", 1),
            ("EX45 1311", "(L - 177) / 2", 2),
            ("EX45 1311", "H - 154", 2),
            ("EX45 1410", "H - 143", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 257) / 2 × H - 276 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX45 A175", "Gâche au sol", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint clé vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 13. Porte à la française 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "P2V_LD":
        result["debitage"] = [
            ("EX45 1125", "L", 2),
            ("EX45 1125", "H", 2),
            ("EX45 1213", "(L - 87) / 2", 2),
            ("EX45 1213", "H - 44", 2),
            ("EX45 1214", "H - 110", 1),
            ("EX45 1115", "L - 44", 1),
            ("EX45 1116", "L - 44", 1),
            ("EX45 1319", "(L - 177) / 2", 2),
            ("EX45 1319", "H - 154", 2),
            ("EX45 1410", "H - 143", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 257) / 2 × H - 276 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX45 A175", "Gâche au sol", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint clé vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 14. Porte Va et Vient 1 Vt LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PVV1V_LA" or type_code == "PVV1V_LA_V2":
        result["debitage"] = [
            ("EX45 1126", "L", 2),
            ("EX45 1126", "H", 2),
            ("EX45 1117", "L - 44", 2),
            ("EX45 1117", "H - 44", 2),
            ("EX45 1115", "L - 44", 1),
            ("EX45 1116", "L - 44", 1),
            ("EX45 1311", "L - 134", 2),
            ("EX45 1311", "H - 154", 2),
            ("EX45 1411", "H - 143", 1),
            ("EX45 1412", "H - 143", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "L - 295 × H - 301 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 1),
            ("EX45 A132", "Renvoi de tringle", "pce", 2),
            ("EX45 A134", "Gâche", "pce", 1),
            ("EX45 A153", "Clip de parclose", "pce", 10),
            ("EX45 A175", "Gâche au sol", "pce", 1),
            ("EX45 A176", "Rosette", "pce", 2),
            ("465 40", "Pivot de sol", "pce", 2),
            ("466 40", "Pivot haut", "pce", 2),
            ("467 40", "Penture basse", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "2L+2H"),
            ("EX45 N103", "Joint de battement", "m", "2L+2H"),
            ("EX45 N105", "Joint clé vitrage", "m", "2L+2H"),
            ("N52 035", "Joint de bourrage", "m", "2L+2H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 16. Porte Va et Vient 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PVV2V_LA" or type_code == "PVV2V_LA_V2":
        result["debitage"] = [
            ("EX45 1126", "L", 2),
            ("EX45 1126", "H", 2),
            ("EX45 1117", "(L - 87) / 2", 2),
            ("EX45 1117", "H - 44", 2),
            ("EX45 1414", "H - 110", 1),
            ("EX45 1115", "L - 44", 1),
            ("EX45 1116", "L - 44", 1),
            ("EX45 1311", "(L - 177) / 2", 2),
            ("EX45 1311", "H - 154", 2),
            ("EX45 1411", "H - 143", 1),
            ("EX45 1412", "H - 143", 1),
            ("TW60 1314", "H - 288", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 402) / 2 × H - 301 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A112", "Équerre à sertir 15/34", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX45 A130", "Crémone ALBA", "pce", 2),
            ("EX45 A132", "Renvoi de tringle", "pce", 4),
            ("EX45 A134", "Gâche", "pce", 2),
            ("EX45 A153", "Clip de parclose", "pce", 20),
            ("EX45 A175", "Gâche au sol", "pce", 2),
            ("EX45 A176", "Rosette", "pce", 4),
            ("465 40", "Pivot de sol", "pce", 4),
            ("466 40", "Pivot haut", "pce", 4),
            ("467 40", "Penture basse", "pce", 4),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("EX45 N101", "Joint central", "m", "4L+3H"),
            ("EX45 N103", "Joint de battement", "m", "4L+4H"),
            ("EX45 N105", "Joint clé vitrage", "m", "4L+4H"),
            ("N52 035", "Joint de bourrage", "m", "4L+4H"),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (17 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("FF1V_LA",       "Fenêtre à la française 1 Vt LA"),
    ("FF2V_LA",       "Fenêtre à la française 2 Vtx LA"),
    ("FF2V_LD",       "Fenêtre à la française 2 Vtx LD"),
    ("FS_LA",         "Fenêtre à Soufflet LA"),
    ("FS_LD",         "Fenêtre à Soufflet LD"),
    ("FP_LA",         "Fenêtre Pivotante LA"),
    ("PFF1V_LA",      "Porte-Fenêtre à la française 1 Vt LA"),
    ("PFF1V_LD",      "Porte-Fenêtre à la française 1 Vt LD"),
    ("PFF2V_LA",      "Porte-Fenêtre à la française 2 Vtx LA"),
    ("PFF2V_LD",      "Porte-Fenêtre à la française 2 Vtx LD"),
    ("P1V_LA",        "Porte à la française 1 Vt LA"),
    ("P2V_LA",        "Porte à la française 2 Vtx LA"),
    ("P2V_LD",        "Porte à la française 2 Vtx LD"),
    ("PVV1V_LA",      "Porte Va et Vient 1 Vt LA"),
    ("PVV1V_LA_V2",   "Porte Va et Vient 1 Vt LA (Var 2)"),
    ("PVV2V_LA",      "Porte Va et Vient 2 Vtx LA"),
    ("PVV2V_LA_V2",   "Porte Va et Vient 2 Vtx LA (Var 2)"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# Kits OB/OF (TW60)
# ═══════════════════════════════════════════════════════════
KITS_OB_OF = {
    "TW60 A200": {
        "nom": "Kit OB 1 vantail droite T1",
        "type": "Oscillo-Battant",
    },
    "TW60 A201": {
        "nom": "Kit OB 1 vantail gauche T1",
        "type": "Oscillo-Battant",
    },
    "TW60 A202": {
        "nom": "Kit OF 1 vantail droite (Paumelles invisibles)",
        "type": "Oscillo-Fixe",
    },
    "TW60 A203": {
        "nom": "Kit OF 1 vantail gauche (Paumelles invisibles)",
        "type": "Oscillo-Fixe",
    },
    "TW60 A205": {
        "nom": "Kit OB 2 vantaux droite T1",
        "type": "Oscillo-Battant",
    },
    "TW60 A206": {
        "nom": "Kit OB 2 vantaux gauche T1",
        "type": "Oscillo-Battant",
    },
    "TW60 A208": {
        "nom": "Kit OF 2 vantaux droite (Paumelles invisibles)",
        "type": "Oscillo-Fixe",
    },
    "TW60 A211": {
        "nom": "Kit OB 1 vantail droite T2",
        "type": "Oscillo-Battant",
    },
    "TW60 A212": {
        "nom": "Kit OB 1 vantail gauche T2",
        "type": "Oscillo-Battant",
    },
    "TW60 A215": {
        "nom": "Kit OB 2 vantaux gauche T2",
        "type": "Oscillo-Battant",
    },
    "TW60 A216": {
        "nom": "Kit OB 2 vantaux droite T2",
        "type": "Oscillo-Battant",
    },
    "TW60 A220": {
        "nom": "Gabarit pour OB",
        "type": "Accessoire",
    },
}

KITS_EX45 = {
    "EX45 A001": {
        "nom": "Kit fenêtre battante 1 vantail",
        "type": "Battante",
    },
    "EX45 A002": {
        "nom": "Kit fenêtre battante 2 vantaux",
        "type": "Battante",
    },
    "EX45 A003": {
        "nom": "Kit Oscillo-battante avec crémone ALBA 1 Vt",
        "type": "OB",
    },
    "EX45 A004": {
        "nom": "Kit Oscillo-battante avec crémone ALBA 2 Vtx",
        "type": "OB",
    },
    "EX45 A005": {
        "nom": "Kit fenêtre battante 1 vantail avec crémone ALBA",
        "type": "Battante",
    },
    "EX45 A129": {
        "nom": "Kit Crémone carré",
        "type": "Accessoire",
    },
}


def get_kits_ob_of():
    """يرجع كيتات OB/OF."""
    return KITS_OB_OF


def get_kits_ex45():
    """يرجع كيتات EX45."""
    return KITS_EX45


# ═══════════════════════════════════════════════════════════
# Joints
# ═══════════════════════════════════════════════════════════
JOINTS = {
    "EX45 N101": "Joint central",
    "EX45 N102": "Joint d'angle central",
    "EX45 N103": "Joint de battement",
    "EX45 N105": "Joint de vitrage 3mm",
    "EX45 N107": "Joint brosse 11mm",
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
# API — نفس بنية snapen
# ═══════════════════════════════════════════════════════════
def get_accessories(type_code="FF1V_LA"):
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return calculate_ex45(1400, 2150, "interieur", type_code)["accessories"]