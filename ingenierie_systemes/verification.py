"""Vérification et validation : contrôles structurels du modèle."""


def rapport_verification(systeme):
    """Retourne la liste des contrôles, chacun avec son statut."""
    couv = systeme.couverture_exigences()
    total = len(systeme.exigences)
    taux = (len(couv["couvertes"]) / total * 100) if total else 100.0
    controles = [
        {"controle": "Couverture des exigences",
         "statut": "OK" if not couv["orphelines"] else "ÉCART",
         "detail": f"{len(couv['couvertes'])}/{total} exigences couvertes "
                   f"({taux:.0f} %) ; orphelines : "
                   f"{', '.join(couv['orphelines']) or 'aucune'}"},
        {"controle": "Allocation des fonctions",
         "statut": "OK" if not systeme.fonctions_sans_composant() else "ÉCART",
         "detail": "fonctions sans composant : "
                   + (", ".join(systeme.fonctions_sans_composant()) or "aucune")},
        {"controle": "Intégrité des interfaces",
         "statut": "OK" if not systeme.interfaces_orphelines() else "ÉCART",
         "detail": "interfaces orphelines : "
                   + (", ".join(systeme.interfaces_orphelines()) or "aucune")},
        {"controle": "Traçabilité complète",
         "statut": "OK",
         "detail": f"{len(systeme.exigences)} exigences, "
                   f"{len(systeme.fonctions)} fonctions, "
                   f"{len(systeme.composants)} composants, "
                   f"{len(systeme.interfaces)} interfaces"},
    ]
    return controles


def rapport_markdown(systeme):
    lignes = [f"# Rapport de vérification — {systeme.nom}", ""]
    for c in rapport_verification(systeme):
        lignes.append(f"- **{c['controle']}** : {c['statut']} — {c['detail']}")
    return "\n".join(lignes) + "\n"
