#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P2 passe 7 — finalisation (B1 verrouillé). 0 OK · 2 ABANDON · 1 dépassement."""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import sys
from pathlib import Path

SKILL = Path("/home/z/my-project/skills/gen-plan/SKILL.md")
texte = SKILL.read_text(encoding="utf-8")
lignes = texte.split("\n")
abandons = []
taille_avant = len(texte.encode("utf-8"))


def remplacer_ligne(prefixe, nouveau, attendu=1):
    idx = [i for i, l in enumerate(lignes) if l.startswith(prefixe)]
    if len(idx) != attendu:
        abandons.append(f"ligne « {prefixe[:60]}… » : {len(idx)} occ., attendu {attendu}")
        return
    lignes[idx[0]] = nouveau


# §1.2bis : résumés pointent les intégrales déplacées R1 (R4 une information une source)
remplacer_ligne(
    "**9 hooks normatifs** (intégral :",
    "**9 hooks normatifs** — intégral (mécanique + arbitres) : `references/protocoles-detailles.md` §hooks-patterns (Answer key E1 · answer-key-checker E7/E8 · E7-DISP · Graph Diamond E9-E14 · Sondage borné · Observer E15 · E5-POIDS · R2-CACHE · É5-DISCIPLINES v3.49.0).",
)
remplacer_ligne(
    "**Hook E1-RES** : 4 vérifications",
    "**Hook E1-RES** : 4 vérifications AVANT analyse — intégral : `references/protocoles-detailles.md` (E1-RES).",
)
remplacer_ligne(
    "**Hook E7-DISP** : plan écrit + answer key",
    "**Hook E7-DISP** : affichage obligatoire, 6 points, garde bloquante (fenêtre native v3.39.0) — intégral : `references/protocoles-detailles.md` (point 6).",
)
# frontmatter : 2 lignes fusionnées
remplacer_ligne(
    "  classification Type 1-4, tagging #token, scripts Python uniquement (N3), progressive",
    "  classification Type 1-4, tagging #token, Python uniquement (N3), progressive disclosure R1,",
)
remplacer_ligne(
    "  disclosure R1, glossaire alias-eco inline $FACON/$FACON2 (§A), déclencheurs verbatim",
    "  glossaire alias-eco inline $FACON/$FACON2 (§A), déclencheurs verbatim",
)
# É1-INSTALL : clause AUTO-RÉPARATION resserrée
remplacer_ligne(
    "- **É1-INSTALL — garde avec PRÉEMPTION**",
    "- **É1-INSTALL — garde avec PRÉEMPTION** : AVANT E1 : `ensure-installed.py --check` (shim racine → repli bootstrap si `skills/gen-plan/` absent, PM-INSTALL §3.2-d). rc=0 → no-op ; rc≠0 → suspension + réinstallation INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE + skills routés É5-ROUTAGE, verdict INSTALLE-POUR-PLAN ; SEEDS-FIRST §2bis) ; **v3.49.0** : garde à TOUTE invocation ; **v3.50.0** : `--quiet` (rc + verdict ~30 tokens) et `--marqueur` (« à jour ? » en une lecture quand les SHAs concordent — raccourci, preuve = certification ×2). **P8 (v3.50.0)** : toute demande d'installation passe par la garde — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0. Idempotente ; SKILL.md d'entrées KB manquants → AUTO-RÉPARÉS miroir (INSTALLE-REPARÉ) ; voie COMPLÈTE n°9 réservée à l'écosystème ABSENT/ENDOMMAGÉ (R4 — intégral : `references/protocoles-detailles.md`).",
)
# §5.6 : clauses P6/P8 resserrées
remplacer_ligne(
    "- **v3.50.0 (2026-12-05, web-543e5547",
    "- **v3.50.0 (2026-12-05, web-543e5547 — validation propriétaire P2-P8 : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) »)** : **P2** SKILL.md < 30 Kio (entrée v3.49.0 migrée R4 `references/journal-versions.md` ; §1.16/§1.18/frontmatter condensés ; fusions R6 §1.2-§5 — 0 section supprimée ; table §1.2bis déplacée R1/R4 `references/protocoles-detailles.md` §hooks-patterns ; `used_at` retiré — usage §3 + KB) ; **P3** `--check --quiet` (rc + verdict ~30 tokens) ; **P4** by-pass « déjà-normalisé » (grammaire §A → C-D by-passées) ; **P5** contingences grille-token (reprise 300-800 / réinstallation ≈ 50 000) ; **P6** PM-INSTALL v1.11.0 < 40 Kio (doublons fusionnés, fast-path P1, lignage → §7, CORPUS_ATTENDU recalibré KO-L003) ; **P7** marqueur `verdict-installation.json` (certification écrit, garde `--marqueur` lit — preuve = certification ×2) ; **P8** normative installation-via-garde (SHARED §1.2/§3.2 + PM-INSTALL + §1.16). MINOR (additions + R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement + KB + PM v3.49.0 archivé @historique + ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2.",
)

if abandons:
    print("ABANDON SANS ÉCRITURE — substitutions verrouillées violées :")
    for a in abandons:
        print("  -", a)
    sys.exit(2)

nouveau_texte = "\n".join(lignes)
SKILL.write_text(nouveau_texte, encoding="utf-8")
taille_apres = len(nouveau_texte.encode("utf-8"))
titres = [l for l in nouveau_texte.split("\n") if l.startswith("## ")]
print(f"SKILL.md : {taille_avant} → {taille_apres} octets (limite 30 720)")
print(f"sections ## conservées : {len(titres)}")
sys.exit(0 if taille_apres <= 30720 else 1)
