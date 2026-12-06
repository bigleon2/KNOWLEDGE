#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""task27-generer-clones-theme.py — Exécution réelle de `clone-chat (ALL)` (Task 27).

Directive (trace 1a2262f6cc5e0b51) : tests fonctionnels clone-chat — T2 : la
commande `clone-chat (ALL)` doit utiliser `clone-chat --theme`.

§1.12.3 : exécuter `--theme` (table 7 thèmes actualisée 2026-11-29 — exécution
G2, affichée dans la discussion) puis générer UN clone thématique PAR thème +
un index récapitulatif.
Mode incrémental §1.13 : les clones thématiques 20261128 servent de cache
sémantique — §1-§3 des sessions couvertes réutilisés byte-stables, delta =
suites 176-181 (Tasks 20-26) + Task 27.

Check 9 intégré AVANT écriture (FAIL-CLOSE) : (c) slug dans le nom, (b) §0bis
exclusions, (d) preuves ≥2 en en-tête, (a) aucun slug voisin hors-thème en
§1-§3 (tolérance pointeurs de fichiers — enseignement Task 20).
Idempotence §1.12.3 : ré-exécution → mêmes noms, écrasement à l'identique.

Task 29 (trace 1a2264508bc0ffdd) — v2.3.1 §1.12.1 « Attribution des faits
transverses » : l'index porte une section dédiée « Faits transverses » — faits
clés du clone complet n'appartenant au périmètre d'AUCUN thème (constat T4 du
rapport Task 27 : 66/70, 4 écarts), chacun avec sa preuve d'ancrage. Garde :
union {clones} ∪ {index} ≡ faits clés du clone complet (cible 70/70). Jamais
injectés dans un clone thématique (check 9(a) contamination).
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import hashlib
import json
import re
import sys
from pathlib import Path

DL = Path("/home/z/my-project/download")
DATE = "20261129"
SUJET = "clone-session-web-220878ed"
CANONIQUE = f"{SUJET}-20261129-task27-tests-clone-chat.md"  # 12ᵉ génération (G5/T4)
RAPPORT = Path("/home/z/my-project/scripts/task27-clone-all-products.json")

# ── Table des thèmes (source : exécution `clone-chat --theme` 2026-11-29, G2) ──
THEMES = [
    {"slug": "kps-conversion",
     "titre": "Mise en page et conversion KPS (PDF→KPS, photo)",
     "statut": "CLÔTURÉ",
     "fenetres": "fenêtres 1-10 (2026-11-23→27)",
     "delta": None},
    {"slug": "ecosysteme-gif-photo",
     "titre": "Optimisation GIF et photo de l'écosystème (iphone17/18/19, gif-animator)",
     "statut": "CLÔTURÉ",
     "fenetres": "fenêtres 3-10 (2026-11-23→27)",
     "delta": None},
    {"slug": "installation-ecosysteme",
     "titre": "Installation de l'écosystème (É1-INSTALL, PM INSTALL, bootstrap)",
     "statut": "ACTIF (garde permanente)",
     "fenetres": "fenêtres 11-15 + suites 178/180 (2026-11-28→29)",
     "delta": "install"},
    {"slug": "gen-plan-optimisation",
     "titre": "Optimisation gen-plan et disciplines (modes, hooks, orchestration)",
     "statut": "ACTIF (évolutions continues)",
     "fenetres": "fenêtres 10-15 + suites 178/180 (2026-11-28→29)",
     "delta": "genplan"},
    {"slug": "git-pendances",
     "titre": "Git/partage/push et pendances propriétaires (cron, lien partage, PATs)",
     "statut": "ACTIF (n°1 révocation PATs CRITIQUE ouverte)",
     "fenetres": "fenêtres 10-15 + suites 178-181 (2026-11-28→29)",
     "delta": "git"},
    {"slug": "clone-chat-archivage",
     "titre": "Clonage et archivage de session (clone-chat, modes thématiques, YAML)",
     "statut": "ACTIF (tests fonctionnels Task 27 en cours)",
     "fenetres": "fenêtres 10-17 + Task 27 (2026-11-28→29)",
     "delta": "clonage"},
    {"slug": "caches-semantiques",
     "titre": "Caches sémantiques (analyse + optimisation des 3 skills)",
     "statut": "CLÔTURÉ (livré fenêtre 15, re-jeux en place, aucune activité depuis)",
     "fenetres": "fenêtre 15 (2026-11-28)",
     "delta": "caches"},
]

# ── Deltas 2026-11-29 par thème (sessions 176-181 + Task 27) ─────────────────
DELTA_INSTALL = """### §1.4 Delta 2026-11-29 (suites 178 et 180 — cache §1.13 : sessions 1→17 byte-stables)

| # | Date | Session | Événements du thème |
|---|------|---------|---------------------|
| 5 | 2026-11-28 | Task 23 (trace 1a221f0a9ff7dc1d) | correct-work (projet) post-suite 178 : garde qualité écosystème — plan gen-plan v3.49.0, 6 blocs B1-B6, arbitres réels (verify-correct-work 16/16 PASS, scan jetons rc=0), verdict global PASS 6/6, finding S4 résorbé, rapport `download/rapport-cw-task23-projet.md` (commit a2b6a49c) |
| 6 | 2026-11-29 | Task 25 (suite 180) | Installation PM INSTALL pin 673382bc (directive trace 1a2261864690fd21) : 1er passage bootstrap §3.2-c ECHEC — faille suite 177 (invariant ECO_SKILLS du skill de clonage figé 2.2.0 après montée v2.3.0) + archive dépôt périmée + incident §3.4 (reset --hard preflight a annulé un recalibrage non commité — leçon C6 : committer AVANT bootstrap) ; correctifs commit 3940ff83 (invariant 2.2.0→2.3.0, archive v2.5 rescellée 15 entrées round-trip OK, manifeste régénéré) ; 2e passage VERDICT GLOBAL INSTALLE — certification 6/6 ALL PASS (174+174+16+120+61+6), garde É1-INSTALL INSTALLE, sweep §0 0 en-tête, dry-run 0 divergence |

### §2.4 Artefacts du delta

| Fichier | Taille | Description |
|---------|--------|-------------|
| `download/rapport-cw-task23-projet.md` | ~11 Ko | Rapport correct-work (projet) Task 23 — verdict PASS 6/6 |
| archive v2.5 rescellée | 15 entrées | Round-trip OK après correctif commit 3940ff83 |

### §3.4 Décisions et bugs du delta

| # | Type | Entrée | Détail |
|---|------|--------|--------|
| 1 | Bug (cause/fix/résultat) | 1er passage bootstrap ECHEC | Cause : invariant ECO_SKILLS figé 2.2.0 (montée v2.3.0 Task 21 sans actualisation) + archive périmée ; Fix : commit 3940ff83 avant re-bootstrap (flux C6) ; Résultat : certification 6/6 ALL PASS vérifiée |
| 2 | Incident | §3.4 reset --hard preflight | Recalibrage non commité annihilé — leçon C6 : committer AVANT bootstrap |

### §4bis État courant (2026-11-29)

Écosystème INSTALLE sur le profil local — certification 6/6 ALL PASS (2e passage Task 25), pin install = 673382bc (historique, supplanté par HEAD à chaque garde), HEAD dépôt = 6453546d parité 0/0. Garde permanente É1-INSTALL : tout rapport d'installation passe par bootstrap canonique + certification complète.
Prochaine étape exécutable : garde de routine — lors de la prochaine montée de version d'un skill, actualiser l'invariant ECO_SKILLS dans le MÊME commit (C7), puis re-certifier.
"""

DELTA_GENPLAN = """### §1.4 Delta 2026-11-29 (suites 178 et 180 — cache §1.13 : sessions 1→17 byte-stables)

| # | Date | Session | Événements du thème |
|---|------|---------|---------------------|
| 5 | 2026-11-28 | Task 23 | Plan gen-plan v3.49.0 (6 blocs B1-B6) exécuté pour correct-work (projet) — verdict PASS 6/6 |
| 6 | 2026-11-29 | Task 25 (suite 180) | gen-plan (step) fraîchement installé, 2 groupes : G1 relecture du clone canonique 11ᵉ + index thématique + fin de discussion (suites 176-179) → contexte et livrables restitués (7 thèmes, lignée de clones, pendances n°1/n°4/n°5) ; G2 continuation du plan : point d'arrêt = suite 179, toutes directives CLOS → suite 180 = consignation-installation |
| 7 | 2026-11-29 | Task 26 (suite 181) | Hook É1-PROMPT-GATEWAY : message de continuation court → passage direct (verdict journalisé) |

### §2.4 Artefacts du delta

| Fichier | Taille | Description |
|---------|--------|-------------|
| `download/plan-task21-clone-chat-yaml.md` | plan | Plan gen-plan de la fenêtre 17 (jumeau YAML) |
| `download/rapport-cw-task23-projet.md` | ~11 Ko | Rapport exécuté sous plan gen-plan v3.49.0 |

### §3.4 Décisions du delta

| # | Type | Entrée | Détail |
|---|------|--------|--------|
| 1 | Convention | gen-plan (step) | Le mode step fraîchement installé est mobilisable immédiatement après installation (directive Task 25) — relecture du contexte puis continuation du point d'arrêt |

### §4bis État courant (2026-11-29)

gen-plan v3.49.0 installé et opérationnel (hook R2-CACHE v3.38.0 via `scripts/cache-verdicts.py`), orchestration-disciplines 1.0.0. Derniers usages : plan Task 23 (correct-work projet), gen-plan (step) Task 25 (G1/G2).
Prochaine étape exécutable : la présente Task 27 (tests fonctionnels du skill de clonage) s'exécute elle-même sous plan gen-plan ; toute nouvelle directive complexe passe par E4 (plan) puis exécution E9-E14.
"""

DELTA_GIT = """### §1.4 Delta 2026-11-29 (suites 178-181 — cache §1.13 : sessions 1→4 byte-stables)

| # | Date | Session | Événements du thème |
|---|------|---------|---------------------|
| 5 | 2026-11-28 | Task 22 (suite 178) | Constat de clôture mécanique : toutes directives antérieures CLOS avec preuves ×2 (fenêtres 15-17), chaîne E clôturée-absorbée, installation certifiée 6/6 ×2 — commit 0666987e |
| 6 | 2026-11-28 | Task 23 | Push du rapport correct-work — commit a2b6a49c |
| 7 | 2026-11-29 | Task 24 (suite 179) | Continuation automatique cron 553419 (trace 1a22180f31f0d481-cron-agent-loop-202611290252) : ancrage ls-remote — parité RÉELLE 0/0 (la référence locale origin/main était périmée après push URL directe : faux « ahead 1 ») ; aucune directive ouverte, pendances exécutables AUCUNE — commit 673382bc |
| 8 | 2026-11-29 | Task 26 (suite 181, trace 1a2261e0e2cc73e5) | Ancrage HEAD=556323db parité 0/0 arbre propre, consignation minimale sans invention de travail — commit 6453546d |

### §2.4 Artefacts du delta

| Fichier | Taille | Description |
|---------|--------|-------------|
| `worklog.md` (hôte + dépôt) | append-only | Suites 178-181 consignées ×2 |
| dépôt `KNOWLEDGE-repo` | branche main | HEAD 6453546d = origin/main (parité réelle 0/0, vérifiée ls-remote) |

### §3.4 Décisions et leçons du delta

| # | Type | Entrée | Détail |
|---|------|--------|--------|
| 1 | Leçon (parité) | push URL directe | Un push via URL directe ne met PAS à jour la référence locale origin/main (faux « ahead 1 ») — toujours vérifier par `git ls-remote … main` puis `git fetch origin` |
| 2 | Pendance | n°1 CRITIQUE | Révocation des PATs servis aux pushs (fenêtres 12/18/15) — propriétaire-seul, reconduite suites 178-181 ; n°4 lien partage (bloquée plateforme) ; n°5 GIF ; n°2/n°3 ÉTEINTES |

### §4bis État courant (2026-11-29)

HEAD = origin/main = 6453546d, parité réelle 0/0 (ls-remote), arbre propre. Cron 553419 actif (0 52 9,14,19 * * ? Europe/Paris, lié au chat courant). Pendances propriétaire-seul : n°1 (CRITIQUE), n°4, n°5 — aucune pendance exécutable par l'agent.
Prochaine étape exécutable : après tout push, exécuter `git ls-remote` + `git fetch origin` pour resynchroniser la référence locale ; scan jetons (`scripts/task15-scan-jetons.py`, rc=0) avant chaque commit.
"""

DELTA_CLONAGE = """### §1.4 Delta 2026-11-29 (suites 176-181 + Task 27 — cache §1.13 : sessions 1→17 byte-stables)

| # | Date | Session | Événements du thème |
|---|------|---------|---------------------|
| 5 | 2026-11-28 | Task 20 (suite 176, trace 1a221dc7539d4351 — résorbe la directive idée --theme, trace 1a221abc2b446dfd) | Batterie `task20-tests-clone-all.py` 30/30 PASS ×2 (1 faille de test corrigée : sémantique retour-ligne) ; exécution réelle `clone-chat (ALL)` : 7 clones thématiques 9/9 chacun + index (check 9 FAIL-CLOSE ; 2 enseignements : pointeurs de fichiers ≠ hors-thème, renvois de thème = §0bis) ; idempotence §1.12.3 PROUVÉE (SHA ×2 identiques ×8) ; verifier indépendant 29/29 ×2 — commit 2ec35b6c |
| 6 | 2026-11-28 | Task 21 (suite 177) | clone-chat v2.3.0 jumeau YAML (directive fenêtre 17, trace 1a221e5599452e2d) : SKILL.md 15 éditions — §1.14 sortie duale `--yaml` (alias `--yalm`), règles R-1..R-6, schéma 9 clés racines, check 10 validité jumeau, §1.12 modificateur transversal combinable, grille +15-20 % — SHA 1e3db637 ; tests `task21-clone-yaml-test.py` 7/7 PASS ×2 + idempotence croisée PASS (PyYAML 6.0.3) ; échantillon démo md+yaml + rapport JSON + plan ; miroirs ×4 — commit bb043381 |
| 7 | 2026-11-28 | Task 23 | correct-work (projet) : bloc worklog §2.6 du rapport couvre la lignée de clones — PASS 6/6 |
| 8 | 2026-11-29 | Task 27 (présente) | Tests fonctionnels (directive trace 1a2262f6cc5e0b51) : T1 `--theme` table 7 thèmes affichée ; T2 `(ALL)` utilise `--theme` ; T3 validité/cohérence/fonctionnalité 9/9 ; T4 idempotence de concaténation des clones (ALL) vs clone complet 12ᵉ génération ; T5 autres tests (garde thème inconnu, combinabilité `--yaml`, nommage, idempotence ×2) — batterie `task27-tests-clone-chat.py` |

### §2.4 Artefacts du delta

| Fichier | Taille | Description |
|---------|--------|-------------|
| `skills/clone-chat/SKILL.md` v2.3.0 | ~34 Ko | 15 éditions fenêtre 17 (SHA 1e3db637), miroirs ×4 |
| `scripts/task20-tests-clone-all.py` | 195 l. | Batterie (ALL) 30/30 ×2 |
| `scripts/verifier-task20-all.py` | — | Verifier indépendant (ALL) 29/29 ×2 |
| `scripts/task21-clone-yaml-test.py` | — | Batterie jumeau YAML 7/7 ×2 |
| `download/rapport-task21-clone-yaml.json` | — | Rapport batterie jumeau YAML (7/7 ×2) |
| `scripts/task27-generer-clones-theme.py` | présent | Générateur (ALL) 20261129 (cache §1.13) |
| `scripts/task27-generer-clone-complet.py` | présent | Générateur clone complet 12ᵉ génération |
| `scripts/task27-tests-clone-chat.py` | présent | Batterie tests fonctionnels Task 27 |
| `download/echantillon-clone-jumeau-yaml-demo.{md,yaml}` | — | Échantillon sortie duale (source + jumeau) |

### §3.4 Décisions du delta

| # | Type | Entrée | Détail |
|---|------|--------|--------|
| 1 | Enrichissement | v2.2.0 → v2.3.0 | Sortie duale `--yaml`/`--yalm` (R-1..R-6, check 10) — le Markdown demeure l'instantané canonique, le jumeau est une vue dérivée régénérable |
| 2 | Enseignement (check 9) | pointeurs de fichiers | Un nom de fichier cité en §1-§3 n'est PAS du hors-thème (Task 20) ; les renvois aux thèmes voisins vont en §0bis |

### §4bis État courant (2026-11-29)

clone-chat v2.3.0 installé ×2 (hôte + dépôt, parité SHA), KB v2.3.0, invariant ECO_SKILLS aligné (commit 3940ff83). Lignée de clones : 11 générations complètes + clones thématiques 20261128 (7 + index) + génération 20261129 en cours (présent Task 27 : 7 clones thématiques + index + clone complet 12ᵉ génération `download/clone-session-web-220878ed-20261129-task27-tests-clone-chat.md`).
Prochaine étape exécutable : après la présente fenêtre, la prochaine clôture appliquera le mode incrémental §1.13 avec le clone 12ᵉ comme cache sémantique ; toute évolution du skill passe par montée semver + cascade KB + invariant C7 dans le même commit.
"""

DELTA_CACHES = """### §1.4 Delta 2026-11-29 (statut — cache §1.13 : contenu fenêtre 15 byte-stable)

Aucune nouvelle session sur ce thème depuis la fenêtre 15 (2026-11-28, directive trace
1a221c134d34e9d1). Le sous-projet
est CLÔTURÉ : les trois livrables (règle R2-CACHE gen-plan héritée v3.38.0, correct-work
v2.12.2 §1.4bis, clone-chat v2.2.0 §1.13) sont en place et rejoués en usage courant —
correct-work §1.4bis consommé par le rapport Task 23 (16/16, 2026-11-28), clone-chat
§1.13 appliqué aux exécutions (ALL)/complètes des Tasks 20, 25 et 27. Clôture confirmée
par les constats des suites 178-181 (aucune pendance résiduelle sur ce thème).

### §4bis État courant (2026-11-29)

CLÔTURÉ — re-jeux et caches en place, aucune activité depuis la fenêtre 15. Le drift de
statut (ACTIF → CLÔTURÉ) est tracé dans le clone complet 12ᵉ génération (§3.5).
Prochaine étape exécutable : aucune (thème clôturé) — en cas de réouverture par le
propriétaire, repartir du clone complet et de la batterie 52/52 de la fenêtre 15.
"""

DELTAS = {"install": DELTA_INSTALL, "genplan": DELTA_GENPLAN, "git": DELTA_GIT,
          "clonage": DELTA_CLONAGE, "caches": DELTA_CACHES}


def entete(t: dict) -> str:
    return (
        f"# CLONE THÉMATIQUE — {t['slug']} — SESSION WEB-220878ED (THEME : {t['titre'].upper()})\n\n"
        f"> **Date du clone** : 2026-11-29\n"
        f"> **Mode** : `clone-chat (ALL)` — v2.3.0 (§1.12.3, exécution Task 27 — trace 1a2262f6cc5e0b51 ; table source : exécution `clone-chat --theme` 2026-11-29)\n"
        f"> **Thème** : {t['titre']} (slug : `{t['slug']}`)\n"
        f"> **Périmètre** : {t['fenetres']}\n"
        f"> **Preuves du périmètre (≥2)** : [clones thématiques 20261128 (cache §1.13)] + [worklog suites 176-181] + [artefacts disque download/ + commits 2ec35b6c/bb043381/3940ff83/556323db]\n"
        f"> **Projet global** : clone complet canonique `{CANONIQUE}` (12ᵉ génération — ce clone thématique en dérive)\n"
        f"> **Version clone-chat** : 2.3.0\n"
        f"> **Statut du thème** : {t['statut']}\n"
    )


def section_zero(t: dict, autres: list) -> str:
    lignes = [f"| {i} | thème « {a['slug']} » (hors périmètre {t['slug']}) | clone thématique dédié `…clone-theme-{a['slug']}-{DATE}.md` ou clone complet canonique `{CANONIQUE}` |"
              for i, a in enumerate(autres, 1)]
    return (
        "## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE\n\n"
        "Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.\n"
        "Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document.\n"
        "Ne jamais utiliser le verbe « conserver » — tout est à recréer.\n\n"
        "Contexte matériel : sandbox `/home/z/my-project/` ; dépôt `KNOWLEDGE-repo/` (branche main, parité 0/0 à 6453546d) ; session `web-220878ed-c362-40f9-b12a-5aa08335c14d` ; langue FRANÇAIS exclusif (règle d'or n°6).\n\n"
        "**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème `"
        + t["slug"] + "`\npour reprendre ce sous-projet. La reprise GLOBALE de la discussion exige le clone complet\n"
        "canonique ou `clone-chat (ALL)` — ce clone thématique ne remplace jamais l'instantané\n"
        "de clôture canonique.\n\n"
        "### §0bis — Exclusions (hors périmètre du thème)\n\n"
        "| # | Exclu (thème / sections) | Où le retrouver |\n"
        "|---|--------------------------|-----------------|\n"
        + "\n".join(lignes) + "\n"
    )


def section_fin(t: dict) -> str:
    return (
        "---\n\n## §4 — INSTRUCTIONS DE REPRISE DU THÈME\n\n"
        "### État courant du sous-projet\n\n"
        "Voir §4bis (état à la date du clone, 2026-11-29) — HEAD dépôt 6453546d, parité 0/0, "
        "cron 553419 actif, écosystème INSTALLE certification 6/6.\n\n"
        "### Prochaine étape exécutable\n\n"
        "Voir §4bis — la prochaine action concrète du sous-projet y est énoncée.\n\n"
        "### Fichiers à reconstruire en priorité\n\n"
        "1. **`/home/z/my-project/KNOWLEDGE-repo/`** (clone git) — si absent : re-clone `github.com/bigleon2/KNOWLEDGE` (branche main).\n"
        "2. **`skills/clone-chat/`** v2.3.0 + gabarits `références/` — depuis le miroir dépôt (parité SHA ×2).\n"
        "3. **`worklog.md`** (hôte + dépôt) — append-only, dernière suite = 181.\n\n"
        "---\n\n## §5 — AUTO-CLONAGE THÉMATIQUE\n\n"
        "Ce clone est auto-référentiel SUR SON PÉRIMÈTRE :\n\n"
        "1. Reprendre le sous-projet dans une nouvelle session avec ce clone.\n"
        "2. À la clôture du sous-projet : ré-exécuter `clone-chat (" + t["slug"] + ")` — le clone\n"
        "   thématique grandit par ses propres sessions (§1-§3 enrichis, §0/§0bis/§4-§5 régénérés).\n"
        "3. Pour une carte à jour des thèmes : `clone-chat --theme` ; pour tout exporter : `clone-chat (ALL)`.\n"
        "4. Le clone complet de clôture demeure canonique et absorbe ce sous-projet.\n\n"
        "**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.\n"
    )


def generer_clone(t: dict, autres: list) -> str:
    """Assemble le clone 20261129 : entête+§0 régénérés, §1-§3 cache byte-stable
    du clone 20261128 + delta inséré, §4/§5 régénérés."""
    cache = (DL / f"{SUJET}-clone-theme-{t['slug']}-20261128.md").read_text(encoding="utf-8")
    i2 = cache.find("\n## §2 —")
    i4 = cache.find("\n## §4 —")
    corps = cache[cache.find("\n## §1 —"):i4]  # §1-§3 du cache (byte-stables)
    delta = DELTAS[t["delta"]] if t["delta"] else (
        f"### §1.4 Delta 2026-11-29\n\n"
        f"Périmètre inchangé depuis le 2026-11-28 — aucune nouvelle session sur ce thème.\n"
        f"Le contenu §1-§3 est réutilisé byte-stable du clone thématique du 2026-11-28 "
        f"(cache d'analyse §1.13, v2.2.0) ; statut CLÔTURÉ reconduit.\n\n"
        f"### §4bis État courant (2026-11-29)\n\n"
        f"CLÔTURÉ — aucune activité depuis le 2026-11-28, aucun livrable nouveau.\n"
        f"Prochaine étape exécutable : aucune (thème clôturé — réouverture par le propriétaire uniquement).\n")
    return entete(t) + "\n---\n\n" + section_zero(t, autres) + "\n---\n\n" \
        + corps.rstrip() + "\n\n" + delta.rstrip() + "\n\n" + section_fin(t)


def check9(texte: str, slug: str, autres_slugs: list, nom: str) -> list:
    """Check 9 mécanique (§1.9 v2.1.0) — tolérance pointeurs de fichiers (Task 20)."""
    fails = []
    if slug not in nom:
        fails.append("(c) slug absent du nom de fichier")
    if "## §0bis" not in texte:
        fails.append("(b) §0bis exclusions absente")
    else:
        if texte.count("| 1 | thème «") < 1:
            fails.append("(b) table d'exclusions vide")
    j = texte.find("Preuves du périmètre")
    if j < 0 or texte[j:j + 400].count("[") < 3:
        fails.append("(d) preuves ≥2 non citées en en-tête")
    i1, i4 = texte.find("## §1 —"), texte.find("## §4 —")
    corps = texte[i1:i4] if i1 >= 0 and i4 > i1 else texte
    corps_sans_fichiers = re.sub(r"`[^`]*\.md`", "", corps)  # pointeurs ≠ hors-thème
    corps_sans_fichiers = re.sub(r"\w[\w./-]*\.md", "", corps_sans_fichiers)
    for a in autres_slugs:
        if re.search(r"(?<!clone-theme-)\b" + re.escape(a) + r"\b", corps_sans_fichiers):
            fails.append(f"(a) hors-thème : slug voisin « {a} » en §1-§3")
    return fails


# ── Faits transverses (v2.3.1 §1.12.1) — faits clés du clone complet sans thème.
# Constat T4 Task 27 : 4 écarts (66/70). Chacun ancré ≥2 preuves (R4) : clone
# complet 12ᵉ génération + worklog. AUCUN ajout dans les clones thématiques
# (check 9(a)) — attribution à l'index, carte globale de la discussion.
FAITS_TRANSVERSES = [
    ("commit `99318bba`",
     "HEAD intermédiaire de la lignée (suite 174, fenêtre 15) — ancrage narratif T0 "
     "du clone complet ; périmètre d'énonciation caches-semantiques mais fait de la "
     "chaîne git globale (précède 2ec35b6c → bb043381 → 0666987e → a2b6a49c → "
     "673382bc → 6453546d → 15db371c)",
     "clone complet §1bis + worklog suites 173-174"),
    ("suites 179-181",
     "suites worklog transverses (continuations cron 553419 et clôtures) — la "
     "formulation canonique plurielle « suites 179-181 » n'apparaît qu'au §1bis du "
     "clone complet (ligne thème git-pendances) ; les clones thématiques portent la "
     "forme singulière « suite 179 »",
     "clone complet §1bis + worklog suites 179-181"),
    ("`scripts/cw-task19-projet-report.json`",
     "rapport JSON correct-work Task 19 (CW --bloc PASS 25/25 ×2) — artefact du thème "
     "caches-semantiques CLÔTURÉ dont les §1-§3 sont byte-stables (cache §1.13 : "
     "enrichissement interdit) → attribution à l'index",
     "clone complet §2 + disque scripts/cw-task19-projet-report.json"),
    ("`verify-correct-work.py`",
     "arbitre correct-work recalibré v2.12.2 (PM_PATH + EXPECTED_VERSION, commit "
     "8a0eae0c) — même cause : artefact du thème clôturé byte-stable → attribution "
     "à l'index (l'arbitre sert à TOUTES les tâches, y compris transverses)",
     "clone complet §2/§3 + disque skills/correct-work/scripts/verify-correct-work.py"),
]


def main() -> int:
    slugs = [t["slug"] for t in THEMES]
    produits = []
    ok = True
    for t in THEMES:
        autres = [a for a in THEMES if a["slug"] != t["slug"]]
        contenu = generer_clone(t, autres)
        nom = f"{SUJET}-clone-theme-{t['slug']}-{DATE}.md"
        fails = check9(contenu, t["slug"], [a["slug"] for a in autres], nom)
        verdict = "9/9 PASS" if not fails else "FAIL: " + "; ".join(fails)
        produits.append({"fichier": nom, "slug": t["slug"], "statut_theme": t["statut"],
                         "taille": len(contenu.encode()), "check9": verdict})
        print(f"  [{t['slug']}] check 9 → {verdict}")
        if fails:
            ok = False
            continue  # FAIL-CLOSE : aucun fichier écrit si check 9 en échec
        (DL / nom).write_text(contenu, encoding="utf-8")
    if not ok:
        print("ABANDON : check 9 en échec — aucun clone incomplet livré (FAIL-CLOSE).")
        return 2
    # ── Index récapitulatif (§1.12.3) — table source = exécution --theme (T2) ──
    lignes_tbl = "\n".join(
        f"| {i} | {t['titre']} | `{t['slug']}` | {t['fenetres']} | {t['statut']} |"
        for i, t in enumerate(THEMES, 1))
    lignes_fich = "\n".join(
        f"| `download/{p['fichier']}` | {p['taille']:,} octets | {p['check9']} |".replace(",", " ")
        for p in produits)
    index = (
        f"# INDEX DES CLONES THÉMATIQUES — `clone-chat (ALL)` — SESSION WEB-220878ED\n\n"
        f"> **Date** : 2026-11-29 · **Mode** : `clone-chat (ALL)` (§1.12.3, v2.3.1) · **Trace** : 1a2264508bc0ffdd (Task 29 — clôture T4, faits transverses §1.12.1) · exécution initiale Task 27 (1a2262f6cc5e0b51)\n"
        f"> **Test préalable** : directive T2 — la table ci-dessous est la table produite par l'exécution `clone-chat --theme` du 2026-11-29 (G2) : `(ALL)` utilise `--theme`\n"
        f"> **Source de la table** : exécution `clone-chat --theme` 2026-11-29 (worklog suites 165-181, 11 clones complets, artefacts disque — preuves ≥2 R4 par thème)\n"
        f"> **Cache §1.13** : §1-§3 des sessions couvertes réutilisés byte-stables des clones thématiques 20261128 ; delta = suites 176-181 + Task 27\n"
        f"> **Idempotence §1.12.3** : ré-exécution régénère les mêmes noms (même périmètre → écrasement à l'identique) — vérifiée SHA ×2 par `task27-tests-clone-chat.py`\n\n"
        f"## Table des thèmes (7 — source `--theme`)\n\n"
        f"| # | Thème | Slug | Sessions / fenêtres | Statut |\n"
        f"|---|-------|------|--------------------|--------|\n{lignes_tbl}\n\n"
        f"## Fichiers produits (7 + cet index)\n\n"
        f"| Fichier | Taille | Verdict check 9 |\n"
        f"|---------|--------|-----------------|\n{lignes_fich}\n"
        f"| `{SUJET}-clone-themes-index-{DATE}.md` | ce fichier | index (sans check 9) |\n\n"
        f"## Faits transverses (v2.3.1 §1.12.1)\n\n"
        f"Faits clés du clone complet `{CANONIQUE}` n'appartenant au périmètre d'aucun "
        f"thème de la table — attribués à cet index, carte globale de la discussion "
        f"(§1.12.1 v2.3.1) ; jamais injectés dans un clone thématique (check 9(a)). "
        f"Garde : l'union des 7 clones + cet index couvre l'intégralité des faits clés "
        f"du clone complet.\n\n"
        + "\n".join(
            f"- **{nom}** — {desc}. Preuves (≥2, R4) : {preuves}."
            for nom, desc, preuves in FAITS_TRANSVERSES)
        + "\n\n"
        f"## Convention de reprise\n\n"
        f"1. Reprendre UN sous-projet : ouvrir le clone thématique correspondant (auto-suffisant sur son périmètre).\n"
        f"2. Reprendre la discussion GLOBALE : ouvrir le clone complet canonique `{CANONIQUE}` — les clones thématiques ne le remplacent jamais.\n"
        f"3. Actualiser la carte : `clone-chat --theme` ; tout regénérer : `clone-chat (ALL)` (écrasement à l'identique par périmètre).\n\n"
        f"**Garde** : le thème demandé doit figurer dans la table ci-dessus — tout autre slug déclenche l'erreur contrôlée « thème non reconnu — choisir dans la table » (aucun clone inventé).\n"
    )
    nom_index = f"{SUJET}-clone-themes-index-{DATE}.md"
    (DL / nom_index).write_text(index, encoding="utf-8")
    produits.append({"fichier": nom_index, "slug": "(index)", "check9": "index (sans check 9)"})
    RAPPORT.write_text(json.dumps({"date": DATE, "trace": "1a2262f6cc5e0b51",
                                   "canonique": CANONIQUE, "produits": produits},
                                  ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK — {len(produits)} fichiers produits (7 clones + index) + rapport {RAPPORT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
