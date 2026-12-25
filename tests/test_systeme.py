import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from ingenierie_systemes import Systeme, rapport_verification, Risque, matrice_risques

BASE = os.path.join(os.path.dirname(__file__), "..")

def charge_exemple():
    with open(os.path.join(BASE, "data", "exemple_systeme.json"), encoding="utf-8") as f:
        return Systeme.depuis_json(json.load(f))

def test_exemple_charge():
    s = charge_exemple()
    assert len(s.exigences) == 3 and len(s.interfaces) == 3

def test_couverture_complete():
    s = charge_exemple()
    assert s.couverture_exigences()["orphelines"] == []

def test_exigence_orpheline_detectee():
    s = charge_exemple()
    s.fonctions[0].exigences = []
    s.fonctions[1].exigences = ["EX-02"]
    assert "EX-01" in s.couverture_exigences()["orphelines"]

def test_rapport_sans_ecart():
    s = charge_exemple()
    statuts = {c["controle"]: c["statut"] for c in rapport_verification(s)}
    assert statuts["Intégrité des interfaces"] == "OK"
    assert statuts["Allocation des fonctions"] == "OK"

def test_interface_orpheline_detectee():
    s = charge_exemple()
    s.interfaces[0].vers = "C-99"
    assert "I-01" in s.interfaces_orphelines()

def test_risques_tries_par_criticite():
    rs = [Risque("R-1", "faible", 1, 2), Risque("R-2", "grave", 4, 5),
          Risque("R-3", "moyen", 2, 3)]
    ordre = [r.id for r in matrice_risques(rs)]
    assert ordre == ["R-2", "R-3", "R-1"]
    assert rs[1].niveau == "critique"
