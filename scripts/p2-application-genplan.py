#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
P2+P4+version — édition B1 à substitutions verrouillées de skills/gen-plan/SKILL.md
(validation propriétaire P2-P8, 2026-12-05 — protocoles écosystème : R2, R6 fusion,
R4 migration byte-identité §5.6 → references/journal-versions.md, KO-L003).

Méthode : chaque substitution est verrouillée — ancrage par préfixe de ligne UNIQUE
(comptage attendu n), ABANDON SANS ÉCRITURE si un comptage diverge. La migration
l'entrée §5.6 v3.49.0 VERBATIM vers references/journal-versions.md (preuve SHA).

Codes retour : 0 OK · 2 ABANDON verrouillé.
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
JOURNAL = RACINE / "skills/gen-plan/references/journal-versions.md"

texte = SKILL.read_text(encoding="utf-8")
lignes = texte.split("\n")
abandons = []


def compter_prefixe(prefixe: str) -> int:
    return sum(1 for l in lignes if l.startswith(prefixe))


def remplacer_ligne(prefixe: str, nouveau: str, attendu: int = 1):
    """Remplace la/les lignes commençant par `prefixe` (substitution verrouillée)."""
    idx = [i for i, l in enumerate(lignes) if l.startswith(prefixe)]
    if len(idx) != attendu:
        abandons.append(f"ligne « {prefixe[:60]}… » : {len(idx)} occurrence(s), attendu {attendu}")
        return
    lignes[idx[0]] = nouveau


def remplacer_bloc(prefixe_debut: str, prefixe_fin: str, nouveau: str, attendu_debut: int = 1, attendu_fin: int = 1):
    """Remplace le bloc de lignes [début..fin] inclusifs (ancrages préfixes uniques)."""
    i_debut = [i for i, l in enumerate(lignes) if l.startswith(prefixe_debut)]
    i_fin = [i for i, l in enumerate(lignes) if l.startswith(prefixe_fin)]
    if len(i_debut) != attendu_debut or len(i_fin) != attendu_fin or i_debut[0] > i_fin[0]:
        abandons.append(f"bloc « {prefixe_debut[:50]}… » → « {prefixe_fin[:50]}… » : début={len(i_debut)}, fin={len(i_fin)}")
        return
    lignes[i_debut[0]:i_fin[0] + 1] = nouveau.split("\n")


taille_avant = len(texte.encode("utf-8"))

# ── 0. Migration R4 : extraction VERBATIM de l'entrée §5.6 v3.49.0 ────────────
idx_v349 = [i for i, l in enumerate(lignes) if l.startswith("- **v3.49.0 (2026-11-28")]
if len(idx_v349) != 1:
    abandons.append(f"entrée v3.49.0 : {len(idx_v349)} occurrence(s), attendu 1")
else:
    entree_v349 = lignes[idx_v349[0]]
    sha_entree = hashlib.sha256(entree_v349.encode("utf-8")).hexdigest()
    jtexte = JOURNAL.read_text(encoding="utf-8")
    if "v3.49.0 (2026-11-28" in jtexte:
        pass  # déjà migrée (idempotence) — aucune insertion
    else:
        lignes_journal = jtexte.split("\n")
        idx_v348 = [i for i, l in enumerate(lignes_journal) if l.startswith("- **v3.48.0")]
        if len(idx_v348) != 1:
            abandons.append(f"journal-versions.md : ancre v3.48.0 = {len(idx_v348)} occurrence(s), attendu 1")
        else:
            lignes_journal.insert(idx_v348[0], entree_v349)
            JOURNAL.write_text("\n".join(lignes_journal), encoding="utf-8")
    print(f"migration §5.6 → journal-versions.md : SHA entrée v3.49.0 = {sha_entree[:16]}… (R4 byte-identité)")

# ── 1. Frontmatter : version + description condensée (lignage → journal) ─────
remplacer_ligne("version: 3.49.0", "version: 3.50.0")
remplacer_bloc(
    "description: >",
    "  résultats vérifiés des tâches parallèles aux checkpoints E11 et frontières de groupes)",
    """description: >
  Skill de planification de tâches pour assistant IA — 4 modes (M1-M4), 15 étapes (E1-E15),
  classification Type 1-4, tagging #token, scripts Python uniquement (N3),
  progressive disclosure R1 (résumés inline, intégraux en references/ à la demande),
  glossaire alias-eco inline $FACON/$FACON2 (§A — auto-contenu),
  déclencheurs verbatim « intègre dans le plan d'actions » (E13) et « met à jour » (re-génération $FACON2),
  mode step SANS AUCUNE validation du propriétaire (seul step-ok en demande, v3.45.0),
  chaîne correct-work(CIBLE) par étape terminée (v3.44.0) + règle FAIL-CLOSE §1.18 (v3.48.0),
  garde É1-INSTALL à TOUTE invocation (v3.49.0 — réinstallation INDISPENSABLES ADAPTÉS au plan via
  le PM INSTALL, fermeture MINIMALE, INSTALLE-POUR-PLAN + point d'entrée AMORÇABLE + SEEDS-FIRST),
  É1-PROMPT-GATEWAY avec by-pass « déjà-normalisé » (v3.50.0), routage É5-ROUTAGE (v3.47.0)
  + porte agents COMPLEXE >= 2/5 (§1.17), hook É5-DISCIPLINES (v3.49.0),
  P2-P8 économie tokens (v3.50.0 : --quiet, contingences grille, PM-INSTALL < 40 Kio,
  marqueur certification, installation-via-garde normative) — détails de lignage :
  references/journal-versions.md.""",
)

# ── 2. §A glossaire : condensé, définitions $FACON/$FACON2 verbatim conservées ─
remplacer_ligne(
    "> **Glossaire alias-eco inline (v3.37.0",
    "> **Glossaire alias-eco inline (v3.37.0 — directive propriétaire 2026-11-07 : lecture auto-contenue, sans dépendance alias-eco)** : **`$FACON` = « de façon cohérente, optimisée et fonctionnelle »** (adverbe modal : la manière d'exécuter) · **`$FACON2` = « (cohérent, optimisé et fonctionnel) »** (qualificatif : la propriété attendue du livrable). Source canonique : registre `@historique/@Alias/aliases.json` ; en cas d'écart, le présent glossaire fait foi pour la lecture du skill, le registre pour l'expansion des messages du propriétaire ; recalibrage à chaque montée de version (cascade KO-L004).",
)

# ── 3. §0 RAPPEL PERMANENT langue : condensé, cœur normatif conservé ──────────
remplacer_ligne(
    "**RAPPEL PERMANENT — LANGUE DU DIALOGUE",
    "**RAPPEL PERMANENT — LANGUE DU DIALOGUE (règle d'or n°6 durcie, v3.47.0 — directive propriétaire trace 1a2025ce4a6ed095, rappel à CHAQUE exécution AVANT tout autre)** : dialogue en FRANÇAIS exclusif — JAMAIS de chinois ni d'anglais, dès le PREMIER mot de tout message, TODO, fenêtre de tâches, résumé de continuation ou livrable ; toute dérive est CORRIGÉE IMMÉDIATEMENT dans le même message et journalisée au worklog ; artefacts techniques verbatim exceptés (code, CLI, identifiants d'API).",
)

# ── 4. §1.2 étapes : table → liste compacte (0 information perdue) ────────────
remplacer_bloc(
    "### §1.2 Les 15 étapes (E1-E15)",
    "> Détail complet de chaque étape : `references/etapes-detaillees.md`",
    """### §1.2 Les 15 étapes (E1-E15)

**M1 Planification** : E1 analyse de la demande · E2 inventaire des ressources · E3 classification du type de tâche (Type 1-4) · E4 estimation #token · E5 sélection des skills · E6 profilage ressource (NORMAL/ECO/VIEUX PC) · E7 création du plan · E8 validation du plan. **M2 Exécution** : E9 lancement de l'exécution · E14 finalisation. **M2/M3** : E10 suivi d'étape. **M3 Surveillance** : E11 checkpoint intermédiaire · E12 détection d'écart. **M4 Adaptation** : E13 ajustement. **M1/M4** : E15 bilan et auto-calibration.

> Détail complet de chaque étape : `references/etapes-detaillees.md`""",
)

# ── 5. §1.4 item 4 : condensé ──────────────────────────────────────────────────
remplacer_ligne(
    "4. **Parallélisation par défaut des tâches ET des commandes",
    "4. **Parallélisation par défaut des tâches ET des commandes sur preuve d'indépendance** (v3.24.0/v3.32.0 + émission v3.40.0 + sondage borné v3.41.0) — vagues indépendantes en PARALLÈLE : Graph Diamond (E9-E14), série = exception tracée ; émission : fan-out + `&`+`wait` ; dégradation 429 : `references/protocoles-detailles.md` (#4).",
)

# ── 6. §1.2bis : 4 lignes de table condensées ─────────────────────────────────
remplacer_ligne(
    "| **E7-DISP — Affichage obligatoire du plan** |",
    "| **E7-DISP — Affichage obligatoire du plan** | **E7/E8/E13 + ouverture d'étape (v3.36.0) + fenêtre native (v3.39.0)** | Plan écrit + answer key + verdict E8 (horodatages couplés) + worklog R5 `PLAN-AFFICHE` + bloc récapitulatif au chat — garde bloquante ; affichage REJOUABLE (v3.27.0) | `scripts/check_plan_protocol.py` |",
)
remplacer_ligne(
    "| **E5-POIDS — arbitre de poids de chargement** |",
    "| **E5-POIDS — arbitre de poids de chargement** | **E5** (v3.38.0) | `scripts/poids-chargement.py` (étude Task 70 R1) mesure le poids de chargement (Kio + #token) ; CRITIQUE (≥ 60 Kio) ou LOURD (≥ 30 Kio) → lecture ciblée : §0 + sommaire, sections dédiées ensuite, `references/` à la demande — JAMAIS de lecture intégrale par défaut | `scripts/poids-chargement.py` |",
)
remplacer_ligne(
    "| **R2-CACHE — cache de verdicts** |",
    "| **R2-CACHE — cache de verdicts** | **E9-E14** (v3.38.0) | Graders coûteux ré-exécutés à entrées inchangées via `scripts/cache-verdicts.py` (étude Task 70 R2) : verdict figé (rc + stdout + durée), re-jeu sans ré-appel, invalidation auto par état des cibles, `--force` — un verdict figé n'est JAMAIS une preuve en soi | `scripts/cache-verdicts.py` |",
)
remplacer_ligne(
    "| **É5-DISCIPLINES — orchestration des disciplines** |",
    "| **É5-DISCIPLINES — orchestration des disciplines** | **E5/E7** (v3.49.0) | `orchestration-disciplines/scripts/routage-disciplines.py --tache \"<n>\" --declencheur <m> --complexite <v>` → section « Orchestration des disciplines » du plan ; disciplines à déclenchement automatique (SHARED §7) | `skills/orchestration-disciplines/` |",
)

# ── 7. §1.2bis paragraphes E1-RES / E7-DISP : condensés ───────────────────────
remplacer_ligne(
    "**Hook E1-RES — ouverture de session",
    "**Hook E1-RES — ouverture de session (4 vérifications AVANT analyse)** : (1) lecture préalable B-11 (worklog/plan/arbitres) ; (2) collecte G-RES (`monitor.py` : OK/PRESSION/CRITIQUE, journalisé) ; (3) fraîcheur du plan (modifiée et valide → re-généré avant reprise) ; (4) garde post-coupure (règle d'or n°9 : piliers + integrity → rétablissement auto). **Reprise (v3.27.0)** : message pendant un plan en vol → worklog + fraîcheur + E13 + E8 + R5 + affichage ; état « en vol » dérivé du DISQUE (RC3).",
)
remplacer_ligne(
    "**Hook E7-DISP — affichage obligatoire (6 points",
    "**Hook E7-DISP — affichage obligatoire (garde bloquante)** : (1) plan écrit `download/` ; (2) answer key >= 1 décision ; (3) E8 aux horodatages COUPLÉS (toute écriture = re-validation) ; (4) worklog R5 + marqueur `PLAN-AFFICHE` ; (5) bloc récapitulatif AU chat — garde `check_plan_protocol.py` (P1-P5), affichage REJOUABLE ; ouverture d'étape (v3.36.0, tous modes) : PLAN-AFFICHE d'évolution au début de chaque groupe. **(6) Fenêtre native (v3.39.0 — directive 1a1b7fe1c7238e8d)** : fenêtre des étapes du plan via le mécanisme NATIF de l'agent dédié à ce rôle (Z.ai : `TodoWrite`/`TodoRead`), affichée au DÉBUT de l'exécution et MISE À JOUR à chaque FIN d'étape ; intégral : `references/protocoles-detailles.md` (point 6).",
)

# ── 8. §1.6 : table disciplines + mobilisation condensés ──────────────────────
remplacer_bloc(
    "### §1.6 Disciplines d'ingénierie de prompts (résumé",
    "- **Mobilisation** : tables E1-E8",
    """### §1.6 Disciplines d'ingénierie de prompts (résumé — tables intégrales : `references/disciplines-mobilisation.md`)

- **Socle SHARED d'abord** (context engineering — lecture bloc par bloc) · **loop engineering** (boucle E10-E13 + auto-calibration E15) · **graph engineering** (KB = graphe bidirectionnel versionné, matrice agent × skill) · **harness engineering** (profils + signaux ; hook E8 + contrôle par phase ; worklog) · **prompt-engineering** (méthode-mère gen-plan — SHARED §7 ; PEK v4.1) · **refactoring engineering** (n°55 — opérations préservant le comportement observable ; garde-fous refactor-guard) · **refactoring test** (outil n°55 — anti-auto-certification, verdict OK/PRESSION/CRITIQUE) · **agent engineering** (n°56 — cadrage/routage/outillage/veille des tâches d'agents).
- **Mobilisation** : tables E1-E8, n°54-55, E15, par déclencheur × modes — intégrales : `references/disciplines-mobilisation.md` ; socle commun (context/loop/graph/harness + PEK) à tout déclencheur §A. **Hook continu E9-E14** : G-RES aux checkpoints E11 et entre vagues ; PRESSION → ECO, CRITIQUE → série/PAUSE. **Orchestration (v3.49.0)** : décision de mobilisation + protocole d'évolution du plan (requêtes E13 règle d'or n°3 + re-injection MÉCANIQUE des résultats vérifiés des tâches parallèles aux checkpoints E11 et frontières de groupes — scan disque KO-L003) portées par `orchestration-disciplines` (hook É5-DISCIPLINES) — les tables demeurent la source unique R4.""",
)

# ── 9. KO-L011 : condensé ─────────────────────────────────────────────────────
remplacer_ligne(
    "- **KO-L011 — Assainissement SSE",
    "- **KO-L011 — Assainissement SSE avant JSON.parse** (v3.43.0) : signature `SyntaxError` + `data:` (trame Server-Sent Events soumise à JSON.parse) → **jamais de re-jeu à l'identique** (erreur déterministe de format) ; assainir AVANT parse — `scripts/adaptation-json-sse.py` (strip préfixes `data:`/`event:`/`id:`/`retry:`, filtre `[DONE]`/lignes vides, parse par payload, repli bloc `{…}`, rc 0/2) ; échec persistant → voie non-streaming/méthode alternée (**max 2 rounds** — SHARED §4.4) ; adaptation journalisée worklog (règle d'or n°1). Sœur runtime d'`adaptation-syntaxe.py`.",
)

# ── 10. §1.16 : É1-INSTALL (P8 + P3/P7) / É1-PROMPT-GATEWAY (P4) / É5-ROUTAGE ─
remplacer_ligne(
    "- **É1-INSTALL — garde avec PRÉEMPTION**",
    "- **É1-INSTALL — garde avec PRÉEMPTION** : à l'ouverture de session, AVANT E1 : `ensure-installed.py --check` (chemin canonique — shim racine → repli bootstrap canonique si `skills/gen-plan/` absent, PM-INSTALL §3.2-d). rc=0 → no-op ; rc≠0 → suspension + réinstallation des éléments INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE + skills routés É5-ROUTAGE — jamais l'arbre complet sauf directive, verdict INSTALLE-POUR-PLAN ; SEEDS-FIRST, PM-INSTALL §2bis) ; **v3.49.0** : garde à TOUTE invocation (chaque nouvelle requête) ; **v3.50.0** : `--quiet` (sortie rc + verdict seuls, ~30 tokens — JSON complet sans --quiet) et `--marqueur` (réponse « à jour ? » en une lecture quand les SHAs concordent — raccourci de garde, la preuve normative demeure la certification ×2, frontière R2-CACHE). **P8 (v3.50.0)** : toute demande d'installation de l'écosystème passe par la garde É1-INSTALL — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict de garde rc≠0. Idempotente ; SKILL.md d'entrées KB manquants → AUTO-RÉPARÉS depuis le miroir (INSTALLE-REPARÉ, rc=0) ; **alignement règle d'or n°9** : la voie COMPLÈTE (rétablissement 4 temps) demeure quand l'écosystème est ABSENT ou ENDOMMAGÉ, la fermeture MINIMALE s'applique quand les piliers sont sains — n°9 = règle SOURCE, É1-INSTALL = hook d'IMPLÉMENTATION (R4, une seule description du mécanisme ; intégral : `references/protocoles-detailles.md` + `references/regles-or.md`).",
)
remplacer_ligne(
    "- **É1-PROMPT-GATEWAY — pré-traitement de la demande",
    "- **É1-PROMPT-GATEWAY — pré-traitement de la demande (v3.46.0)** : après É1-INSTALL et AVANT l'analyse E1 : si le prompt du propriétaire n'a pas déjà été normalisé par le PROMPT-GATEWAY de agent-prompt-engineering (v1.2.0 — phases A-B systématiques, phases C-D conditionnelles au verdict COMPLEXE >= 2/5), l'agent l'invoque pour réécrire la demande ; la version normalisée alimente l'analyse E1 et l'answer key. **By-pass « déjà-normalisé » (v3.50.0)** : un prompt suivant déjà la grammaire §A (`gen-plan (<mode>) : \"{…}\"` — mode + bloc d'instructions) est journalisé « déjà-normalisé » et passe direct (phases C-D by-passées — même mécanisme que le passage court/simple) ; les demandes courtes/simples passent également direct (passage journalisé).",
)
remplacer_ligne(
    "- **É5-ROUTAGE — décision mécanique de routage",
    "- **É5-ROUTAGE — décision mécanique de routage skills + agents (v3.47.0, Task 114)** : à E5 et E7, exécuter `python3 skills/gen-plan/scripts/routage-skills-agents.py --tache \"<demande normalisée>\" --format json` : lecture des frontmatters INSTALLÉS (description + read_when — source unique R4, zéro lag KO-L004) → recommandation (skills scorés + verdict de complexité 5 critères) ; les skills alimentent la sélection E5 (croisement registre KB + arbitre poids-chargement) ; les AGENTS seulement si COMPLEXE (>= 2/5 — porte §1.17) ; sortie consignée download/routage-dernier.json ; idempotent, < 1 s.",
)

# ── 11. §1.17 : condensé (porte + matrice dynamique conservées) ───────────────
remplacer_bloc(
    "### §1.17 Décision d'agents — porte de complexité",
    "> La matrice des agents est DYNAMIQUE",
    """### §1.17 Décision d'agents — porte de complexité et matrice dynamique (v3.47.0, Task 114)

La délégation à un agent (sous-agent = contexte plein — coût #token élevé) est JUSTIFIÉE uniquement en cas COMPLEXE : verdict >= 2/5 critères du script de routage (multi_livrables, multi_domaines >= 3 skills, horizon_long, parallele, integration_externe). En dessous du seuil : skills directs, aucun agent (motif journalisé par le script — portegardes_agents). **Matrice DYNAMIQUE** (objectifs .agent lus à l'exécution — source unique R4, jamais de copie statique dans le corps) : le verdict COMPLEXE est la PORTE, le score du script est le MOTEUR, la décision finale reste à E5/E7 avec l'arbitre poids-chargement (budget #token). Recommandation par `routage-skills-agents.py` (cas justifiés : sous-tâches autonomes multi-phases d'un cas complexe).""",
)

# ── 12. §1.18 : en-tête + 4 puces condensés (règles normatives conservées) ────
remplacer_ligne(
    "### §1.18 Règle FAIL-CLOSE",
    "### §1.18 Règle FAIL-CLOSE — correction obligatoire des FAILS à la fermeture d'étape (v3.48.0 — règle créée v3.41.0 session web-f68de5ac, directive propriétaire 2026-11-08 trace 1a1bb8a4a78f2bfd, citation verbatim archivée @historique/worklog ; renumérotée §1.18 au port v3.48.0 — §1.17 pris par la porte de décision d'agents Task 114)",
)
remplacer_bloc(
    "- **Invariant (anti-report)**",
    "- **Portée** : tous les verdicts FAIL",
    """- **Invariant (anti-report)** : une étape `T<k>.<j>.<i>` (et tout groupe qui la contient) ne peut PAS passer `[TERMINÉ]` avec au moins un FAIL ouvert — y compris NON BLOQUANT (avertissements, réserves, PASS AVEC RÉSERVES) ; correction IMMÉDIATE avant la fermeture de l'étape, aucun report à une étape ultérieure, aucune liste « connu/non gênant ».
- **Journal obligatoire** : chaque FAIL journalisé append-only dans `<racine profil>/journal-fails.md` (horodatage ISO · Task ID · étape · arbitre émetteur · sévérité · verdict · correctif · horodatage de correction) ; entrée FERMÉE à la correction ; une étape ne se ferme que si TOUTES ses entrées sont fermées ; jamais écrasé ni élagué (R4/R5).
- **Boucle de correction** : FAIL → JOURNALISER → corriger → RE-VÉRIFIER par l'arbitre producteur du verdict (KO-L003 — même invariant, jamais ajuster la réalité) → JOURNALISER la correction → fermer ; 2 échecs consécutifs → escalade `[BLOQUÉ]` + diagnostic worklog — jamais de clôture avec FAIL ouvert.
- **Portée** : tous verdicts FAIL d'arbitres mécaniques (answer-key-checker, check_plan_protocol, correct-work, validators, QA de livrables, tests) et contrôles manuels équivalents ; sous-tâches incluses — un FAIL de sous-tâche est remonté et journalisé sous le Task ID parent.""",
)

# ── 13. §1.7 Z0-Z6 : table → liste compacte ───────────────────────────────────
remplacer_bloc(
    "### §1.7 Pipeline d'optimisation écosystème Z0-Z6",
    "| Z6 | Idempotence | R1-R6 (§1.8) |",
    """### §1.7 Pipeline d'optimisation écosystème Z0-Z6 (PM v3.11.0 §1.10)

**Z0** Inventaire (règle zéro SHARED §0) · **Z1** Normalisation (frontmatters complets SHARED §1.3) · **Z2** Optimisation par fichier (règles d'or, disciplines §1.6, dépendances, cohérence) · **Z3** Optimisation scripts Python (N3 ; arbitres) · **Z4** Vérifications croisées (SHARED §3.2 ; hooks correct-work) · **Z5** Journalisation (worklog SHARED §1.4) · **Z6** Idempotence (R1-R6 §1.8).""",
)

# ── 14. §2.2 arbre references/ : condensé (9 pointeurs résolus conservés) ─────
remplacer_bloc(
    "├── references/",
    "    └── trigger_evals.json            # 15 cas",
    """├── references/                       # 15 fichiers — intégraux à la demande (R1) :
│   # etapes-detaillees · grille-token (grille + contingences v3.50.0) · classification-types ·
│   # profils-ressource · guide-selection-agent-skill · prompt-engineering-kit (PEK v4.1) ·
│   # patterns-avances-qwen · answer-key-b12 · answer-key-template · graph-diamond-pattern ·
│   # observation-patterns · regles-or (règles d'or + KO intégrales) · disciplines-mobilisation ·
│   # protocoles-detailles · journal-versions (archive des entrées §5.6)
└── evals/
    ├── evals.json                    # 9 evals
    └── trigger_evals.json            # 15 cas""",
)

# ── 15. §2.3 auto-calibration : condensé ──────────────────────────────────────
remplacer_bloc(
    "### §2.3 Auto-calibration E15",
    "L'historique de calibration",
    """### §2.3 Auto-calibration E15

| Écart estimé vs réel | 0-20 % → aucune action · 20-35 % → ajustement grille (paramétrage fin) · > 35 % → recalibration complète |
|---|---|

L'historique de calibration""",
)

# ── 16. §2.4 signaux + filtrage : condensés ───────────────────────────────────
remplacer_bloc(
    "**Signaux de pression** (détectés à E2)",
    "**Filtrage #token par profil**",
    """**Signaux de pression** (détectés à E2) : espace disque < 5 Go (critique < 3 Go) ; 2+ timeouts consécutifs (critique 4+) ; budget tokens > 80 % (critique > 95 %). **1 signal** → ECO ; **2+ ou 1 critique** → VIEUX PC.

**Filtrage #token par profil**""",
)
remplacer_ligne(
    "**Filtrage #token par profil**",
    "**Filtrage #token par profil** : NORMAL = aucun filtre · ECO = exclut > 8000 #token · VIEUX PC = exclut > 5000 #token.",
)

# ── 17. §2.5 KB : condensé ────────────────────────────────────────────────────
remplacer_ligne(
    "Si activé : consultation de `{{KB_PATH}}`",
    "Si activé : consultation de `{{KB_PATH}}` — scan du registre pour identifier les skills pertinents (Protocole de Découverte SHARED §2.3), enrichissement à E15 ; bac à sable : registre minimal `skills/KNOWLEDGE.md`, extensible à chaque matérialisation.",
)

# ── 18. §3 Relations : table condensée 2 colonnes (source unique = dependencies + KB) ─
remplacer_bloc(
    "| Avec | Nature | Détails |",
    "| orchestration-disciplines | Hook É5-DISCIPLINES (v3.49.0) + protocole d'évolution",
    """| Avec | Nature (détails : frontmatter `dependencies` + registre KB — source unique R4) |
|------|--------|
| correct-work | Invocation E1 + hook E8 + contrôle par phase + correct-work(CIBLE) par étape terminée (v3.44.0) — >= v2.4.0 |
| clone-chat | Calibration + archivage E4/E15, optionnel — >= v2.0.0 |
| skills-inventory | Routage prioritaire de découverte (§1.16) + consultation E5 — >= v1.1.0 |
| skill-finder-cn | Fallback de découverte (§1.16) — contrôle audit-provenance AVANT adoption |
| prompt-engineering | Délégation (§1.6) — optimisation des prompts complexes |
| agent-prompt-engineering | Pré-traitement É1-PROMPT-GATEWAY (§1.16) + délégation — >= v1.2.0 |
| agents écosystème (.agent) | Délégation porte-gardée (§1.17) — matrice dynamique R4, COMPLEXE >= 2/5 |
| context-engineering · loop-engineering · graph-engineering · harness-engineering | Mobilisation (§1.6) — déclenchement automatique (SHARED §7) |
| spec-driven-development · memory-engineering · fleet-engineering | Détention orchestrée (SHARED §7, registre §8 du skill) |
| refactoring-engineering | Mobilisation n°55 (SHARED §7, PATTERN:GEN-PLAN-REFACTORING) — >= v1.0.1 |
| refactor-guard | Garde-fous de refactoring (lignée externe v1.7.0) — >= v1.7.0 |
| refactoring-test | Outil n°55 — détection/évaluation + blast radius — >= v1.0.1 |
| agent-engineering | Mobilisation n°56 (SHARED §7) — >= v1.0.0 |
| knowledge-observer | Invocation E15 (§1.2bis) — modes M3-M4 exigent un verdict correct-work |
| resource-monitor | Hook E1-RES + E6 + hook continu E9-E14 (v3.31.0) |
| answer-key | Arbitrage E7/E8 (§1.2bis) — answer-key-checker.py (16 checks) |
| knowledge.md | Enrichissement E15 (registre + calibration) |
| orchestration-disciplines | Hook É5-DISCIPLINES (v3.49.0) + protocole d'évolution — >= v1.0.0 |""",
)

# ── 19. §4 contingences : condensé + P5 ───────────────────────────────────────
remplacer_ligne(
    "- **Contingences (preuves : `references/grille-token.md`)**",
    "- **Contingences (preuves : `references/grille-token.md`)** : **profil frais local ×3-4** (v3.28.1) ; **appels API en masse ×2-3** (429/backoff — v3.28.1) ; **récupération externe bloquée ×3-4** (WAF/SPA — escalade, v3.28.2) ; **reprise de session (garde rc=0) : 300-800 #token** et **réinstallation dirigée (pipeline complet) : ≈ 50 000 #token** (v3.50.0 — E4 ne planifie JAMAIS de réinstallation sans verdict de garde rc≠0, P8) ; **Routage É5-ROUTAGE (v3.47.0)** : ~300 #token par plan — le catalogue des déclencheurs N'EST PAS incrusté (R4 + poids sous le seuil CRITIQUE).",
)

# ── 20. §5.1-§5.3 : condensés ─────────────────────────────────────────────────
remplacer_bloc(
    "### §5.1 Nommage",
    "Chaque étape du plan et chaque skill utilisé reçoit un tag",
    """### §5.1 Nommage

- Répertoires/fichiers : kebab-case (`gen-plan`, `etapes-detaillees.md`) · Versions : semver (`3.7.0`) · Tags : préfixe `#` (`#token 3500`) · Variables : double accolades (`{{SKILLS_ROOT}}`)

### §5.2 Python uniquement (N3)

Tous les scripts générés en Python — aucun script shell (bash, sh, powershell) ; portabilité cross-platform.

### §5.3 Tagging #token (N1)

Chaque étape et chaque skill reçoit un tag `#token` (coût estimé) ; grille auto-calibrée à E15.""",
)

# ── 21. §5.4 : condensé ───────────────────────────────────────────────────────
remplacer_bloc(
    "### §5.4 Hook correct-work par phase ET par étape",
    "**Mode NULL, granularité étape (v3.44.0)**",
    """### §5.4 Hook correct-work par phase ET par étape — mode NULL, granularité étape (v3.44.0)

Dès qu'une PHASE se termine : `correct-work(livrables de la phase, mode=CIBLE)` avant la phase suivante (PASS → suivante ; PASS AVEC RÉSERVES → réserves au worklog, exécution continue ; FAIL → pause, correction, re-vérification). Dès qu'une ÉTAPE se termine : même contrôle AVANT l'étape suivante — le statut `verified` de l'answer key est subordonné au verdict CIBLE (KO-L003). Le hook E8 reste la vérification finale.""",
)
remplacer_ligne(
    "**Complément FAIL-CLOSE (v3.48.0, §1.18)**",
    "**Complément FAIL-CLOSE (v3.48.0, §1.18)** : ce hook ne clôt jamais une étape portant un FAIL ouvert — même non bloquant — sans correction immédiate + entrée fermée dans `journal-fails.md`.",
)

# ── 22. §5.5 : condensé ───────────────────────────────────────────────────────
remplacer_ligne(
    "**Couche d'organisation transverse (v3.25.0",
    "**Couche d'organisation transverse (v3.25.0, tous modes depuis v3.36.0 — portes de confirmation EXCLUSIVES au mode step-ok, v3.45.0 : les modes step et NULL n'en demandent JAMAIS)** : **groupe `G<k>`** (unité de vérification — correct-work(groupe)) → **sous-groupes `SG<k>.<j>`** (lot cohérent 2-5 tâches) → **tâches `T<k>.<j>.<i>`** (unité élémentaire, tag #token). **Statuts dérivés de l'état vérifiable** (KO-L003) : `[À FAIRE]` · `[EN COURS]` · `[TERMINÉ]` · `[BLOQUÉ]` · `[REPORTÉ]` ; compteurs n/m. **Cadence** : début → fenêtre native complète (E7-DISP point 6) ; ouverture de groupe → PLAN-AFFICHE d'évolution puis tableau du groupe ; fin de tâche → ligne + compteurs ; fin de groupe → fenêtre mise à jour ; clôture → tableau final + verdict correct-work(groupe). **Orthogonal à l'exécution** (couche de LECTURE) ; Graph Diamond dès preuve d'indépendance (série = exception tracée) ; groupes plats normalisés à l'ouverture (R6/R2).",
)

# ── 23. §5.6 : nouvelle entrée courante v3.50.0 + résumé v3.49.0 (migrée R4) ──
remplacer_bloc(
    "### §5.6 Journal des versions (entrée courante",
    "- **v3.49.0 (2026-11-28",
    """### §5.6 Journal des versions (entrée courante — archive intégrale et mécanique de migration : `references/journal-versions.md`)

- **v3.50.0 (2026-12-05, web-543e5547 — validation propriétaire P2-P8 de l'analyse d'optimisation : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) »)** : **P2** SKILL.md ramené sous la limite §2.2 (< 30 Kio) — entrée v3.49.0 migrée R4 byte-identité vers `references/journal-versions.md` (1 ligne résumé ici), §1.16/§1.18 condensés (règles normatives conservées, citations verbatim déjà consignées @historique/worklog), frontmatter condensé (lignage → journal), fusions R6 complémentaires §0/§1.2/§1.2bis/§1.4/§1.6/§1.7/§1.17/§2.2/§2.3/§2.4/§2.5/§3/§4/§5.1-5.5 (0 section supprimée, verdicts d'arbitres inchangés) ; **P3** `ensure-installed.py --check --quiet` (rc + verdict seuls, ~30 tokens — JSON complet sans --quiet, addition pure) ; **P4** É1-PROMPT-GATEWAY by-pass « déjà-normalisé » (prompt conforme grammaire §A → phases C-D by-passées, passage journalisé) ; **P5** grille-token contingences explicites (reprise garde rc=0 : 300-800 / réinstallation dirigée : ≈ 50 000) ; **P6** PM-INSTALL v1.11.0 < 40 Kio (fusion doublons §0/§1, fast-path P1 en tête, lignage → §7, invariant CORPUS_ATTENDU recalibré KO-L003) ; **P7** marqueur de session `scripts/verdict-installation.json` (écrit par la certification, lu par la garde `--marqueur` en ~30 tokens quand les SHAs concordent — raccourci, preuve = certification ×2) ; **P8** normative SHARED §1.2/§3.2 + PM-INSTALL + §1.16 : toute installation passe par la garde É1-INSTALL, le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0. MINOR (additions + refactoring documentaire R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement + KB + PM v3.49.0 archivé @historique + pin ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2.
- **v3.49.0 (résumé — entrée intégrale migrée R4 : `references/journal-versions.md`)** : É1-INSTALL garde à TOUTE invocation + point d'entrée AMORÇABLE (shim → repli bootstrap, PM-INSTALL §3.2-d) + réinstallation des éléments INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE, INSTALLE-POUR-PLAN) + SEEDS-FIRST ; hook É5-DISCIPLINES (orchestration-disciplines v1.0.0) ; MINOR additions pures.""",
)

# ── Verrou final : ABANDON si un ancrage a divergé (méthode B1) ───────────────
if abandons:
    print("ABANDON SANS ÉCRITURE — substitutions verrouillées violées :")
    for a in abandons:
        print("  -", a)
    sys.exit(2)

nouveau_texte = "\n".join(lignes)
SKILL.write_text(nouveau_texte, encoding="utf-8")
taille_apres = len(nouveau_texte.encode("utf-8"))
print(f"SKILL.md : {taille_avant} → {taille_apres} octets (limite 30 720 ; cible < 30 Kio)")
titres = [l for l in nouveau_texte.split("\n") if l.startswith("## ")]
print(f"sections ## conservées : {len(titres)}")
for t in titres:
    print("  ", t)
sys.exit(0 if taille_apres <= 30720 else 1)
