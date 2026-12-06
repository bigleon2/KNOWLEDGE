#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KB (KNOWLEDGE.md) : entrée gen-plan v3.49.0 → v3.50.0 (B1 verrouillé).
Codes retour : 0 OK · 2 ABANDON."""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import re
import sys
from pathlib import Path

KB = Path("/home/z/my-project/skills/KNOWLEDGE.md")
texte = KB.read_text(encoding="utf-8")
lignes = texte.split("\n")
abandons = []

idx = [i for i, l in enumerate(lignes) if l == "## gen-plan v3.49.0"]
if len(idx) != 1:
    abandons.append(f"titre entrée : {len(idx)} occ., attendu 1")
else:
    lignes[idx[0]] = "## gen-plan v3.50.0"

# Description : préfixe actualisé (le corps détaillé est conservé — P2-P8 ajouté en tête)
idx_desc = [i for i, l in enumerate(lignes) if l.startswith("- **Description** : Planification structurée des tâches — 4 modes")]
if len(idx_desc) != 1:
    abandons.append(f"ligne Description : {len(idx_desc)} occ., attendu 1")
else:
    corps = lignes[idx_desc[0]][len("- **Description** : "):]
    lignes[idx_desc[0]] = ("- **Description** : Planification structurée des tâches — 4 modes, 15 étapes E1-E15, classification Type 1-4 (E3), "
        "P2-P8 économie tokens (v3.50.0 — validation propriétaire 2026-12-05 : P2 SKILL.md < 30 Kio + fusions R6, "
        "P3 garde --quiet ~30 tokens, P4 by-pass « déjà-normalisé » grammaire §A, P5 contingences grille-token reprise/réinstallation, "
        "P6 PM-INSTALL < 40 Kio + fast-path P1, P7 marqueur verdict-installation.json + --marqueur, P8 normative installation-via-garde "
        "SHARED §1.2/§3.2), garde É1-INSTALL à TOUTE invocation (v3.49.0), règle FAIL-CLOSE §1.18 (v3.48.0), "
        + corps[len("Planification structurée des tâches — 4 modes, 15 étapes E1-E15, classification Type 1-4 (E3), "):])

# Dernière calibration : nouvelle ligne en tête (la précédente est conservée après « ; précédente : »)
idx_cal = [i for i, l in enumerate(lignes) if l.startswith("- **Dernière calibration** : montée v3.49.0")]
if len(idx_cal) != 1:
    abandons.append(f"ligne Dernière calibration : {len(idx_cal)} occ., attendu 1")
else:
    ancienne = lignes[idx_cal[0]].replace("- **Dernière calibration** : ", "", 1)
    lignes[idx_cal[0]] = (
        "- **Dernière calibration** : montée v3.50.0 (2026-12-05, web-543e5547, gen-plan(step) — validation propriétaire "
        "P2-P8 de l'analyse d'optimisation trace 1a245855cb1a1ab9 : « je valide les prompts optimisés, puis applique P2–P8 aux formes "
        "installées (avec cascade KO-L004) » + précision trace 1a245924e61d7105 « tout doit être modifié en suivant les protocoles "
        "et les règles de mon écosystème ») : P2 SKILL.md 46 841 → 30 610 octets (< 30 Kio §2.2 — entrée v3.49.0 migrée R4 "
        "byte-identité references/journal-versions.md, table §1.2bis déplacée R1/R4 references/protocoles-detailles.md §hooks-patterns, "
        "frontmatter/§1.16/§1.18 condensés, fusions R6 §1.2-§5, 0 section supprimée, used_at retiré des dépendances — usage §3 + KB) ; "
        "P3 ensure-installed.py --check --quiet (rc + verdict ~30 tokens, addition pure) ; P4 É1-PROMPT-GATEWAY by-pass « déjà-normalisé » "
        "(prompt conforme grammaire §A → phases C-D by-passées, passage journalisé) ; P5 grille-token contingences explicites "
        "(reprise garde rc=0 : 300-800 / réinstallation dirigée : ≈ 50 000) ; P6 PM-INSTALL v1.10.10 < 40 Kio (doublons fusionnés, "
        "fast-path P1 en tête, §7 compacté 1 ligne/version — table originale R4 verbatim @historique/historiques-par-skill/install-ecosysteme.md, "
        "drift correct-work v2.12.1→v2.12.2 résorbé au passage) ; P7 marqueur scripts/verdict-installation.json (certification-complete.py "
        "écrit, garde --marqueur lit — raccourci, preuve = certification ×2) ; P8 normative SHARED v1.7.49 §1.2/§3.2 + PM-INSTALL fast-path + "
        "gen-plan §1.16 (toute installation via la garde É1-INSTALL, pipeline JAMAIS en direct sans rc≠0). MINOR (additions + refactoring "
        "documentaire R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement (generer-pm-skill.py, 1 841 lignes) "
        "+ SHARED v1.7.49 (P8) → v1.7.50 (recalibrage §6.1) + PM-INSTALL v1.10.10 (§2ter/§A.3/CTX) + PM v3.49.0 archivé R4 "
        "@historique/prompts-maitres/gen-plan/ + pin ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2 ; "
        "précédente : " + ancienne
    )

if abandons:
    print("ABANDON SANS ÉCRITURE :")
    for a in abandons:
        print("  -", a)
    sys.exit(2)

KB.write_text("\n".join(lignes), encoding="utf-8")
print("KB : entrée gen-plan v3.50.0 (titre + Description + Dernière calibration)")
sys.exit(0)
