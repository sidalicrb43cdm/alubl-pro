"""
Système EX60 PRESTIGE — Menuiserie Coulissante (Profal/TPR)
19 types — Barre 6.5 m
"""


def calculate_ex60(L, H, opening_type, type_code):
    """
    يحسب تفاصيل القص لنظام EX60 PRESTIGE.
    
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
    # 1. Fenêtre Coulissante 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    if type_code == "F2V_LA":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2211", "H", 4),
            ("EX60 2212", "H", 2),
            ("EX60 2210", "(L - 107) / 2", 2),
            ("EX60 2312", "(L - 107) / 2", 2),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 197) / 2 × H - 176 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A257", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 2),
            ("EX60 A270", "Cale pour double vitrage", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 2. Fenêtre Coulissante 3 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F3V_LA":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2211", "H", 6),
            ("EX60 2212", "H", 2),
            ("EX60 2210", "(L - 107) / 3", 3),
            ("EX60 2312", "(L - 107) / 3", 3),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 176 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("EX60 A257", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 3),
            ("EX60 A270", "Cale pour double vitrage", "pce", 6),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 3. Fenêtre Coulissante 4 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F4V_LA":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2211", "H", 8),
            ("EX60 2212", "H", 2),
            ("EX60 2210", "(L - 107) / 4", 4),
            ("EX60 2312", "(L - 107) / 4", 4),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 203) / 4 × H - 176 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 6),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 12),
            ("EX60 A257", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 4),
            ("EX60 A270", "Cale pour double vitrage", "pce", 8),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 4. Fenêtre Coulissante 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F2V_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2216", "H", 4),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 2", 2),
            ("EX60 2312", "(L - 107) / 2", 2),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 197) / 2 × H - 176 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 2),
            ("EX60 A270", "Cale pour double vitrage", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 5. Fenêtre Coulissante 3 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F3V_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2216", "H", 6),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 3", 3),
            ("EX60 2312", "(L - 107) / 3", 3),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 176 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 3),
            ("EX60 A270", "Cale pour double vitrage", "pce", 6),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 6. Fenêtre Coulissante 4 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F4V_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2216", "H", 8),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 4", 4),
            ("EX60 2312", "(L - 107) / 4", 4),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 203) / 4 × H - 176 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 6),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 12),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 4),
            ("EX60 A270", "Cale pour double vitrage", "pce", 8),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 7. Fenêtre Coulissante 3 Vtx (3 Rails) LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F3V_3R_LD":
        result["debitage"] = [
            ("EX60 2126", "L", 1),
            ("EX60 2126", "H", 2),
            ("EX60 2216", "H", 6),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 3", 3),
            ("EX60 2312", "(L - 107) / 3", 3),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 176 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 3),
            ("EX60 A270", "Cale pour double vitrage", "pce", 6),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 8. Fenêtre Coulissante 4 Vtx (2 Rails) LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F4V_2R_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2216", "H", 8),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 4", 4),
            ("EX60 2312", "(L - 107) / 4", 4),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 203) / 4 × H - 176 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 6),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 12),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 4),
            ("EX60 A270", "Cale pour double vitrage", "pce", 8),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 9. Fenêtre Coulissante 6 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "F6V_LD":
        result["debitage"] = [
            ("EX60 2126", "L", 1),
            ("EX60 2126", "H", 2),
            ("EX60 2216", "H", 12),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 6", 6),
            ("EX60 2312", "(L - 107) / 6", 6),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 209) / 6 × H - 176 mm",
            "quantite": 6,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 24),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 12),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 10),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 20),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 6),
            ("EX60 A270", "Cale pour double vitrage", "pce", 12),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "6L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 10. Porte-Fenêtre Coulissante 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF2V_LA":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2211", "H", 4),
            ("EX60 2212", "H", 2),
            ("EX60 2210", "(L - 107) / 2", 2),
            ("EX60 2312", "(L - 107) / 2", 2),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 197) / 2 × H - 176 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A257", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 2),
            ("EX60 A270", "Cale pour double vitrage", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 11. Porte-Fenêtre Coulissante 3 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF3V_LA":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2211", "H", 6),
            ("EX60 2212", "H", 2),
            ("EX60 2210", "(L - 107) / 3", 3),
            ("EX60 2312", "(L - 107) / 3", 3),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 176 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("EX60 A257", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 3),
            ("EX60 A270", "Cale pour double vitrage", "pce", 6),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 12. Porte-Fenêtre Coulissante 2 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF2V_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2216", "H", 4),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 2", 2),
            ("EX60 2312", "(L - 107) / 2", 2),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 197) / 2 × H - 176 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 2),
            ("EX60 A270", "Cale pour double vitrage", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 13. Porte-Fenêtre Coulissante 3 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF3V_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2216", "H", 6),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 3", 3),
            ("EX60 2312", "(L - 107) / 3", 3),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 200) / 3 × H - 176 mm",
            "quantite": 3,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 12),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 6),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 4),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 8),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 3),
            ("EX60 A270", "Cale pour double vitrage", "pce", 6),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "3L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 14. Porte-Fenêtre Coulissante 4 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF4V_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2216", "H", 8),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 4", 4),
            ("EX60 2312", "(L - 107) / 4", 4),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 203) / 4 × H - 176 mm",
            "quantite": 4,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 16),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 8),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 6),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 12),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 4),
            ("EX60 A270", "Cale pour double vitrage", "pce", 8),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "4L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 15. Porte-Fenêtre Coulissante 6 Vtx LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "PF6V_LD":
        result["debitage"] = [
            ("EX60 2126", "L", 1),
            ("EX60 2126", "H", 2),
            ("EX60 2216", "H", 12),
            ("EX60 2218", "H", 2),
            ("EX60 2210", "(L - 107) / 6", 6),
            ("EX60 2312", "(L - 107) / 6", 6),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 209) / 6 × H - 176 mm",
            "quantite": 6,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 24),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 12),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 10),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 20),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 6),
            ("EX60 A270", "Cale pour double vitrage", "pce", 12),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "6L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 16. Fenêtre Coulissante 2 Vtx (SL) LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "SL_F2V_LA":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2219", "H", 4),
            ("EX60 2219", "H", 2),
            ("EX60 2210", "(L - 107) / 2", 2),
            ("EX60 2312", "(L - 107) / 2", 2),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 197) / 2 × H - 176 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A257", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 2),
            ("EX60 A270", "Cale pour double vitrage", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 17. Fenêtre Coulissante 2 Vtx (SL) LD
    # ═══════════════════════════════════════════════════════════
    elif type_code == "SL_F2V_LD" or type_code == "SL_PF2V_LD":
        result["debitage"] = [
            ("EX60 2117", "L", 1),
            ("EX60 2117", "H", 2),
            ("EX60 2219", "H", 4),
            ("EX60 2219", "H", 2),
            ("EX60 2210", "(L - 107) / 2", 2),
            ("EX60 2312", "(L - 107) / 2", 2),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
        ]
        result["vitrage"] = {
            "formule": "(L - 197) / 2 × H - 176 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A260", "Bouchon montant latéral LD", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 2),
            ("EX60 A270", "Cale pour double vitrage", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    # ═══════════════════════════════════════════════════════════
    # 19. Coulissant à Galandage 2 Vtx LA
    # ═══════════════════════════════════════════════════════════
    elif type_code == "GAL2V_LA":
        result["debitage"] = [
            ("EX60 2411", "L", 1),
            ("EX60 2411", "H", 2),
            ("EX60 2211", "H", 4),
            ("EX60 2212", "H", 2),
            ("EX60 2210", "(L - 107) / 2", 2),
            ("EX60 2312", "(L - 107) / 2", 2),
            ("EX60 2313", "L - 46", 1),
            ("EX60 2124", "L - 124", 1),
            ("TW60 3165", "L + 60", 1),
            ("TW60 3165", "H + 60", 2),
            ("EX45 1525", "L", 1),
            ("EX45 1525", "H", 1),
            ("EX45 1510", "H", 2),
            ("031 22", "L", 2),
        ]
        result["vitrage"] = {
            "formule": "(L - 197) / 2 × H - 176 mm",
            "quantite": 2,
        }
        result["accessories"] = [
            ("EX45 A154", "Vérin de pose", "pce", 8),
            ("EX60 A211", "Vis d'assemblage", "pce", 8),
            ("EX60 A220", "Galet double réglable 160kg", "pce", 4),
            ("EX60 A234", "Gâche", "pce", 2),
            ("EX60 A235", "Cache en plastique FA", "pce", 2),
            ("EX60 A250", "Étanchéité centrale", "pce", 2),
            ("EX60 A251", "Patin arrêtoir", "pce", 4),
            ("EX60 A252", "Bouchon butée montant central", "pce", 4),
            ("EX60 A257", "Bouchon montant latéral LA", "pce", 4),
            ("EX60 A260", "Fermeture encastrée", "pce", 2),
            ("EX60 A270", "Cale pour double vitrage", "pce", 4),
            ("EX60 A275", "Centreur", "pce", 4),
            ("EX60 N202", "Joint U vitrage 24mm", "m", "2L+4H"),
            ("033 22", "Joint brosse fin seal 6mm", "m", "4L+4H"),
        ]

    return result


# ═══════════════════════════════════════════════════════════
# قائمة الأنواع (19 نوع)
# ═══════════════════════════════════════════════════════════
TYPES_LIST = [
    ("F2V_LA",       "Fenêtre Coulissante 2 Vtx LA"),
    ("F3V_LA",       "Fenêtre Coulissante 3 Vtx LA"),
    ("F4V_LA",       "Fenêtre Coulissante 4 Vtx LA"),
    ("F2V_LD",       "Fenêtre Coulissante 2 Vtx LD"),
    ("F3V_LD",       "Fenêtre Coulissante 3 Vtx LD"),
    ("F4V_LD",       "Fenêtre Coulissante 4 Vtx LD"),
    ("F3V_3R_LD",    "Fenêtre Coulissante 3 Vtx (3 rails) LD"),
    ("F4V_2R_LD",    "Fenêtre Coulissante 4 Vtx (2 rails) LD"),
    ("F6V_LD",       "Fenêtre Coulissante 6 Vtx LD"),
    ("PF2V_LA",      "Porte-Fenêtre Coulissante 2 Vtx LA"),
    ("PF3V_LA",      "Porte-Fenêtre Coulissante 3 Vtx LA"),
    ("PF2V_LD",      "Porte-Fenêtre Coulissante 2 Vtx LD"),
    ("PF3V_LD",      "Porte-Fenêtre Coulissante 3 Vtx LD"),
    ("PF4V_LD",      "Porte-Fenêtre Coulissante 4 Vtx LD"),
    ("PF6V_LD",      "Porte-Fenêtre Coulissante 6 Vtx LD"),
    ("SL_F2V_LA",    "Fenêtre Coulissante 2 Vtx (SL) LA"),
    ("SL_F2V_LD",    "Fenêtre Coulissante 2 Vtx (SL) LD"),
    ("SL_PF2V_LD",   "Porte-Fenêtre Coulissante 2 Vtx (SL) LD"),
    ("GAL2V_LA",     "Coulissant à Galandage 2 Vtx LA"),
]


def get_types():
    """يرجع قائمة الأنواع."""
    return TYPES_LIST


# ═══════════════════════════════════════════════════════════
# Kit Coulissant (6 Kits)
# ═══════════════════════════════════════════════════════════
KITS = {
    "EX60 K001": {
        "nom": "Kit coulissant 2 vantaux LA",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("EX60 A250", "Étanchéité Centrale", 2),
            ("EX60 A252", "Bouchon butée montant central", 4),
            ("EX60 A257", "Bouchon montant latéral LA", 4),
            ("EX60 A220", "Galet double réglable 160kg", 4),
        ],
    },
    "EX60 K002": {
        "nom": "Kit coulissant 2 vantaux LD",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("EX60 A250", "Étanchéité Centrale", 2),
            ("EX60 A252", "Bouchon butée montant central", 4),
            ("EX60 A260", "Bouchon montant latéral LD", 4),
            ("EX60 A220", "Galet double réglable 160kg", 4),
        ],
    },
    "EX60 K003": {
        "nom": "Kit coulissant 3 vantaux LA",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("EX60 A250", "Étanchéité Centrale", 4),
            ("EX60 A252", "Bouchon butée montant central", 8),
            ("EX60 A257", "Bouchon montant latéral LA", 4),
            ("EX60 A220", "Galet double réglable 160kg", 6),
        ],
    },
    "EX60 K004": {
        "nom": "Kit coulissant 3 vantaux LD",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("EX60 A250", "Étanchéité Centrale", 4),
            ("EX60 A252", "Bouchon butée montant central", 8),
            ("EX60 A260", "Bouchon montant latéral LD", 4),
            ("EX60 A220", "Galet double réglable 160kg", 6),
        ],
    },
    "67 K005": {
        "nom": "Kit coulissant 3 vantaux SL",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("EX60 A250", "Étanchéité Centrale", 4),
            ("EX60 A264", "Bouchon butée montant central SL", 8),
            ("EX60 A260", "Bouchon montant latéral LA", 4),
            ("EX60 A220", "Galet double réglable 160kg", 6),
        ],
    },
    "EX60 K006": {
        "nom": "Kit coulissant 2 vantaux SL",
        "composants": [
            ("EX60 A251", "Patin arrêtoir", 4),
            ("EX60 A250", "Étanchéité Centrale", 2),
            ("EX60 A264", "Bouchon butée montant central SL", 4),
            ("EX60 A260", "Bouchon montant latéral LD", 4),
            ("EX60 A220", "Galet double réglable 160kg", 4),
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
    "67 N102":   "Joint U de vitrage 8mm",
    "67 N103":   "Joint U de vitrage 10mm",
    "EX60 N201": "Joint de vitrage 26mm",
    "EX60 N202": "Joint de vitrage 24mm",
    "EX60 N203": "Joint de vitrage 20mm",
    "033 22":    "Joint brosse fin seal 6mm",
    "047 20":    "Joint brosse 11mm",
}


def get_joints():
    """يرجع قاموس Joints."""
    return JOINTS


# ═══════════════════════════════════════════════════════════
# API — نفس بنية snapen
# ═══════════════════════════════════════════════════════════
def get_accessories(type_code="F2V_LA"):
    """يرجّع الإكسسوارات للاستعمال الخارجي."""
    return calculate_ex60(2400, 2000, "interieur", type_code)["accessories"]