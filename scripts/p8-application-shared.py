#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P8 SHARED — phrase normative installation-via-garde + bump v1.7.49 (B1 verrouillé).
Codes retour : 0 OK · 2 ABANDON."""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import sys
from pathlib import Path

SHARED = Path("/home/z/my-project/skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md")
texte = SHARED.read_text(encoding="utf-8")
lignes = texte.split("\n")
abandons = []


def remplacer_prefixe(prefixe, nouveau, attendu=1):
    idx = [i for i, l in enumerate(lignes) if l.startswith(prefixe)]
    if len(idx) != attendu:
        abandons.append(f"ligne « {prefixe[:60]}… » : {len(idx)} occ., attendu {attendu}")
        return
    lignes[idx[0]] = nouveau


P8_V149 = (
    "2026-12-05 (P8 normative installation-via-garde — validation propriétaire P2-P8 de "
    "l'analyse d'optimisation, montée gen-plan v3.48.0→v3.49.0→v3.50.0, KO-L004) — **v1.7.49** : "
    "§1.2/§3.2 — phrase normative P8 (toute demande d'installation de l'écosystème passe par la "
    "garde É1-INSTALL `ensure-installed.py --check` ; le pipeline PM-INSTALL ne s'exécute JAMAIS "
    "en direct sans verdict de garde rc≠0 — fermeture MINIMALE adaptée au plan, précision "
    "trace 1a21e38435b96641 ; propagation §0 par `propagate-context`). "
)

# 1. En-tête : version + révision (insertion en tête de la ligne Révision)
idx_rev = [i for i, l in enumerate(lignes) if l.startswith("> **Révision** : 2026-11-29")]
if len(idx_rev) != 1:
    abandons.append(f"ligne Révision : {len(idx_rev)} occ., attendu 1")
else:
    lignes[idx_rev[0]] = lignes[idx_rev[0]].replace(
        "> **Révision** : 2026-11-29 (montée clone-chat v2.0.2→v2.3.2, KO-L004 v1.1.0)",
        "> **Révision** : " + P8_V149 + "Précédente 2026-11-29 (montée clone-chat v2.0.2→v2.3.2, KO-L004 v1.1.0)",
        1,
    )
remplacer_prefixe("> **Version** : 1.7.48", "> **Version** : 1.7.49")

# 2. §1.2 : bullet P8 ajouté après le bullet « Référence canonique skill/agent »
idx_canon = [i for i, l in enumerate(lignes) if l.startswith("- **Référence canonique skill/agent** (règle de désambiguïsation")]
if len(idx_canon) != 1:
    abandons.append(f"§1.2 bullet canonique : {len(idx_canon)} occ., attendu 1")
else:
    lignes.insert(
        idx_canon[0] + 1,
        "- **Règle d'installation via la garde (P8, v1.7.49 — validation propriétaire P2-P8)** : toute demande d'installation de l'écosystème passe par la garde É1-INSTALL (`ensure-installed.py --check`, gen-plan §1.16) — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict de garde rc≠0 ; rc=0 → no-op (jamais de réinstallation) ; rc≠0 → réinstallation de fermeture MINIMALE adaptée au plan (verdict INSTALLE-POUR-PLAN) ; la voie COMPLÈTE du pipeline demeure pour un écosystème ABSENT ou ENDOMMAGÉ (règle d'or n°9, précision trace 1a21e38435b96641).",
    )

# 3. §3.2 : ligne P8 ajoutée avant le pointeur décentralisé correct-work (§3.2 précis)
idx_32 = [i for i, l in enumerate(lignes)
          if l.startswith("> 📎 **Décentralisé** (Architecture v2.0) : voir `skills/correct-work/SKILL.md` §3.2.")]
if len(idx_32) != 1:
    abandons.append(f"§3.2 pointeur correct-work : {len(idx_32)} occ., attendu 1")
else:
    lignes.insert(
        idx_32[0],
        "**Règle d'installation via la garde (P8, v1.7.49)** : toute demande d'installation de l'écosystème passe par la garde É1-INSTALL — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict de garde rc≠0 (voir §1.2, détail gen-plan §1.16 + PM-INSTALL tête).",
    )

if abandons:
    print("ABANDON SANS ÉCRITURE :")
    for a in abandons:
        print("  -", a)
    sys.exit(2)

SHARED.write_text("\n".join(lignes), encoding="utf-8")
print(f"SHARED : version 1.7.49, P8 §1.2 + §3.2 insérés ({len(texte.encode('utf-8'))} → {len(('\\n'.join(lignes)).encode('utf-8'))} octets)")
sys.exit(0)
