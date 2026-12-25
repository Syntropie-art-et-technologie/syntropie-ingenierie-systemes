"""Analyse des risques : probabilité, impact, criticité, traitement."""
from dataclasses import dataclass


@dataclass
class Risque:
    id: str
    description: str
    probabilite: int   # 1 à 5
    impact: int        # 1 à 5
    traitement: str = ""

    @property
    def criticite(self):
        return self.probabilite * self.impact

    @property
    def niveau(self):
        c = self.criticite
        return "critique" if c >= 15 else "élevé" if c >= 8 else \
            "modéré" if c >= 4 else "faible"


def matrice_risques(risques):
    """Trie les risques par criticité décroissante."""
    return sorted(risques, key=lambda r: -r.criticite)
