#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
"""

# -*- coding: utf-8 -*-
"""Task 117 — Réapplication post-S3 : recalibrations cascade KO-L004 (B1 verrouillé).

Édite des substitutions verrouillées (comptage attendu, ABANDON sans écriture) :
  1. Pin ECO_SKILLS dans scripts/check-ecosysteme-integrity.py : "gen-plan": "3.49.0" → "3.50.0"
  2. 5 citations vives (lignes d'orchestration) : gen-plan v3.49.0 → v3.50.0
     (context/fleet/graph/harness/loop-engineering — lignes listées par l'arbitre coherence)
  3. Sweep §0 du SKILL.md gen-plan : « Contexte Système (SHARED v1.7.48) » → v1.7.50

Idempotent ×2 (re-jeu : ancres déjà mises à jour → ABANDON propre 0 écriture).
Codes retour : 0 OK · 2 ABANDON verrouillé.
"""
import sys
from pathlib import Path

BASE = Path("/home/z/my-project")
abandons = []
ecrits = []


def substituer(fichier: Path, ancien: str, nouveau: str, attendu: int, etiquette: str):
    t = fichier.read_text(encoding="utf-8")
    n = t.count(ancien)
    if n == attendu:
        fichier.write_text(t.replace(ancien, nouveau), encoding="utf-8")
        ecrits.append(f"{etiquette} : {n} substitution(s)")
    elif n == 0 and nouveau in t:
        ecrits.append(f"{etiquette} : déjà à jour (idempotence)")
    else:
        abandons.append(f"{etiquette} : {n} occurrence(s), attendu {attendu}")


# 1 — pin ECO_SKILLS
substituer(BASE / "scripts/check-ecosysteme-integrity.py",
           '"gen-plan": "3.49.0"', '"gen-plan": "3.50.0"', 1, "ECO_SKILLS pin")

# 2 — citations vives
VIVES = [
    ("skills/context-engineering/SKILL.md", "PM gen-plan v3.49.0 §1.9", "PM gen-plan v3.50.0 §1.9"),
    ("skills/fleet-engineering/SKILL.md", "- gen-plan v3.49.0 (SKILL.md) §1.9", "- gen-plan v3.50.0 (SKILL.md) §1.9"),
    ("skills/graph-engineering/SKILL.md", "PM gen-plan v3.49.0 §1.9", "PM gen-plan v3.50.0 §1.9"),
    ("skills/harness-engineering/SKILL.md", "PM gen-plan v3.49.0 §1.9", "PM gen-plan v3.50.0 §1.9"),
    ("skills/loop-engineering/SKILL.md", "PM gen-plan v3.49.0 §1.9", "PM gen-plan v3.50.0 §1.9"),
]
for chemin, anc, nou in VIVES:
    substituer(BASE / chemin, anc, nou, 1, chemin)

# 3 — sweep §0 gen-plan
substituer(BASE / "skills/gen-plan/SKILL.md",
           "## §0 — Contexte Système (SHARED v1.7.48)",
           "## §0 — Contexte Système (SHARED v1.7.50)", 1, "sweep §0 gen-plan")

print("=== BILAN RECALIBRATIONS ===")
for e in ecrits:
    print("  ", e)
if abandons:
    for a in abandons:
        print("ABANDON :", a)
    sys.exit(2)
print("VERDICT : RECALIBRATIONS OK")
