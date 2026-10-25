"""
Système TS60 CONFORT — Menuiserie Coulissante à Rupture Pont Thermique
15 types — Barre 6.5 m
"""


def calculate_ts60(L, H, opening_type, type_code):
    """
    يحسب تفاصيل القص لنظام TS60 CONFORT.
    """
    result = {
        "debitage": [],
        "vitrage": {"formule": "", "quantite": 1},
        "accessories": [],
    }

    # ═══════════════════════════════════════════════════════════
    # 1. Fenêtre Coulissante 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    if type_code == "F2V_LD":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4130", "L", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L - 177) / 2", 2),
            ("TS60 4250", "H", 2),
            ("TS60 4260", "H", 2),
            ("EX60 2314", "(L - 190) / 2", 2),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("TS60 N301", "H", 2),
            ("TS60 N402", "H", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 199) / 2 × H - 192 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A221", "Galet simple 80kg", "pce", 4),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A230", "Serrure universelle", "pce", 2),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache plastique FAH", "pce", 2),
            ("EX60 A237", "Coquille POM", "pce", 2),
            ("TS60 A450", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("TS60 A463", "Bouchon montant central LD", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "pce", 2),
            ("EX60 A256", "Busette anti-vent", "pce", 2),
            ("EX60 A259", "Support busette", "pce", 2),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 2. Fenêtre Coulissante 3 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F3V_LD":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4130", "L", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L - 177) / 3", 3),
            ("TS60 4250", "H", 3),
            ("TS60 4260", "H", 3),
            ("EX60 2314", "(L - 190) / 3", 3),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("TS60 N301", "H", 3),
            ("TS60 N402", "H", 3),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 192 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A230", "Serrure universelle", "pce", 3),
            ("EX60 A234", "Gâche", "pce", 3),
            ("EX60 A235", "Cache plastique FAH", "pce", 3),
            ("EX60 A237", "Coquille POM", "pce", 3),
            ("TS60 A450", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("TS60 A463", "Bouchon montant central LD", "pce", 8),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "pce", 3),
            ("EX60 A256", "Busette anti-vent", "pce", 3),
            ("EX60 A259", "Support busette", "pce", 3),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 3. Fenêtre Coulissante 4 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F4V_LD":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4130", "L", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L - 234) / 4", 4),
            ("TS60 4250", "H", 4),
            ("TS60 4260", "H", 4),
            ("EX60 2314", "(L - 310) / 4", 4),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("EX60 2311", "L - 107", 1),
            ("TS60 N301", "H", 4),
            ("TS60 N402", "H", 4),
        ]
        result["vitrage"] = {
            "formule": "(L - 320) / 4 × H - 192 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 16),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A230", "Serrure universelle", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 4),
            ("EX60 A235", "Cache plastique FAH", "pce", 4),
            ("EX60 A237", "Coquille POM", "pce", 4),
            ("TS60 A450", "Étanchéité centrale", "pce", 6),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 12),
            ("TS60 A463", "Bouchon montant central LD", "pce", 12),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "pce", 4),
            ("EX60 A256", "Busette anti-vent", "pce", 4),
            ("EX60 A259", "Support busette", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 8),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 4. Porte-Fenêtre Coulissante 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF2V_LD":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4130", "L", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L - 177) / 2", 2),
            ("TS60 4270", "H", 2),
            ("TS60 4280", "H", 2),
            ("EX60 2314", "(L - 190) / 2", 2),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("TS60 N301", "H", 2),
            ("TS60 N402", "H", 2),
            ("TS60 A450", "H", 2),
            ("TS60 A461", "L - 190", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 199) / 2 × H - 192 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A230", "Serrure universelle", "pce", 2),
            ("EX60 A232", "Tringle 2ème point fermeture", "pce", 1),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache plastique FAH", "pce", 2),
            ("EX60 A237", "Coquille POM", "pce", 2),
            ("TS60 A450", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("TS60 A461", "Bouchon montant central renforcé LD", "pce", 4),
            ("TS60 A462", "Bouchon montant latéral renforcé LD", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "pce", 2),
            ("EX60 A256", "Busette anti-vent", "pce", 2),
            ("EX60 A259", "Support busette", "pce", 2),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 5. Porte-Fenêtre Coulissante 3 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF3V_LD":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4130", "L", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L - 177) / 3", 3),
            ("TS60 4270", "H", 3),
            ("TS60 4280", "H", 3),
            ("EX60 2314", "(L - 190) / 3", 3),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("TS60 N301", "H", 3),
            ("TS60 N402", "H", 3),
            ("TS60 A450", "H", 3),
            ("TS60 A461", "L - 190", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 192 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A230", "Serrure universelle", "pce", 3),
            ("EX60 A234", "Gâche", "pce", 3),
            ("EX60 A235", "Cache plastique FAH", "pce", 3),
            ("EX60 A237", "Coquille POM", "pce", 3),
            ("TS60 A450", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("TS60 A461", "Bouchon montant central renforcé LD", "pce", 8),
            ("TS60 A462", "Bouchon montant latéral renforcé LD", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "pce", 3),
            ("EX60 A256", "Busette anti-vent", "pce", 3),
            ("EX60 A259", "Support busette", "pce", 3),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 6. Porte-Fenêtre Coulissante 4 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF4V_LD":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4130", "L", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L - 234) / 4", 4),
            ("TS60 4270", "H", 4),
            ("TS60 4280", "H", 4),
            ("EX60 2314", "(L - 310) / 4", 4),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("EX60 2311", "L - 107", 1),
            ("TS60 N301", "H", 4),
            ("TS60 N402", "H", 4),
            ("TS60 A450", "H", 4),
            ("TS60 A461", "L - 190", 3),
        ]
        result["vitrage"] = {
            "formule": "(L - 320) / 4 × H - 192 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 16),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A230", "Serrure universelle", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 4),
            ("EX60 A235", "Cache plastique FAH", "pce", 4),
            ("EX60 A237", "Coquille POM", "pce", 4),
            ("TS60 A450", "Étanchéité centrale", "pce", 6),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 12),
            ("TS60 A461", "Bouchon montant central renforcé LD", "pce", 12),
            ("TS60 A462", "Bouchon montant latéral renforcé LD", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "pce", 4),
            ("EX60 A256", "Busette anti-vent", "pce", 4),
            ("EX60 A259", "Support busette", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 8),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 7. Porte-Fenêtre Coulissante 6 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF6V_LD":
        result["debitage"] = [
            ("TS60 4150", "L", 1),
            ("TS60 4130", "L", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L - 234) / 6", 6),
            ("TS60 4270", "H", 6),
            ("TS60 4280", "H", 6),
            ("EX60 2314", "(L - 310) / 6", 6),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("EX60 2311", "L - 107", 1),
            ("TS60 N301", "H", 6),
            ("TS60 N402", "H", 6),
            ("TS60 A450", "H", 6),
            ("TS60 A461", "L - 190", 5),
        ]
        result["vitrage"] = {
            "formule": "(L - 325) / 6 × H - 192 mm",
            "quantite": 6,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 24),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 24),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 12),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 12),
            ("EX60 A230", "Serrure universelle", "pce", 6),
            ("EX60 A234", "Gâche", "pce", 6),
            ("EX60 A235", "Cache plastique FAH", "pce", 6),
            ("EX60 A237", "Coquille POM", "pce", 6),
            ("TS60 A450", "Étanchéité centrale", "pce", 10),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 20),
            ("TS60 A461", "Bouchon montant central renforcé LD", "pce", 20),
            ("TS60 A462", "Bouchon montant latéral renforcé LD", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "pce", 6),
            ("EX60 A256", "Busette anti-vent", "pce", 6),
            ("EX60 A259", "Support busette", "pce", 6),
            ("EX60 A275", "Centreur", "pce", 8),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "6L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 8. Fenêtre Coulissante 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F2V_LA":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4135", "L", 1),
            ("TS60 4135", "H", 2),
            ("TS60 4210", "(L - 177) / 2", 2),
            ("TS60 4220", "H", 2),
            ("TS60 4230", "H", 2),
            ("EX60 2313", "(L - 190) / 2", 2),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("TS60 N301", "H", 2),
            ("TS60 N402", "H", 2),
            ("EX45 1513", "H", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 199) / 2 × H - 192 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A230", "Serrure universelle", "pce", 2),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache plastique FAH", "pce", 2),
            ("EX60 A237", "Coquille POM", "pce", 2),
            ("TS60 A450", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("TS60 A457", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A254", "Bouchon récupérateur d'eau LA", "pce", 2),
            ("EX60 A256", "Busette anti-vent", "pce", 2),
            ("EX60 A259", "Support busette", "pce", 2),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 9. Fenêtre Coulissante 3 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F3V_LA":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4135", "L", 1),
            ("TS60 4135", "H", 2),
            ("TS60 4210", "(L - 177) / 3", 3),
            ("TS60 4220", "H", 3),
            ("TS60 4230", "H", 3),
            ("EX60 2313", "(L - 190) / 3", 3),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("TS60 N301", "H", 3),
            ("TS60 N402", "H", 3),
            ("EX45 1513", "H", 3),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 192 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A230", "Serrure universelle", "pce", 3),
            ("EX60 A234", "Gâche", "pce", 3),
            ("EX60 A235", "Cache plastique FAH", "pce", 3),
            ("EX60 A237", "Coquille POM", "pce", 3),
            ("TS60 A450", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("TS60 A457", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A254", "Bouchon récupérateur d'eau LA", "pce", 3),
            ("EX60 A256", "Busette anti-vent", "pce", 3),
            ("EX60 A259", "Support busette", "pce", 3),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 10. Fenêtre Coulissante 4 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F4V_LA":
        result["debitage"] = [
            ("TS60 4125", "L", 1),
            ("TS60 4135", "L", 1),
            ("TS60 4135", "H", 2),
            ("TS60 4210", "(L - 234) / 4", 4),
            ("TS60 4220", "H", 4),
            ("TS60 4230", "H", 4),
            ("EX60 2313", "(L - 310) / 4", 4),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("EX60 2311", "L - 107", 1),
            ("TS60 N301", "H", 4),
            ("TS60 N402", "H", 4),
            ("EX45 1513", "H", 4),
        ]
        result["vitrage"] = {
            "formule": "(L - 320) / 4 × H - 192 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 16),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A230", "Serrure universelle", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 4),
            ("EX60 A235", "Cache plastique FAH", "pce", 4),
            ("EX60 A237", "Coquille POM", "pce", 4),
            ("TS60 A450", "Étanchéité centrale", "pce", 6),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 12),
            ("TS60 A457", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A254", "Bouchon récupérateur d'eau LA", "pce", 4),
            ("EX60 A256", "Busette anti-vent", "pce", 4),
            ("EX60 A259", "Support busette", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 8),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 11. Fenêtre Coulissante 3 Vtx LA (3 Rails)
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F3V_3R_LA":
        result["debitage"] = [
            ("TS60 4145", "L", 1),
            ("TS60 4145", "H", 2),
            ("TS60 4210", "(L - 177) / 3", 3),
            ("TS60 4220", "H", 3),
            ("TS60 4230", "H", 3),
            ("EX60 2313", "(L - 190) / 3", 3),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("TS60 N301", "H", 3),
            ("TS60 N402", "H", 3),
            ("EX45 1513", "H", 3),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 192 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 12),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A230", "Serrure universelle", "pce", 3),
            ("EX60 A234", "Gâche", "pce", 3),
            ("EX60 A235", "Cache plastique FAH", "pce", 3),
            ("EX60 A237", "Coquille POM", "pce", 3),
            ("TS60 A450", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("TS60 A457", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A254", "Bouchon récupérateur d'eau LA", "pce", 3),
            ("EX60 A256", "Busette anti-vent", "pce", 3),
            ("EX60 A259", "Support busette", "pce", 3),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 12. Fenêtre Coulissante 6 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F6V_LA":
        result["debitage"] = [
            ("TS60 4145", "L", 1),
            ("TS60 4145", "H", 2),
            ("TS60 4210", "(L - 234) / 6", 6),
            ("TS60 4220", "H", 6),
            ("TS60 4230", "H", 6),
            ("EX60 2313", "(L - 310) / 6", 6),
            ("TW60 3165", "H - 288", 1),
            ("EX60 2124", "L - 104", 1),
            ("EX60 2311", "L - 107", 1),
            ("TS60 N301", "H", 6),
            ("TS60 N402", "H", 6),
            ("EX45 1513", "H", 6),
        ]
        result["vitrage"] = {
            "formule": "(L - 325) / 6 × H - 192 mm",
            "quantite": 6,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 24),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 24),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 12),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 12),
            ("EX60 A230", "Serrure universelle", "pce", 6),
            ("EX60 A234", "Gâche", "pce", 6),
            ("EX60 A235", "Cache plastique FAH", "pce", 6),
            ("EX60 A237", "Coquille POM", "pce", 6),
            ("TS60 A450", "Étanchéité centrale", "pce", 10),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 20),
            ("TS60 A457", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A254", "Bouchon récupérateur d'eau LA", "pce", 6),
            ("EX60 A256", "Busette anti-vent", "pce", 6),
            ("EX60 A259", "Support busette", "pce", 6),
            ("EX60 A275", "Centreur", "pce", 8),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "6L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 13. Coulissant à Galandage 1 Vt Mono-Rail
    # ═══════════════════════════════════════════════════════════
    elif type_code == "GAL1V":
        result["debitage"] = [
            ("TS60 4170", "L", 1),
            ("TS60 4170", "H", 2),
            ("TS60 4210", "L - 114", 1),
            ("TS60 4250", "H", 1),
            ("TS60 4260", "H", 1),
            ("TS60 4271", "L", 1),
            ("TS60 4272", "L", 1),
            ("EX60 2311", "L - 107", 1),
            ("EX60 2124", "L - 13", 1),
            ("EX60 2411", "L - 50", 1),
            ("TS60 A450", "H", 2),
            ("EX45 1510", "H", 2),
        ]
        result["vitrage"] = {
            "formule": "L - 125 × H - 192 mm",
            "quantite": 1,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 4),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 4),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 2),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 2),
            ("EX60 A230", "Serrure universelle", "pce", 1),
            ("EX60 A234", "Gâche", "pce", 1),
            ("EX60 A235", "Cache plastique FAH", "pce", 1),
            ("EX60 A237", "Coquille POM", "pce", 1),
            ("TS60 A450", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 2),
            ("EX60 A254", "Bouchon récupérateur d'eau LA", "pce", 1),
            ("EX60 A256", "Busette anti-vent", "pce", 1),
            ("EX60 A259", "Support busette", "pce", 1),
            ("EX60 A275", "Centreur", "pce", 2),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 14. Coulissant à Galandage 2 Vtx Mono-Rail
    # ═══════════════════════════════════════════════════════════
    elif type_code == "GAL2V":
        result["debitage"] = [
            ("TS60 4170", "L", 1),
            ("TS60 4170", "H", 2),
            ("TS60 4210", "(L - 174) / 2", 2),
            ("TS60 4250", "H", 2),
            ("TS60 4260", "H", 2),
            ("TS60 4271", "L", 1),
            ("TS60 4272", "L", 1),
            ("EX60 2311", "L - 107", 1),
            ("EX60 2124", "L - 13", 1),
            ("EX60 2411", "L - 50", 1),
            ("TS60 A450", "H", 4),
            ("EX45 1510", "H", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 174) / 2 × H - 192 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage 4.2x40", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A230", "Serrure universelle", "pce", 2),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache plastique FAH", "pce", 2),
            ("EX60 A237", "Coquille POM", "pce", 2),
            ("TS60 A450", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A254", "Bouchon récupérateur d'eau LA", "pce", 2),
            ("EX60 A256", "Busette anti-vent", "pce", 2),
            ("EX60 A259", "Support busette", "pce", 2),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 15. Porte-Fenêtre Coulissante d'Angle
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF_ANGLE":
        result["debitage"] = [
            ("TS60 4125", "L1 + 54", 1),
            ("TS60 4125", "L2 + 54", 1),
            ("TS60 4130", "L1 + 54", 1),
            ("TS60 4130", "L2 + 54", 1),
            ("TS60 4130", "H", 2),
            ("TS60 4210", "(L1 - 156) / 2", 2),
            ("TS60 4210", "(L2 - 156) / 2", 2),
            ("TS60 4250", "H + 82", 2),
            ("TS60 4260", "H + 82", 2),
            ("TS60 4251", "H + 82", 2),
            ("TS60 4290", "H + 120", 1),
            ("EX60 2314", "L1 + 51", 1),
            ("EX60 2314", "L2 + 51", 1),
            ("TW60 3165", "L1 + 30", 1),
            ("TW60 3165", "L2 + 30", 1),
            ("TW60 3165", "H + 30", 2),
            ("EX60 2124", "L1 - 46", 1),
            ("EX60 2124", "L2 - 46", 1),
            ("TS60 N301", "L1 + 20", 1),
            ("TS60 N301", "L2 + 20", 1),
            ("TS60 N402", "H + 82", 4),
        ]
        result["vitrage"] = {
            "formule": "(L1 - 176) / 2 × H - 192 | (L2 - 176) / 2 × H - 192",
            "quantite": 2,
        }
        result["accessories"] = [
            ("TW60 A318", "Équerre à sertir & visser", "pce", 8),
            ("TW60 A339", "Équerre à sertir d'angle", "pce", 4),
            ("EX45 A114", "Équerre d'alignement dormant", "pce", 4),
            ("EX45 A154", "Vérin de pose", "pce", 4),
            ("EX60 A211", "Vis d'assemblage", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("TS60 A420", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A230", "Serrure universelle", "pce", 4),
            ("EX60 A231", "Kit accessoires serrure A230", "pce", 3),
            ("EX60 A234", "Gâche", "pce", 3),
            ("EX60 A235", "Cache plastique FAH", "pce", 2),
            ("EX60 A237", "Coquille POM", "pce", 2),
            ("TS60 A450", "Étanchéité centrale", "paire", 2),
            ("TS60 A463", "Bouchon montant central LD", "paire", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 8),
            ("EX60 A252", "Bouchon centrale", "pce", 8),
            ("EX60 A256", "Busette anti-vent", "pce", 2),
            ("EX60 A259", "Support busette", "pce", 2),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 8),
            ("EX60 A262", "Bouchon récupérateur d'eau LD", "paire", 1),
            ("TS60 A470", "Bouchon battement central d'angle", "paire", 1),
            ("TS60 A471", "Montant latéral coulissant d'angle", "paire", 2),
            ("TW60 N303", "Joint de battement porte", "m", "1x1H"),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2x(L1+L2)+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4x(L1+L2)+6H"),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (15 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("F2V_LD",     "Fenêtre Coulissante 2 Vtx LD"),
    ("F3V_LD",     "Fenêtre Coulissante 3 Vtx LD"),
    ("F4V_LD",     "Fenêtre Coulissante 4 Vtx LD"),
    ("PF2V_LD",    "Porte-Fenêtre Coulissante 2 Vtx LD"),
    ("PF3V_LD",    "Porte-Fenêtre Coulissante 3 Vtx LD"),
    ("PF4V_LD",    "Porte-Fenêtre Coulissante 4 Vtx LD"),
    ("PF6V_LD",    "Porte-Fenêtre Coulissante 6 Vtx LD"),
    ("F2V_LA",     "Fenêtre Coulissante 2 Vtx LA"),
    ("F3V_LA",     "Fenêtre Coulissante 3 Vtx LA"),
    ("F4V_LA",     "Fenêtre Coulissante 4 Vtx LA"),
    ("F3V_3R_LA",  "Fenêtre Coulissante 3 Vtx LA (3 Rails)"),
    ("F6V_LA",     "Fenêtre Coulissante 6 Vtx LA"),
    ("GAL1V",      "Coulissant Galandage 1 Vt Mono-Rail"),
    ("GAL2V",      "Coulissant Galandage 2 Vtx Mono-Rail"),
    ("PF_ANGLE",   "Porte-Fenêtre Coulissante d'Angle"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# Kits Coulissant (4 Kits)
# ═══════════════════════════════════════════════════════════
KITS = {
    "TS60 K001": {
        "nom": "Kit coulissant 2 vantaux LA",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("TS60 A450", "Étanchéité centrale", 2),
            ("EX60 A252", "Bouchon butée montant central", 4),
            ("TS60 A457", "Bouchon montant latéral LA", 4),
            ("TS60 A420", "Galet double réglable 160kg rlt à aiguille", 4),
        ],
    },
    "TS60 K002": {
        "nom": "Kit coulissant 2 vantaux LD",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("TS60 A450", "Étanchéité centrale", 2),
            ("EX60 A252", "Bouchon butée montant central", 4),
            ("TS60 A463", "Bouchon montant central LD", 4),
            ("EX60 A260", "Bouchon montant latéral LD", 4),
            ("TS60 A420", "Galet double réglable 160kg", 4),
        ],
    },
    "TS60 K003": {
        "nom": "Kit coulissant 3 vantaux LA",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("TS60 A450", "Étanchéité centrale", 4),
            ("EX60 A252", "Bouchon butée montant central", 8),
            ("TS60 A457", "Bouchon montant latéral LA", 4),
            ("TS60 A420", "Galet double réglable 160kg", 6),
        ],
    },
    "TS60 K004": {
        "nom": "Kit coulissant 3 vantaux LD",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("TS60 A450", "Étanchéité centrale", 4),
            ("EX60 A252", "Bouchon butée montant central", 8),
            ("TS60 A463", "Bouchon montant central LD", 8),
            ("EX60 A260", "Bouchon montant latéral LD", 4),
            ("TS60 A420", "Galet double réglable 160kg", 6),
        ],
    },
}


def get_kits():
    """يرجع قائمة الكيتات."""
    return KITS


# ═══════════════════════════════════════════════════════════
# Joints
# ═══════════════════════════════════════════════════════════
JOINTS = {
    "EX60 N201": "Joint U vitrage 26mm",
    "EX60 N202": "Joint U vitrage 24mm",
    "EX60 N203": "Joint U vitrage 20mm",
    "033 22":    "Joint brosse Fin-Seal 6mm",
    "TS60 N301": "Bouclier thermique",
    "TS60 N402": "Chicane en PVC",
    "TW60 N303": "Joint de battement porte",
}


def get_joints():
    """يرجع قاموس Joints."""
    return JOINTS


# ═══════════════════════════════════════════════════════════
# API
# ═══════════════════════════════════════════════════════════
def get_accessories(type_code="F2V_LD"):
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return calculate_ts60(2400, 2000, "exterieur", type_code)["accessories"]