# Syntropie — Ingénierie des Systèmes

*English version below.*

Boîte à outils Python d'**ingénierie des systèmes complexes**, dans la grammaire des processus de l'ISO/IEC/IEEE 15288:2023, proportionnée aux organisations réelles : PME industrielles, sites de production, institutions qui déploient des systèmes intelligents.

Un système s'y décrit par ses **exigences**, ses **fonctions**, ses **composants** et ses **interfaces**. La traçabilité qui en résulte rend le système lisible, vérifiable et gouvernable : couverture des exigences, allocation des fonctions, intégrité des interfaces, analyse des risques.

## Ce que fait le code

- `ingenierie_systemes/modele.py` — le modèle : `Systeme`, `Exigence`, `Fonction`, `Composant`, `Interface`, chargement depuis JSON.
- `ingenierie_systemes/verification.py` — vérification et validation : rapport de contrôles (couverture, allocation, interfaces, traçabilité), en données et en Markdown.
- `ingenierie_systemes/risques.py` — analyse des risques : probabilité × impact, criticité, niveaux, matrice triée.
- `data/exemple_systeme.json` — un exemple complet : cellule de tri industriel par vision (exigences de production, de qualité et d'exploitation).
- `tests/` — 6 tests, tous réussis.

## Usage

```python
import json
from ingenierie_systemes import Systeme
from ingenierie_systemes.verification import rapport_markdown

with open("data/exemple_systeme.json", encoding="utf-8") as f:
    systeme = Systeme.depuis_json(json.load(f))
print(rapport_markdown(systeme))
```

## Place dans Syntropie

Ce démonstrateur public porte l'offre d'ingénierie des systèmes complexes de Syntropie, laboratoire de production et d'ingénierie à Paris : diagnostic du système, architecture multi-vues, ingénierie des interfaces, vérification et validation, supervision. Il prolonge la recherche du projet Syntropie × Brendon — concevoir des systèmes intelligents qui augmentent durablement la productivité et la rentabilité des organisations humaines.

Contact : syntropie.art@gmail.com — Jackson Cardoso Leite, fondateur.

## English

A Python toolkit for **complex systems engineering**, following the process grammar of ISO/IEC/IEEE 15288:2023, sized for real organisations: industrial SMEs, production sites, institutions deploying intelligent systems. A system is described by its requirements, functions, components and interfaces; the resulting traceability makes it readable, verifiable and governable. Includes a full worked example (vision-based industrial sorting cell), verification & validation reports, and risk analysis. 6 tests, all passing.

## Licence

MIT — voir `LICENSE`.
