"""Modèle de système : exigences, fonctions, composants, interfaces.

Chaque exigence se relie à des fonctions, chaque fonction à des composants,
chaque composant échange par des interfaces typées. La traçabilité ainsi
formée rend le système lisible, vérifiable et gouvernable.
"""
from dataclasses import dataclass, field


@dataclass
class Exigence:
    id: str
    texte: str
    source: str = ""          # partie prenante ou document d'origine
    priorite: str = "doit"    # doit / devrait / pourrait


@dataclass
class Fonction:
    id: str
    nom: str
    exigences: list = field(default_factory=list)   # ids d'exigences


@dataclass
class Composant:
    id: str
    nom: str
    fonctions: list = field(default_factory=list)   # ids de fonctions


@dataclass
class Interface:
    id: str
    de: str                   # id composant source
    vers: str                 # id composant cible
    nature: str = "données"   # données / énergie / matière / signal
    description: str = ""


@dataclass
class Systeme:
    nom: str
    exigences: list = field(default_factory=list)
    fonctions: list = field(default_factory=list)
    composants: list = field(default_factory=list)
    interfaces: list = field(default_factory=list)

    def couverture_exigences(self):
        """Exigences couvertes par au moins une fonction, et orphelines."""
        couvertes = {e for f in self.fonctions for e in f.exigences}
        toutes = {e.id for e in self.exigences}
        return {"couvertes": sorted(toutes & couvertes),
                "orphelines": sorted(toutes - couvertes)}

    def fonctions_sans_composant(self):
        allouees = {f for c in self.composants for f in c.fonctions}
        return sorted({f.id for f in self.fonctions} - allouees)

    def interfaces_orphelines(self):
        connus = {c.id for c in self.composants}
        return [i.id for i in self.interfaces
                if i.de not in connus or i.vers not in connus]

    @classmethod
    def depuis_json(cls, data):
        s = cls(nom=data["nom"])
        s.exigences = [Exigence(**e) for e in data.get("exigences", [])]
        s.fonctions = [Fonction(**f) for f in data.get("fonctions", [])]
        s.composants = [Composant(**c) for c in data.get("composants", [])]
        s.interfaces = [Interface(**i) for i in data.get("interfaces", [])]
        return s
