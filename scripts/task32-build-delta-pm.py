#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 32 G1 — Construit le delta JSON de la cascade PM clone-chat v2.0.2→v2.3.2.

Dérivation MÉCANIQUE depuis skills/clone-chat/SKILL.md v2.3.2 (source de vérité,
R4) : le bloc §1.12-§1.14 et la description frontmatter sont extraits
byte-stable, aucune invention. Les ancres « old » sont vérifiées contre le PM
v2.0.2 (count exact) AVANT écriture — abandon sans écriture si écart.
"""
import json
import re
import sys
from pathlib import Path

REPO = Path("/home/z/my-project/KNOWLEDGE-repo")
SKILL = REPO / "skills/clone-chat/SKILL.md"
PM = REPO / "skills/@mon-ecosysteme/PROMPT-MAITRE-CLONE-CHAT-v2.0.2.md"
OUT = Path("/home/z/my-project/scripts/task32-delta-pm-clone-chat.json")

skill = SKILL.read_text(encoding="utf-8")
pm = PM.read_text(encoding="utf-8")

# --- extraction byte-stable du bloc §1.12-§1.14 (de "### §1.12" à la fin de §1.14) ---
m_start = skill.index("### §1.12 Modes thématiques (v2.1.0)")
m_end = skill.index("## §2 — SPÉCIFICATION TECHNIQUE")
bloc = skill[m_start:m_end].rstrip()  # retire "---" final + lignes vides

# --- extraction de la description frontmatter étendue (v2.1.0→v2.3.2) ---
d_start = skill.index("  propriété auto-clonage.\n") + len("  propriété auto-clonage.\n")
d_end = skill.index("dependencies:\n", d_start)
desc_ext = skill[d_start:d_end].rstrip()  # lignes "  Modes thématiques v2.1.0 : ..." -> "  ... intégration optionnelle)."

# --- vérification des ancres (count exact sur le PM de base) ---
def ancre_ok(motif: str, attendu: int, label: str) -> None:
    c = pm.count(motif)
    if c != attendu:
        print(f"ABANDON : ancre [{label}] trouvée {c} fois (attendu {attendu})")
        sys.exit(2)

ancre_ok("- `clone-chat` ou `clone_chat`\n- `clone la discussion` ou `clone cette session`", 1, "§A")
ancre_ok("sans perte d'information.\n\n### §1.2", 1, "§1.1")
ancre_ok("- **Protocole de Découverte** : voir SHARED §2.3\n\n---\n\n## §2 — SPÉCIFICATION TECHNIQUE", 1, "§1.11→§2")
ancre_ok("    └── clone-template.md\n```", 1, "§2.7")
ancre_ok("  - auto-clonage\n  - worklog\ndescription: >", 1, "§4 tags")
ancre_ok("  propriété auto-clonage.\ndependencies:", 1, "§4 description")
ancre_ok("## ⚙️ CONTEXTE SYSTÈME (Extrait SHARED v1.6.8)", 1, "§0 en-tête")
ancre_ok("| 8 | Template présent | `références/clone-template.md` | File exists |", 1, "§6 check 8")
ancre_ok("\n| v2.0.2 | 2026-10-23 | Optimisation", 1, "§7 v2.0.2")

delta = {
    "history": (
        "Génération mécanique KO-L004 v1.1.0 (`scripts/generer-pm-skill.py`) — rattrapage corpus "
        "R2 : montées v2.1.0→v2.3.2 reflétées au PM (§A déclencheurs thématiques/YAML, §1.1, "
        "§1.12-§1.14 modes thématiques + cache d'analyse + jumeau YAML, §2.7 theme-template, "
        "§4 frontmatter, §6 check 8, §0 en-tête SHARED vivante) ; deltas copiés byte-stable du "
        "SKILL.md v2.3.2 (R4) ; recalibrage croisé : SHARED §6.1, PM-INSTALL §2ter/§A.3 "
        "(Task 32, directive 1a2266133142ee65 — différés consignés)"
    ),
    "subs": [
        # §A — déclencheurs thématiques + YAML (copie du SKILL.md)
        {
            "old": "- `clone-chat` ou `clone_chat`\n- `clone la discussion` ou `clone cette session`",
            "new": ("- `clone-chat` ou `clone_chat`\n"
                    "- `clone-chat --theme` — analyse de l'intégralité de la discussion et table des thèmes (sous-projets) principaux (v2.1.0)\n"
                    "- `clone-chat (<theme>)` — clone partiel restreint au thème précisé ; `(ALL)` = un clone par thème + index (v2.1.0)\n"
                    "- `clone-chat --yaml` (alias `clone-chat --yalm`) — clone complet + jumeau `.yaml` structuré dérivé (v2.3.0 ; combinable aux modes thématiques ; formulation propriétaire « clones au format YALM » acceptée)\n"
                    "- `clone la discussion` ou `clone cette session`"),
            "count": 1,
        },
        # §1.1 — phrase jumeau YAML (copie du SKILL.md)
        {
            "old": "sans perte d'information.\n\n### §1.2",
            "new": ("sans perte d'information. Depuis v2.3.0 (`--yaml`), le clone peut être accompagné d'un "
                    "**jumeau YAML** : vue structurée machine-lisible dérivée du Markdown, qui demeure le seul "
                    "format canonique (§1.14).\n\n### §1.2"),
            "count": 1,
        },
        # §1.12-§1.14 — insertion intégrale (copie byte-stable du SKILL.md)
        {
            "old": "- **Protocole de Découverte** : voir SHARED §2.3\n\n---\n\n## §2 — SPÉCIFICATION TECHNIQUE",
            "new": "- **Protocole de Découverte** : voir SHARED §2.3\n\n" + bloc + "\n\n---\n\n## §2 — SPÉCIFICATION TECHNIQUE",
            "count": 1,
        },
        # §2.7 — theme-template.md (copie du SKILL.md)
        {
            "old": "    └── clone-template.md\n```",
            "new": "    ├── clone-template.md\n    └── theme-template.md\n```",
            "count": 1,
        },
        # §4 — tags frontmatter (copie du SKILL.md)
        {
            "old": "  - auto-clonage\n  - worklog\ndescription: >",
            "new": "  - auto-clonage\n  - worklog\n  - themes\n  - cache\n  - yaml\n  - yalm\ndescription: >",
            "count": 1,
        },
        # §4 — description étendue (copie byte-stable du SKILL.md)
        {
            "old": "  propriété auto-clonage.\ndependencies:",
            "new": "  propriété auto-clonage.\n" + desc_ext + "\ndependencies:",
            "count": 1,
        },
        # §6 — check 8 : theme-template (dérivé de §2.7)
        {
            "old": "| 8 | Template présent | `références/clone-template.md` | File exists |",
            "new": "| 8 | Templates présents | `références/clone-template.md` + `références/theme-template.md` (v2.1.0) | File exists |",
            "count": 1,
        },
        # §0 — en-tête modernisé (forme canonique, SHARED vivante après recalibrage du tour)
        {
            "old": "## ⚙️ CONTEXTE SYSTÈME (Extrait SHARED v1.6.8)",
            "new": "## §0 — Contexte Système (SHARED v1.7.48)",
            "count": 1,
        },
        # §7 — lignes d'historique intermédiaires v2.1.0→v2.3.1 (sources : worklog + git)
        {
            "old": "\n| v2.0.2 | 2026-10-23 | Optimisation",
            "new": (
                "\n| v2.3.1 | 2026-11-29 | Task 29 (trace 1a2264508bc0ffdd, recommandation T4 du rapport Task 28) : attribution des faits transverses (§1.12.1) — tout fait clé sans thème porté par l'index `(ALL)` (carte globale, section « Faits transverses », preuve ≥2 R4) ; garde union clones ∪ index ≡ faits clés du clone complet (cible T4 70/70 atteinte, zéro fait perdu, zéro contamination check 9(a)) ; le clone complet demeure le seul canonique (§1.12.2). |"
                "\n| v2.3.0 | 2026-11-28 | Task 21 (17ᵉ fenêtre, trace 1a221e5599452e2d — « YALM » formulation propriétaire interprétée YAML) : sortie duale `--yaml` (alias `--yalm`) — jumeau `.yaml` DÉRIVÉ non canonique (§1.14, règles R-1..R-6, check 10 : parse, 9 clés racines, couverture §0-§5, idempotence bytes) ; le Markdown demeure l'unique instantané canonique. |"
                "\n| v2.2.0 | 2026-11-28 | Task 19 (15ᵉ fenêtre, trace 1a221c134d34e9d1) : cache d'analyse des clones (§1.13) — le clone antérieur canonique = cache sémantique (réutilisation byte-stable des sessions couvertes, re-analyse du delta worklog uniquement, garde de couverture) ; le cache n'accélère JAMAIS la validation (8 checks sur le clone final). |"
                "\n| v2.1.0 | 2026-11-28 | Task 18 (14ᵉ fenêtre, trace 1a221abc2b446dfd) : modes thématiques — `--theme` (table des thèmes/sous-projets, règle de preuve ≥2, AUCUN clone), `(<theme>)` (clone partiel §0-§5 filtré, gabarit `références/theme-template.md`, §0bis exclusions), `(ALL)` (un clone par thème + index récapitulatif) ; check 9 (cohérence thématique) ; le clone complet demeure l'instantané canonique. |"
                "\n| v2.0.2 | 2026-10-23 | Optimisation"),
            "count": 1,
        },
    ],
}

# garde : le bloc §1.12-§1.14 extrait contient bien toutes les nouvelles sections
for s in ("§1.12.1", "§1.12.2", "§1.12.3", "§1.12.4", "§1.13", "§1.14"):
    assert s in bloc, f"section {s} absente du bloc extrait"

OUT.write_text(json.dumps(delta, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"delta écrit : {OUT}")
print(f"bloc §1.12-§1.14 : {len(bloc)} caractères ; description étendue : {len(desc_ext)} caractères")
print(f"subs : {len(delta['subs'])}")
