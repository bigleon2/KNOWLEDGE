#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P2 passe 4 — condensations finales (B1 verrouillé). 0 OK · 2 ABANDON · 1 dépassement."""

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


def remplacer_bloc(prefixe_debut, prefixe_fin, nouveau):
    i_d = [i for i, l in enumerate(lignes) if l.startswith(prefixe_debut)]
    i_f = [i for i, l in enumerate(lignes) if l.startswith(prefixe_fin)]
    if len(i_d) != 1 or len(i_f) != 1 or i_d[0] > i_f[0]:
        abandons.append(f"bloc « {prefixe_debut[:50]}… » → « {prefixe_fin[:50]}… »")
        return
    lignes[i_d[0]:i_f[0] + 1] = nouveau.split("\n")


# ── A. §1.1 modes : table → ligne ─────────────────────────────────────────────
remplacer_bloc(
    "### §1.1 Les 4 modes",
    "### §1.2 Les 15 étapes",
    """### §1.1 Les 4 modes

**M1 Planification** (analyse, classification, estimation, création du plan) · **M2 Exécution** (passage à l'action selon le plan) · **M3 Surveillance** (monitoring temps réel, détection d'écarts) · **M4 Adaptation** (ajustement du plan en cas de dérive).

### §1.2 Les 15 étapes (E1-E15)""",
)

# ── B. §1.4 : items 2/3/5/6/8 fusionnés ──────────────────────────────────────
remplacer_bloc(
    "1. **Read before planning**",
    "8. **Downgrade irréversible**",
    """1. **Read before planning** — toujours lire le projet avant de planifier.
2. **Performance-driven sélection** — le choix skill/agent est dicté par le gain de performance.
3. **Skills can launch specialized agents** — modèle à deux couches : Skill → Agent Spécialisé.
4. **Parallélisation par défaut sur preuve d'indépendance** (v3.24.0/v3.32.0 + émission v3.40.0 + sondage borné v3.41.0) — Graph Diamond (E9-E14), série = exception tracée ; dégradation 429 : `references/protocoles-detailles.md` (#4).
5. **Visible progress** — l'utilisateur sait toujours où on en est.
6. **CoT + Chaining avec auto-correction** — raisonnement structuré avant chaque action.
7. **Lecture bloc par bloc** — fichiers > 500 lignes : blocs successifs + synthèses (`references/profils-ressource.md`).
8. **Downgrade irréversible** — le profil ressource ne remonte jamais automatiquement.""",
)

# ── C. §1.2bis : paragraphes resserrés ───────────────────────────────────────
remplacer_ligne(
    "**9 hooks normatifs** (intégral :",
    "**9 hooks normatifs** (intégral : `references/protocoles-detailles.md` §hooks-patterns) : **Answer key obligatoire** (E1 — décisions `D0NN`) · **Arbitre answer-key-checker** (E7/E8 — PASS requis S1/S2) · **E7-DISP** (affichage obligatoire — garde P1-P5) · **Graph Diamond** (E9-E14 — parallélisation par défaut) · **Sondage borné** (inspection bornée) · **Observer** (E15) · **E5-POIDS** (lecture ciblée dès 30 Kio) · **R2-CACHE** (verdict figé jamais une preuve) · **É5-DISCIPLINES** (orchestration, v3.49.0).",
)

# ── D. §1.6 : socle ultra-compact ────────────────────────────────────────────
remplacer_ligne(
    "- **Socle** : context engineering",
    "- **Socle** (détail SHARED §7) : context (SHARED d'abord, lecture bloc par bloc) · loop (E10-E13 + auto-calibration E15) · graph (KB = graphe bidirectionnel versionné) · harness (profils + signaux, hooks E8/par phase, worklog) · prompt-engineering (méthode-mère gen-plan, PEK v4.1) · refactoring engineering n°55 (comportement observable préservé ; refactor-guard) · refactoring test (outil n°55, anti-auto-certification) · agent engineering n°56 (tâches d'agents).",
)

# ── E. §1.17 : resserré ───────────────────────────────────────────────────────
remplacer_bloc(
    "### §1.17 Décision d'agents — porte de complexité",
    "### §1.18 Règle FAIL-CLOSE",
    """### §1.17 Décision d'agents — porte de complexité et matrice dynamique (v3.47.0, Task 114)

La délégation à un agent (contexte plein — coût #token élevé) est JUSTIFIÉE uniquement en cas COMPLEXE : verdict >= 2/5 critères du script de routage (multi_livrables, multi_domaines >= 3 skills, horizon_long, parallele, integration_externe). En dessous : skills directs, aucun agent (motif journalisé — portegardes_agents). **Matrice DYNAMIQUE** (objectifs .agent lus à l'exécution — R4, jamais de copie statique) : verdict COMPLEXE = PORTE, score du script = MOTEUR, décision finale E5/E7 avec l'arbitre poids-chargement ; recommandation par `routage-skills-agents.py` (sous-tâches autonomes multi-phases d'un cas complexe).

### §1.18 Règle FAIL-CLOSE — correction obligatoire des FAILS à la fermeture d'étape (v3.48.0 — créée v3.41.0 session web-f68de5ac, directive propriétaire trace 1a1bb8a4a78f2bfd, citation verbatim archivée @historique/worklog ; renumérotée §1.18 au port v3.48.0)""",
)

# ── F. §2.3 : condensé ────────────────────────────────────────────────────────
remplacer_bloc(
    "### §2.3 Auto-calibration E15",
    "### §2.4 Profils ressource",
    """### §2.3 Auto-calibration E15

Écart estimé vs réel : 0-20 % → aucune action · 20-35 % → ajustement grille · > 35 % → recalibration complète. Historique : `references/grille-token.md`.

### §2.4 Profils ressource""",
)

# ── G. §2.4 : DEUX tables dupliquées (défaut passe 2 détecté par le verrou) → ligne ──
i_p = [i for i, l in enumerate(lignes) if l.startswith("| Profil | Contexte | Règles clés |")]
i_v = [i for i, l in enumerate(lignes) if l.startswith("| **VIEUX PC** | Matériel limité")]
if len(i_p) != 2 or len(i_v) != 2:
    abandons.append(f"§2.4 tables dupliquées : en-têtes={len(i_p)}, rows VIEUX PC={len(i_v)}")
else:
    lignes[i_p[0]:i_v[-1] + 1] = [
        "**NORMAL** (défaut : 15 étapes, tous les skills, surveillance complète) · **ECO** (< 5 sessions, #token < 3500 : étapes réduites, 1 checkpoint, pas de matrice KB) · **VIEUX PC** (matériel limité : règles ECO + scripts < 100 lignes, pas de graphiques)."
    ]

# ── H. §2.2 : commentaires references 4→3 lignes ─────────────────────────────
remplacer_bloc(
    "├── references/",
    "└── evals/",
    """├── references/                       # 15 fichiers — intégraux à la demande (R1) :
│   # etapes-detaillees · grille-token · classification-types · profils-ressource ·
│   # guide-selection-agent-skill · prompt-engineering-kit · patterns-avances-qwen ·
│   # answer-key-b12/template · graph-diamond-pattern · observation-patterns · regles-or ·
│   # disciplines-mobilisation · protocoles-detailles · journal-versions (§5.6)
└── evals/""",
)

# ── I. §2.5 : condensé ────────────────────────────────────────────────────────
remplacer_ligne(
    "Si activé : consultation de `{{KB_PATH}}`",
    "Si activé : consultation de `{{KB_PATH}}` (Protocole de Découverte SHARED §2.3, enrichissement E15) ; registre minimal `skills/KNOWLEDGE.md`, extensible à chaque matérialisation.",
)

# ── J. §3 : 4 dernières lignes fusionnées ────────────────────────────────────
remplacer_bloc(
    "| knowledge-observer | E15 (M1-M2)",
    "| orchestration-disciplines | É5-DISCIPLINES + protocole d'évolution (v3.49.0) |",
    """| knowledge-observer | E15 (M1-M2) — M3-M4 exigent verdict correct-work |
| resource-monitor · answer-key · knowledge.md | E1-RES/E6/E9-E14 · arbitrage E7/E8 (answer-key-checker.py) · enrichissement E15 |
| orchestration-disciplines | É5-DISCIPLINES + protocole d'évolution (v3.49.0) |""",
)

# ── K. §5.6 : entrée v3.50.0 resserrée une fois ──────────────────────────────
remplacer_ligne(
    "- **v3.50.0 (2026-12-05, web-543e5547",
    "- **v3.50.0 (2026-12-05, web-543e5547 — validation propriétaire P2-P8 : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) »)** : **P2** SKILL.md < 30 Kio (§2.2 respectée — entrée v3.49.0 migrée R4 byte-identité `references/journal-versions.md` ; §1.16/§1.18/frontmatter condensés ; fusions R6 §1.2-§5 — 0 section supprimée ; table §1.2bis déplacée R1/R4 byte-identité `references/protocoles-detailles.md` §hooks-patterns ; champ `used_at` retiré des dépendances — usage porté §3 + KB, R4) ; **P3** `--check --quiet` (rc + verdict ~30 tokens) ; **P4** É1-PROMPT-GATEWAY by-pass « déjà-normalisé » (grammaire §A → C-D by-passées) ; **P5** contingences grille-token explicites (reprise garde rc=0 : 300-800 / réinstallation dirigée : ≈ 50 000) ; **P6** PM-INSTALL v1.11.0 < 40 Kio (doublons §0/§1 fusionnés, fast-path P1, lignage → §7, CORPUS_ATTENDU recalibré KO-L003) ; **P7** marqueur `scripts/verdict-installation.json` (certification écrit, garde `--marqueur` lit — preuve = certification ×2) ; **P8** normative SHARED §1.2/§3.2 + PM-INSTALL + §1.16 (toute installation via la garde, jamais de pipeline direct sans rc≠0). MINOR (additions + R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement + KB + PM v3.49.0 archivé @historique + ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2.",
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
