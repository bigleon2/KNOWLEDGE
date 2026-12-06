#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
P2 passe 2 — condensations complémentaires SKILL.md gen-plan (méthode B1 verrouillée).
Déplacement R1/R4 byte-identité de la table §1.2bis vers references/protocoles-detailles.md
(précédent v3.39.0 « re-curation progressive disclosure » — contingences).
Codes retour : 0 OK · 2 ABANDON verrouillé · 1 dépassement limite.
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import hashlib
import sys
from pathlib import Path

RACINE = Path("/home/z/my-project")
SKILL = RACINE / "skills/gen-plan/SKILL.md"
PROTO = RACINE / "skills/gen-plan/references/protocoles-detailles.md"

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


# ── A. Déplacement R1/R4 : §1.2bis table + paragraphes → protocoles-detailles ─
i_d = [i for i, l in enumerate(lignes) if l.startswith("### §1.2bis Hooks patterns avancés")]
i_f = [i for i, l in enumerate(lignes) if l.startswith("**Hook E7-DISP — affichage obligatoire")]
if len(i_d) != 1 or len(i_f) != 1 or i_d[0] > i_f[0]:
    abandons.append("bloc §1.2bis introuvable ou non unique")
else:
    bloc = lignes[i_d[0]:i_f[0] + 1]
    sha_bloc = hashlib.sha256("\n".join(bloc).encode("utf-8")).hexdigest()
    ptexte = PROTO.read_text(encoding="utf-8")
    if "### §hooks-patterns — Table intégrale des hooks patterns avancés" in ptexte:
        pass  # déjà déplacée (idempotence)
    else:
        ptexte += (
            "\n\n### §hooks-patterns — Table intégrale des hooks patterns avancés (§1.2bis — déplacée R1/R4 byte-identité v3.50.0)\n\n"
            "> **Provenance (R4 byte-identité — re-curation R1 v3.50.0, validation propriétaire P2-P8 2026-12-05)** : table des 9 hooks + paragraphes E1-RES/E7-DISP déplacés VERBATIM depuis le SKILL.md gen-plan §1.2bis — jamais réédités, jamais dupliqués (le SKILL.md conserve un résumé opérationnel + le présent pointeur — progressive disclosure, précédent v3.39.0 contingences). SHA-256 du bloc déplacé : `" + sha_bloc + "`.\n\n"
            + "\n".join(bloc) + "\n"
        )
        PROTO.write_text(ptexte, encoding="utf-8")
    lignes[i_d[0]:i_f[0] + 1] = """### §1.2bis Hooks patterns avancés (v3.13.0, phase N20 — table intégrale déplacée R1 v3.50.0 : `references/protocoles-detailles.md` §hooks-patterns)

<!-- PATTERN:GEN-PLAN-HOOKS-PATTERNS-v1.0.0 -->

**9 hooks normatifs** (mécanique détaillée + arbitres : `references/protocoles-detailles.md` §hooks-patterns) : **Answer key obligatoire** (E1 — chaque décision E1 = entrée `D0NN` criterion/verification, schéma `references/answer-key-template.md`) · **Arbitre answer-key-checker** (E7/E8 — verdict PASS requis pour S1/S2, 16 checks) · **E7-DISP** (affichage obligatoire du plan — garde `check_plan_protocol.py` P1-P5 ; fenêtre native v3.39.0) · **Graph Diamond** (E9-E14 — parallélisation par défaut sur preuve d'indépendance) · **Sondage borné** (inspection transverse bornée — mode fichiers -l d'abord) · **Observer** (E15 — knowledge-observer modes M1-M2) · **E5-POIDS** (arbitre poids-chargement — CRITIQUE ≥ 60 Kio / LOURD ≥ 30 Kio → lecture ciblée) · **R2-CACHE** (cache de verdicts `cache-verdicts.py` — un verdict figé n'est JAMAIS une preuve en soi) · **É5-DISCIPLINES** (routage-disciplines.py — orchestration des disciplines, v3.49.0).

**Hook E1-RES — ouverture de session** : 4 vérifications AVANT analyse (lecture préalable B-11 · collecte G-RES · fraîcheur du plan · garde post-coupure règle d'or n°9) ; reprise v3.27.0 : worklog + fraîcheur + E13 + E8 + R5 + affichage — état « en vol » dérivé du DISQUE (RC3).
**Hook E7-DISP** : plan écrit + answer key + verdict E8 (horodatages couplés) + worklog R5 `PLAN-AFFICHE` + bloc au chat — garde bloquante, REJOUABLE ; fenêtre native (v3.39.0, Z.ai `TodoWrite`/`TodoRead`) mise à jour à chaque fin d'étape ; intégral : `references/protocoles-detailles.md` (point 6).

<!-- FIN-PATTERN:GEN-PLAN-HOOKS-PATTERNS-v1.0.0 -->

<!-- RÉSUMÉ v3.50.0 — table intégrale déplacée R1/R4 byte-identité : references/protocoles-detailles.md (§hooks-patterns) -->""".split("\n")
    print(f"§1.2bis déplacée R1/R4 : SHA bloc = {sha_bloc[:16]}… (byte-identité)")

# ── B. Frontmatter : description + used_at condensés ──────────────────────────
remplacer_ligne(
    "description: >",
    """description: >
  Skill de planification de tâches pour assistant IA — 4 modes (M1-M4), 15 étapes (E1-E15),
  classification Type 1-4, tagging #token, scripts Python uniquement (N3),
  progressive disclosure R1 (résumés inline, intégral en references/), glossaire alias-eco
  inline $FACON/$FACON2 (§A), déclencheurs verbatim « intègre dans le plan d'actions » (E13)
  et « met à jour » (re-génération), mode step SANS AUCUNE validation du propriétaire
  (seul step-ok en demande), correct-work(CIBLE) par étape terminée (v3.44.0),
  règle FAIL-CLOSE §1.18 (v3.48.0), garde É1-INSTALL à TOUTE invocation (v3.49.0 —
  réinstallation INDISPENSABLES ADAPTÉS au plan, fermeture MINIMALE, INSTALLE-POUR-PLAN),
  É1-PROMPT-GATEWAY by-pass « déjà-normalisé » (v3.50.0), É5-ROUTAGE + porte agents
  COMPLEXE >= 2/5 (§1.17), É5-DISCIPLINES (v3.49.0), P2-P8 économie tokens (v3.50.0) —
  lignage : references/journal-versions.md.""",
)
remplacer_ligne(
    '    used_at: "E1, E8 hook, contrôle par phase',
    '    used_at: "E1, E8, CIBLE par étape (v3.44.0)"',
)
remplacer_ligne(
    '    used_at: "E15 (analyse post-session, modes M1-M2)"',
    '    used_at: "E15 (M1-M2)"',
)
remplacer_ligne(
    '    used_at: "Hook E1-RES (collecte G-RES, ouverture de session)"',
    '    used_at: "E1-RES, E6, E9-E14"',
)
remplacer_ligne(
    '    used_at: "É1-PROMPT-GATEWAY (pré-traitement de la demande, §1.16) + délégation §1.6/§1.9"',
    '    used_at: "É1-PROMPT-GATEWAY §1.16 + délégation"',
)
remplacer_ligne(
    '    used_at: "É5-DISCIPLINES (mobilisation des disciplines + protocole d\'évolution du plan, §1.16)"',
    '    used_at: "É5-DISCIPLINES (§1.16)"',
)

# ── C. §1.3 normes : 1 ligne ───────────────────────────────────────────────────
remplacer_bloc(
    "### §1.3 Normes",
    "### §1.4 Philosophie clés",
    """### §1.3 Normes

**N1** tagging #token (grille auto-calibrée après exécutions) · **N2** snippets réutilisables tagués et versionnés · **N3** Python uniquement (aucun bash/sh/powershell).

### §1.4 Philosophie clés""",
)

# ── D. §1.4 : items condensés ─────────────────────────────────────────────────
remplacer_ligne(
    "7. **Lecture bloc par bloc**",
    "7. **Lecture bloc par bloc** — fichiers > 500 lignes : blocs successifs (limit/offset) avec synthèses — jamais d'un seul coup (`references/profils-ressource.md`).",
)
remplacer_ligne(
    "1. **Read before planning**",
    "1. **Read before planning** — toujours lire le projet avant de planifier.",
)

# ── E. §1.6 : socle condensé ─────────────────────────────────────────────────
remplacer_ligne(
    "- **Socle SHARED d'abord**",
    "- **Socle** : context engineering (SHARED d'abord, lecture bloc par bloc) · loop (boucle E10-E13 + auto-calibration E15) · graph (KB graphe bidirectionnel versionné) · harness (profils + signaux, hooks E8/par phase, worklog) · prompt-engineering (méthode-mère gen-plan, PEK v4.1) · refactoring engineering n°55 (comportement observable préservé ; garde-fous refactor-guard) · refactoring test (outil n°55, anti-auto-certification) · agent engineering n°56 (cadrage/routage/outillage des tâches d'agents).",
)
remplacer_ligne(
    "- **Mobilisation** : tables E1-E8",
    "- **Mobilisation** : tables intégrales `references/disciplines-mobilisation.md` (E1-E8, n°54-55, E15, déclencheur × modes) ; socle commun à tout déclencheur §A. **Hook continu E9-E14** : G-RES aux checkpoints E11 ; PRESSION → ECO, CRITIQUE → série/PAUSE. **Orchestration (v3.49.0)** : décision + protocole d'évolution (E13 règle d'or n°3 + re-injection MÉCANIQUE des résultats vérifiés aux checkpoints E11/frontières de groupes — scan disque KO-L003) portées par `orchestration-disciplines` (É5-DISCIPLINES) — tables = source unique R4.",
)

# ── F. KO-L011 / KO-L007 : léger condensé ────────────────────────────────────
remplacer_ligne(
    "- **KO-L011 — Assainissement SSE",
    "- **KO-L011 — Assainissement SSE avant JSON.parse** (v3.43.0) : `SyntaxError` + `data:` (trame SSE soumise à JSON.parse) → jamais de re-jeu à l'identique (erreur déterministe de format) ; assainir AVANT parse — `scripts/adaptation-json-sse.py` (strip préfixes `data:`/`event:`/`id:`/`retry:`, filtre `[DONE]`, parse par payload, repli bloc `{…}`, rc 0/2) ; échec persistant → voie non-streaming (max 2 rounds — SHARED §4.4) ; journalisée worklog (règle d'or n°1).",
)

# ── G. É1-INSTALL / É1-PROMPT-GATEWAY / É5-ROUTAGE : léger resserrage ────────
remplacer_ligne(
    "- **É1-INSTALL — garde avec PRÉEMPTION**",
    "- **É1-INSTALL — garde avec PRÉEMPTION** : à l'ouverture de session, AVANT E1 : `ensure-installed.py --check` (shim racine → repli bootstrap si `skills/gen-plan/` absent, PM-INSTALL §3.2-d). rc=0 → no-op ; rc≠0 → suspension + réinstallation des éléments INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE + skills routés É5-ROUTAGE, verdict INSTALLE-POUR-PLAN ; SEEDS-FIRST §2bis) ; **v3.49.0** : garde à TOUTE invocation ; **v3.50.0** : `--quiet` (rc + verdict, ~30 tokens) et `--marqueur` (réponse « à jour ? » en une lecture quand les SHAs concordent — raccourci, preuve = certification ×2, frontière R2-CACHE). **P8 (v3.50.0)** : toute demande d'installation passe par la garde É1-INSTALL — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0. Idempotente ; SKILL.md d'entrées KB manquants → AUTO-RÉPARÉS depuis le miroir (INSTALLE-REPARÉ) ; **alignement règle d'or n°9** : voie COMPLÈTE (4 temps) réservée à l'écosystème ABSENT/ENDOMMAGÉ, fermeture MINIMALE quand les piliers sont sains — n°9 = règle SOURCE, É1-INSTALL = implémentation (R4 ; intégral : `references/protocoles-detailles.md`).",
)
remplacer_ligne(
    "- **É1-PROMPT-GATEWAY — pré-traitement de la demande",
    "- **É1-PROMPT-GATEWAY — pré-traitement de la demande (v3.46.0)** : après É1-INSTALL et AVANT E1 : si le prompt n'a pas déjà été normalisé par le PROMPT-GATEWAY de agent-prompt-engineering (v1.2.0 — phases A-B systématiques, C-D conditionnelles au verdict COMPLEXE >= 2/5), l'agent l'invoque pour réécrire la demande ; la version normalisée alimente E1 et l'answer key. **By-pass « déjà-normalisé » (v3.50.0)** : un prompt conforme à la grammaire §A (`gen-plan (<mode>) : \"{…}\"`) est journalisé « déjà-normalisé » et passe direct (phases C-D by-passées — même mécanisme que le passage court/simple) ; les demandes courtes/simples passent également direct (passage journalisé).",
)
remplacer_ligne(
    "- **É5-ROUTAGE — décision mécanique de routage",
    "- **É5-ROUTAGE — décision mécanique de routage skills + agents (v3.47.0, Task 114)** : à E5 et E7, exécuter `routage-skills-agents.py --tache \"<demande normalisée>\" --format json` : lecture des frontmatters INSTALLÉS (source unique R4, zéro lag KO-L004) → recommandation (skills scorés + verdict de complexité 5 critères) ; les skills alimentent E5 (croisement registre KB + poids-chargement) ; les AGENTS seulement si COMPLEXE (>= 2/5 — porte §1.17) ; sortie download/routage-dernier.json ; idempotent, < 1 s.",
)

# ── H. §1.18 : léger resserrage ──────────────────────────────────────────────
remplacer_ligne(
    "- **Invariant (anti-report)**",
    "- **Invariant (anti-report)** : une étape (et tout groupe qui la contient) ne peut PAS passer `[TERMINÉ]` avec au moins un FAIL ouvert — y compris NON BLOQUANT ; correction IMMÉDIATE avant fermeture de l'étape, aucun report, aucune liste « connu/non gênant ».",
)
remplacer_ligne(
    "- **Journal obligatoire**",
    "- **Journal obligatoire** : chaque FAIL journalisé append-only dans `journal-fails.md` (horodatage · Task · étape · arbitre · sévérité · verdict · correctif · horodatage de correction) ; entrée FERMÉE à la correction ; une étape ne se ferme que si TOUTES ses entrées sont fermées ; jamais écrasé ni élagué (R4/R5).",
)
remplacer_ligne(
    "- **Portée** : tous verdicts FAIL",
    "- **Portée** : tous verdicts FAIL d'arbitres mécaniques et contrôles manuels équivalents ; sous-tâches incluses (FAIL remonté sous le Task ID parent).",
)

# ── I. §2.2 tree commentaires : 3 lignes ─────────────────────────────────────
remplacer_bloc(
    "├── references/",
    "    └── trigger_evals.json            # 15 cas",
    """├── references/                       # 15 fichiers — intégraux à la demande (R1) :
│   # etapes-detaillees · grille-token · classification-types · profils-ressource ·
│   # guide-selection-agent-skill · prompt-engineering-kit · patterns-avances-qwen ·
│   # answer-key-b12 · answer-key-template · graph-diamond-pattern · observation-patterns ·
│   # regles-or · disciplines-mobilisation · protocoles-detailles · journal-versions (§5.6)
└── evals/
    ├── evals.json                    # 9 evals
    └── trigger_evals.json            # 15 cas""",
)

# ── J. §2.1 / §2.4 : léger condensé ──────────────────────────────────────────
remplacer_bloc(
    "### §2.1 Stack",
    "### §2.2 Structure",
    """### §2.1 Stack

Python (scripts) · Markdown (documentation) · YAML (frontmatter) ; environnement `skills/gen-plan/` ; aucune dépendance externe (sauf intégration KB).

### §2.2 Structure""",
)
remplacer_ligne(
    "### §2.4 Profils ressource",
    """### §2.4 Profils ressource

| Profil | Contexte | Règles clés |
|--------|----------|-------------|
| **NORMAL** | Par défaut | 15 étapes, tous les skills, surveillance complète |
| **ECO** | < 5 sessions, #token < 3500 | Étapes réduites, 1 checkpoint, pas de matrice dynamique KB |
| **VIEUX PC** | Matériel limité | Règles ECO + scripts < 100 lignes, pas de graphiques |""",
)

# ── K. §3 : lignes fusionnées ────────────────────────────────────────────────
remplacer_ligne(
    "| context-engineering · loop-engineering · graph-engineering · harness-engineering |",
    "| context-engineering · loop-engineering · graph-engineering · harness-engineering | Mobilisation (§1.6) — déclenchement automatique (SHARED §7) |",
)
remplacer_ligne(
    "| spec-driven-development · memory-engineering · fleet-engineering |",
    "| spec-driven-development · memory-engineering · fleet-engineering | Détention orchestrée (SHARED §7, registre §8 du skill) |",
)

# ── L. §4 : plages fusionnées + contingences resserrées ──────────────────────
remplacer_bloc(
    "Résumé des plages clés",
    "- **Routage É5-ROUTAGE (v3.47.0)**",
    """Résumé des plages clés (grille complète : `references/grille-token.md`) :

- **Plages** : planification E1-E2 800-1500 · exécution simple 2000-5000 · exécution complexe 10000-20000 #token ; **coefficients** 0.8x (faible) → 1.5x (critique), ECO 0.7x, VIEUX PC 0.5x.
- **Contingences (preuves : `references/grille-token.md`)** : **profil frais local ×3-4** (v3.28.1) ; **appels API en masse ×2-3** (429/backoff, v3.28.1) ; **récupération externe bloquée ×3-4** (WAF/SPA, v3.28.2) ; **reprise de session (garde rc=0) : 300-800 #token** et **réinstallation dirigée : ≈ 50 000 #token** (v3.50.0 — E4 ne planifie JAMAIS de réinstallation sans verdict de garde rc≠0, P8) ; **Routage É5-ROUTAGE (v3.47.0)** : ~300 #token par plan — catalogue des déclencheurs non incrusté (R4 + poids sous le seuil CRITIQUE 60 Kio).""",
)

# ── M. §5.1-5.3 : fusion ultime ──────────────────────────────────────────────
remplacer_bloc(
    "### §5.1 Nommage",
    "### §5.4 Hook correct-work par phase ET par étape",
    """### §5.1 Nommage

Répertoires/fichiers : kebab-case · Versions : semver · Tags : préfixe `#` · Variables : `{{VAR}}`.

### §5.2 Python uniquement (N3)

Tous les scripts générés en Python — aucun script shell ; portabilité cross-platform.

### §5.3 Tagging #token (N1)

Chaque étape et chaque skill reçoit un tag `#token` ; grille auto-calibrée à E15.

### §5.4 Hook correct-work par phase ET par étape""",
)

# ── N. §5.4 : fusion du complément FAIL-CLOSE ────────────────────────────────
remplacer_bloc(
    "Dès qu'une PHASE se termine :",
    "**Complément FAIL-CLOSE (v3.48.0, §1.18)**",
    """**Hook phase + étape (mode NULL, granularité étape v3.44.0)** : dès qu'une PHASE se termine, `correct-work(livrables de la phase, mode=CIBLE)` avant la phase suivante (PASS → suivante ; PASS AVEC RÉSERVES → réserves au worklog, exécution continue ; FAIL → pause, correction, re-vérification) ; dès qu'une ÉTAPE se termine, même contrôle AVANT l'étape suivante — le statut `verified` de l'answer key est subordonné au verdict CIBLE (KO-L003). Le hook E8 reste la vérification finale.
**Complément FAIL-CLOSE (v3.48.0, §1.18)** : jamais de clôture d'étape avec FAIL ouvert — même non bloquant — sans correction immédiate + entrée fermée dans `journal-fails.md`.""",
)

# ── O. §5.5 : condensé final ─────────────────────────────────────────────────
remplacer_ligne(
    "**Couche d'organisation transverse (v3.25.0",
    "**Couche d'organisation transverse (v3.25.0, tous modes — portes de confirmation EXCLUSIVES au mode step-ok, v3.45.0 : les modes step et NULL n'en demandent JAMAIS)** : **groupe `G<k>`** (correct-work(groupe)) → **sous-groupes `SG<k>.<j>`** (lot 2-5 tâches) → **tâches `T<k>.<j>.<i>`** (tag #token) ; statuts dérivés de l'état vérifiable (KO-L003) : `[À FAIRE]`/`[EN COURS]`/`[TERMINÉ]`/`[BLOQUÉ]`/`[REPORTÉ]`, compteurs n/m ; cadence : fenêtre native au début (E7-DISP point 6), PLAN-AFFICHE d'évolution + tableau à l'ouverture de groupe, fenêtre mise à jour à chaque fin de groupe, tableau final + verdict à la clôture ; orthogonal à l'exécution (couche de LECTURE), Graph Diamond dès preuve d'indépendance (série = exception tracée), groupes plats normalisés à l'ouverture (R6/R2). Intégral : `references/protocoles-detailles.md` §5.5.",
)

# ── P. §5.6 : entrée v3.50.0 resserrée (garde la cartographie P2-P8) ─────────
remplacer_bloc(
    "- **v3.50.0 (2026-12-05, web-543e5547",
    "- **v3.49.0 (résumé — entrée intégrale migrée R4",
    """- **v3.50.0 (2026-12-05, web-543e5547 — validation propriétaire P2-P8 : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) »)** : **P2** SKILL.md < 30 Kio (§2.2 respectée — entrée v3.49.0 migrée R4 byte-identité `references/journal-versions.md`, §1.16/§1.18 condensés, frontmatter condensé, fusions R6 complémentaires §1.2bis/§1.2-1.8/§2/§3/§4/§5 — 0 section supprimée, table §1.2bis déplacée R1/R4 byte-identité `references/protocoles-detailles.md` §hooks-patterns) ; **P3** `--check --quiet` (rc + verdict, ~30 tokens — JSON complet sans --quiet) ; **P4** É1-PROMPT-GATEWAY by-pass « déjà-normalisé » (prompt conforme grammaire §A → phases C-D by-passées) ; **P5** grille-token contingences explicites (reprise garde rc=0 : 300-800 / réinstallation dirigée : ≈ 50 000) ; **P6** PM-INSTALL v1.11.0 < 40 Kio (fusion doublons §0/§1, fast-path P1, lignage → §7, CORPUS_ATTENDU recalibré KO-L003) ; **P7** marqueur `scripts/verdict-installation.json` (écrit par la certification, lu par `--marqueur` — raccourci, preuve = certification ×2) ; **P8** normative SHARED §1.2/§3.2 + PM-INSTALL + §1.16 : toute installation passe par la garde É1-INSTALL, jamais de pipeline en direct sans rc≠0. MINOR (additions + refactoring documentaire R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement + KB + PM v3.49.0 archivé @historique + pin ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2.
- **v3.49.0 (résumé — entrée intégrale migrée R4""",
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
