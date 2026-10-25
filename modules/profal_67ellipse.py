"""
Système 67 ELLIPSE — Menuiserie Coulissante (Profal/TPR)
16 types — Barre 6.5 m
"""


def calculate_67ellipse(L, H, opening_type, type_code):
    """
    يحسب تفاصيل القص لنظام 67 ELLIPSE.
    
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
    # 1. Fenêtre Coulissante 2 Vtx LA (Option 1)
    # ═══════════════════════════════════════════════════════════
    if type_code == "F2V_LA":
        result["debitage"] = [
            ("67 102", "L + 2", 1),
            ("67 102", "H + 2", 2),
            ("67 104", "H", 4),
            ("67 105", "H", 2),
            ("67 106", "(L - 15) / 2", 2),
            ("67 114", "(L - 25) / 4", 2),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 13) / 2 × H - 51 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 12),
            ("67 A220", "Galet double réglable 160kg", "pce", 4),
            ("67 A120", "Cale pour double vitrage", "pce", 4),
            ("EX45 A114", "Équerre d'alignement", "pce", 2),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A252", "Bouchon butée montant central", "pce", 4),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    # 2. Fenêtre Coulissante 2 Vtx LA (Option 2)
    elif type_code == "F2V_LA_OPT2":
        result["debitage"] = [
            ("67 115", "L + 2", 1),
            ("67 115", "H + 2", 2),
            ("67 104", "H", 4),
            ("67 105", "H", 2),
            ("67 106", "(L - 15) / 2", 2),
            ("67 114", "(L - 25) / 4", 2),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 13) / 2 × H - 51 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 12),
            ("67 A220", "Galet double réglable 160kg", "pce", 4),
            ("67 A120", "Cale pour double vitrage", "pce", 4),
            ("EX45 A114", "Équerre d'alignement", "pce", 2),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A252", "Bouchon butée montant central", "pce", 4),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    # 3. Fenêtre Coulissante 3 Vtx LA
    elif type_code == "F3V_LA":
        result["debitage"] = [
            ("67 102", "L + 2", 1),
            ("67 102", "H + 2", 2),
            ("67 104", "H", 6),
            ("67 105", "H", 2),
            ("67 106", "(L - 15) / 3", 3),
            ("67 114", "(L - 25) / 4", 3),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 20) / 3 × H - 51 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 18),
            ("67 A220", "Galet double réglable 160kg", "pce", 6),
            ("67 A120", "Cale pour double vitrage", "pce", 6),
            ("EX45 A114", "Équerre d'alignement", "pce", 3),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A252", "Bouchon butée montant central", "pce", 6),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 3),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "3L+4H"),
        ]

    # 4. Fenêtre Coulissante 4 Vtx LA
    elif type_code == "F4V_LA":
        result["debitage"] = [
            ("67 102", "L + 2", 1),
            ("67 102", "H + 2", 2),
            ("67 104", "H", 8),
            ("67 105", "H", 2),
            ("67 106", "(L - 15) / 4", 4),
            ("67 114", "(L - 25) / 4", 4),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 30) / 4 × H - 51 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 24),
            ("67 A220", "Galet double réglable 160kg", "pce", 8),
            ("67 A120", "Cale pour double vitrage", "pce", 8),
            ("EX45 A114", "Équerre d'alignement", "pce", 4),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A252", "Bouchon butée montant central", "pce", 8),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 4),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # 5. Porte-Fenêtre Coulissante 2 Vtx LA
    elif type_code == "PF2V_LA":
        result["debitage"] = [
            ("67 102", "L + 2", 1),
            ("67 102", "H + 2", 2),
            ("67 104", "H", 4),
            ("67 105", "H", 2),
            ("67 106", "(L - 15) / 2", 2),
            ("67 114", "(L - 25) / 4", 2),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 13) / 2 × H - 51 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 12),
            ("67 A220", "Galet double réglable 160kg", "pce", 4),
            ("67 A120", "Cale pour double vitrage", "pce", 4),
            ("EX45 A114", "Équerre d'alignement", "pce", 2),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A252", "Bouchon butée montant central", "pce", 4),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    # 6. Porte-Fenêtre Coulissante 3 Vtx LA
    elif type_code == "PF3V_LA":
        result["debitage"] = [
            ("67 102", "L + 2", 1),
            ("67 102", "H + 2", 2),
            ("67 104", "H", 6),
            ("67 105", "H", 2),
            ("67 106", "(L - 15) / 3", 3),
            ("67 114", "(L - 25) / 4", 3),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 20) / 3 × H - 51 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 18),
            ("67 A220", "Galet double réglable 160kg", "pce", 6),
            ("67 A120", "Cale pour double vitrage", "pce", 6),
            ("EX45 A114", "Équerre d'alignement", "pce", 3),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A252", "Bouchon butée montant central", "pce", 6),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 3),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "3L+4H"),
        ]

    # 7. Fenêtre Coulissante 2 Vtx (Série 40)
    elif type_code == "F2V_40":
        result["debitage"] = [
            ("67 102", "L + 2", 1),
            ("67 102", "H + 2", 2),
            ("67 104", "H", 4),
            ("67 105", "H", 2),
            ("67 106", "(L - 15) / 2", 2),
            ("67 114", "(L - 25) / 4", 2),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 13) / 2 × H - 51 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 12),
            ("67 A220", "Galet double réglable 160kg", "pce", 4),
            ("67 A120", "Cale pour double vitrage", "pce", 4),
            ("EX45 A114", "Équerre d'alignement", "pce", 2),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A252", "Bouchon butée montant central", "pce", 4),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    # 8. Fenêtre Coulissante 2 Vtx LD
    elif type_code == "F2V_LD":
        result["debitage"] = [
            ("67 202", "L + 2", 1),
            ("67 202", "H + 2", 2),
            ("67 204", "H", 4),
            ("67 206", "H", 2),
            ("67 106", "(L - 15) / 2", 2),
            ("67 114", "(L - 25) / 4", 2),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 13) / 2 × H - 51 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 12),
            ("67 A220", "Galet double réglable 160kg", "pce", 4),
            ("67 A120", "Cale pour double vitrage", "pce", 4),
            ("EX45 A114", "Équerre d'alignement", "pce", 2),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A272", "Bouchon butée montant central LD", "pce", 4),
            ("67 A273", "Bouchon montant latéral LD", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    # 9. Fenêtre Coulissante 3 Vtx LD
    elif type_code == "F3V_LD":
        result["debitage"] = [
            ("67 202", "L + 2", 1),
            ("67 202", "H + 2", 2),
            ("67 204", "H", 6),
            ("67 206", "H", 2),
            ("67 106", "(L - 15) / 3", 3),
            ("67 114", "(L - 25) / 4", 3),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 20) / 3 × H - 51 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 18),
            ("67 A220", "Galet double réglable 160kg", "pce", 6),
            ("67 A120", "Cale pour double vitrage", "pce", 6),
            ("EX45 A114", "Équerre d'alignement", "pce", 3),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A272", "Bouchon butée montant central LD", "pce", 6),
            ("67 A273", "Bouchon montant latéral LD", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 3),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "3L+4H"),
        ]

    # 10. Fenêtre Coulissante 4 Vtx LD
    elif type_code == "F4V_LD":
        result["debitage"] = [
            ("67 202", "L + 2", 1),
            ("67 202", "H + 2", 2),
            ("67 204", "H", 8),
            ("67 206", "H", 2),
            ("67 106", "(L - 15) / 4", 4),
            ("67 114", "(L - 25) / 4", 4),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 30) / 4 × H - 51 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 24),
            ("67 A220", "Galet double réglable 160kg", "pce", 8),
            ("67 A120", "Cale pour double vitrage", "pce", 8),
            ("EX45 A114", "Équerre d'alignement", "pce", 4),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A272", "Bouchon butée montant central LD", "pce", 8),
            ("67 A273", "Bouchon montant latéral LD", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 4),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # 11. Fenêtre Coulissante 3 Vtx (3 Rails) LD
    elif type_code == "F3V_3R_LD":
        result["debitage"] = [
            ("67 203", "L + 2", 1),
            ("67 203", "H + 2", 2),
            ("67 204", "H", 6),
            ("67 206", "H", 2),
            ("67 106", "(L - 15) / 3", 3),
            ("67 114", "(L - 25) / 4", 3),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 20) / 3 × H - 51 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 18),
            ("67 A220", "Galet double réglable 160kg", "pce", 6),
            ("67 A120", "Cale pour double vitrage", "pce", 6),
            ("EX45 A114", "Équerre d'alignement", "pce", 3),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A272", "Bouchon butée montant central LD", "pce", 6),
            ("67 A273", "Bouchon montant latéral LD", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 3),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "3L+4H"),
        ]

    # 12. Porte-Fenêtre Coulissante 2 Vtx LD
    elif type_code == "PF2V_LD":
        result["debitage"] = [
            ("67 202", "L + 2", 1),
            ("67 202", "H + 2", 2),
            ("67 204", "H", 4),
            ("67 206", "H", 2),
            ("67 106", "(L - 15) / 2", 2),
            ("67 114", "(L - 25) / 4", 2),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 13) / 2 × H - 51 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 12),
            ("67 A220", "Galet double réglable 160kg", "pce", 4),
            ("67 A120", "Cale pour double vitrage", "pce", 4),
            ("EX45 A114", "Équerre d'alignement", "pce", 2),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A272", "Bouchon butée montant central LD", "pce", 4),
            ("67 A273", "Bouchon montant latéral LD", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 2),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    # 13. Porte-Fenêtre Coulissante 3 Vtx LD
    elif type_code == "PF3V_LD":
        result["debitage"] = [
            ("67 202", "L + 2", 1),
            ("67 202", "H + 2", 2),
            ("67 204", "H", 6),
            ("67 206", "H", 2),
            ("67 106", "(L - 15) / 3", 3),
            ("67 114", "(L - 25) / 4", 3),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 20) / 3 × H - 51 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 18),
            ("67 A220", "Galet double réglable 160kg", "pce", 6),
            ("67 A120", "Cale pour double vitrage", "pce", 6),
            ("EX45 A114", "Équerre d'alignement", "pce", 3),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A272", "Bouchon butée montant central LD", "pce", 6),
            ("67 A273", "Bouchon montant latéral LD", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 3),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "3L+4H"),
        ]

    # 14. Porte-Fenêtre Coulissante 4 Vtx LD
    elif type_code == "PF4V_LD":
        result["debitage"] = [
            ("67 202", "L + 2", 1),
            ("67 202", "H + 2", 2),
            ("67 204", "H", 8),
            ("67 206", "H", 2),
            ("67 106", "(L - 15) / 4", 4),
            ("67 114", "(L - 25) / 4", 4),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 30) / 4 × H - 51 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 24),
            ("67 A220", "Galet double réglable 160kg", "pce", 8),
            ("67 A120", "Cale pour double vitrage", "pce", 8),
            ("EX45 A114", "Équerre d'alignement", "pce", 4),
            ("67 A262", "Serrure encastrée à clef", "pce", 1),
            ("67 A272", "Bouchon butée montant central LD", "pce", 8),
            ("67 A273", "Bouchon montant latéral LD", "pce", 4),
            ("67 A260", "Fermeture automatique encastrée", "pce", 4),
            ("EX60 A256", "Busette antivent", "pce", 2),
            ("67 N105", "Joint U vitrage 20mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # 15. Coulissant Galandage 1 Vt Mono-Rail LA
    elif type_code == "GAL1V_LA":
        result["debitage"] = [
            ("67 111", "L + 2", 1),
            ("67 111", "H", 2),
            ("67 104", "H", 2),
            ("67 105", "H", 1),
            ("67 106", "L - 108", 1),
            ("67 114", "L - 72", 1),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("EX60 2411", "L - 100", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
            ("EX45 1510", "H", 2),
            ("031 22", "L", 2),
        ]
        result["vitrage"] = {
            "formule": "L - 119 × H - 151 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 4),
            ("732 40", "Vérin de pose", "pce", 10),
            ("67 A220", "Galet double réglable 160kg", "pce", 2),
            ("67 A120", "Cale pour double vitrage", "pce", 2),
            ("67 A250", "Étanchéité centrale", "pce", 2),
            ("67 A251", "Patin arrêtoir", "pce", 4),
            ("67 A252", "Bouchon butée montant central", "pce", 2),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A261", "Fermeture encastrée porte-fenêtre", "pce", 1),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    # 16. Coulissant Galandage 2 Vtx Mono-Rail LA
    elif type_code == "GAL2V_LA":
        result["debitage"] = [
            ("67 111", "L + 2", 1),
            ("67 111", "H", 2),
            ("67 104", "H", 4),
            ("67 105", "H", 2),
            ("67 106", "(L - 108) / 2", 2),
            ("67 114", "(L - 72) / 2", 2),
            ("EX60 2124", "L + 82", 1),
            ("80 124", "L", 1),
            ("EX60 2411", "L - 100", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
            ("EX45 1510", "H", 2),
            ("031 22", "L", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 181) / 2 × H - 151 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("135 40", "Équerre à sertir", "pce", 8),
            ("732 40", "Vérin de pose", "pce", 10),
            ("67 A220", "Galet double réglable 160kg", "pce", 4),
            ("67 A120", "Cale pour double vitrage", "pce", 4),
            ("67 A250", "Étanchéité centrale", "pce", 2),
            ("67 A251", "Patin arrêtoir", "pce", 4),
            ("67 A252", "Bouchon butée montant central", "pce", 4),
            ("67 A253", "Bouchon montant latéral", "pce", 4),
            ("67 A261", "Fermeture encastrée porte-fenêtre", "pce", 1),
            ("67 N105", "Joint U vitrage 20mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "2L+4H"),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (16 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("F2V_LA",      "Fenêtre Coulissante 2 Vtx LA (Option 1)"),
    ("F2V_LA_OPT2", "Fenêtre Coulissante 2 Vtx LA (Option 2)"),
    ("F3V_LA",      "Fenêtre Coulissante 3 Vtx LA"),
    ("F4V_LA",      "Fenêtre Coulissante 4 Vtx LA"),
    ("PF2V_LA",     "Porte-Fenêtre Coulissante 2 Vtx LA"),
    ("PF3V_LA",     "Porte-Fenêtre Coulissante 3 Vtx LA"),
    ("F2V_40",      "Fenêtre Coulissante 2 Vtx (Série 40)"),
    ("F2V_LD",      "Fenêtre Coulissante 2 Vtx LD"),
    ("F3V_LD",      "Fenêtre Coulissante 3 Vtx LD"),
    ("F4V_LD",      "Fenêtre Coulissante 4 Vtx LD"),
    ("F3V_3R_LD",   "Fenêtre Coulissante 3 Vtx (3 Rails) LD"),
    ("PF2V_LD",     "Porte-Fenêtre Coulissante 2 Vtx LD"),
    ("PF3V_LD",     "Porte-Fenêtre Coulissante 3 Vtx LD"),
    ("PF4V_LD",     "Porte-Fenêtre Coulissante 4 Vtx LD"),
    ("GAL1V_LA",    "Coulissant Galandage 1 Vt Mono-Rail LA"),
    ("GAL2V_LA",    "Coulissant Galandage 2 Vtx Mono-Rail LA"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# Kit Coulissant (4 Kits)
# ═══════════════════════════════════════════════════════════
KITS = {
    "67 K001": {
        "nom": "Kit coulissant 2 vantaux LA",
        "composants": [
            ("67 A251", "Patin arrêtoir", 4),
            ("67 A250", "Étanchéité Centrale", 2),
            ("67 A252", "Bouchon butée montant central LA", 4),
            ("67 A253", "Bouchon montant latéral LA", 4),
            ("67 A220", "Galet double réglable 160kg", 4),
        ],
    },
    "67 K002": {
        "nom": "Kit coulissant 2 vantaux LD",
        "composants": [
            ("67 A251", "Patin arrêtoir", 4),
            ("67 A250", "Étanchéité Centrale", 2),
            ("67 A272", "Bouchon butée montant central LD", 4),
            ("67 A273", "Bouchon montant latéral LD", 4),
            ("67 A276", "Bouchon montant central LD", 4),
            ("67 A220", "Galet double réglable 160kg", 4),
        ],
    },
    "67 K003": {
        "nom": "Kit coulissant 3 vantaux LA",
        "composants": [
            ("67 A251", "Patin arrêtoir", 4),
            ("67 A250", "Étanchéité Centrale", 2),
            ("67 A252", "Bouchon butée montant central LA", 8),
            ("67 A253", "Bouchon montant latéral LA", 4),
            ("67 A220", "Galet double réglable 160kg", 6),
        ],
    },
    "67 K004": {
        "nom": "Kit coulissant 3 vantaux LD",
        "composants": [
            ("67 A251", "Patin arrêtoir", 4),
            ("67 A250", "Étanchéité Centrale", 2),
            ("67 A272", "Bouchon butée montant central LD", 8),
            ("67 A273", "Bouchon montant latéral LD", 4),
            ("67 A276", "Bouchon montant central LD", 8),
            ("67 A220", "Galet double réglable 160kg", 6),
        ],
    },
}


def get_kits():
    """يرجع قائمة الكيتات."""
    return KITS


# ═══════════════════════════════════════════════════════════
# جدول Joints
# ═══════════════════════════════════════════════════════════
JOINTS = {
    "N36 01":    "Joint U de vitrage 6mm",
    "67 N101":   "Joint U de vitrage 6mm à 8mm",
    "67 N102":   "Joint U de vitrage 8mm",
    "67 N103":   "Joint U de vitrage 10mm",
    "67 N104":   "Joint U de vitrage 18mm",
    "67 N105":   "Joint U de vitrage 20mm",
    "031 22":    "Joint brosse fin seal 8mm",
    "033 22":    "Joint brosse fin seal 6mm",
}


def get_joints():
    """يرجع قاموس Joints."""
    return JOINTS


# ═══════════════════════════════════════════════════════════
# API — نفس بنية snapen
# ═══════════════════════════════════════════════════════════
def get_accessories(type_code="F2V_LA"):
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return calculate_67ellipse(2400, 1400, "interieur", type_code)["accessories"]