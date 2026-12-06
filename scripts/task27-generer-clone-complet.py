#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""task27-generer-clone-complet.py — Clone complet de clôture, 12ᵉ génération (Task 27).

Exécution du mode complet `clone-chat` sur l'état de la discussion au 2026-11-29
(suites 165-181 + Task 27 en cours), pour le test T4 (idempotence de concaténation
des clones (ALL) vs clone complet — même discussion, même date).

Mode incrémental §1.13 : le clone 11ᵉ génération (task19-caches-semantiques-cloture,
2026-11-28) sert de cache sémantique — sessions 1→19 réutilisées byte-stables,
delta re-analysé = Tasks 20-27 (suites 176-181 + présente).
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import sys
from pathlib import Path

DL = Path("/home/z/my-project/download")
SUJET = "clone-session-web-220878ed"
CACHE = DL / f"{SUJET}-20261128-task19-caches-semantiques-cloture.md"
SORTIE = DL / f"{SUJET}-20261129-task27-tests-clone-chat.md"

DELTA_SESSIONS = """| 20 | 2026-11-28 | Task 20 (suite 176) | Tests + exécution `clone-chat (ALL)` : batterie 30/30 ×2, 7 clones thématiques 9/9 + index, idempotence SHA ×2 ×8 (commit 2ec35b6c) |
| 21 | 2026-11-28 | Task 21 (suite 177) | clone-chat v2.3.0 jumeau YAML (`--yaml`/`--yalm`, R-1..R-6, check 10) — tests 7/7 ×2, échantillon démo, miroirs ×4 (commit bb043381) |
| 22 | 2026-11-28 | Task 22 (suite 178) | Constat de clôture mécanique : toutes directives CLOS ×2, chaîne E clôturée-absorbée (commit 0666987e) |
| 23 | 2026-11-28 | Task 23 | correct-work (projet) post-suite 178 : 6 blocs B1-B6, arbitres réels 16/16 + scan rc=0, verdict PASS 6/6, rapport download/rapport-cw-task23-projet.md (commit a2b6a49c) |
| 24 | 2026-11-29 | Task 24 (suite 179) | Continuation cron 553419 : ancrage ls-remote parité réelle 0/0 (origin/main locale resynchronisée), aucune pendance exécutable (commit 673382bc) |
| 25 | 2026-11-29 | Task 25 (suite 180) | Directive installation (trace 1a2261864690fd21) : PM INSTALL pin 673382bc — 1er bootstrap ECHEC (invariant figé 2.2.0 + archive périmée + incident reset --hard, leçon C6) → correctifs 3940ff83 → 2e passage INSTALLE 6/6 ; gen-plan (step) G1/G2 (commits 3940ff83, 556323db) |
| 26 | 2026-11-29 | Task 26 (suite 181) | Message « continue » : ancrage HEAD=556323db parité 0/0, consignation minimale, aucune directive ouverte (commit 6453546d) |
| 27 | 2026-11-29 | **Task 27 (présente)** | Tests fonctionnels clone-chat (trace 1a2262f6cc5e0b51) : T1 `--theme` table affichée ; T2 `(ALL)` ; T3 9/9 ×7 ; T4 concaténation vs présent clone ; T5 gardes — batterie task27-tests-clone-chat.py |
"""

DELTA_DETAIL = """### §1.3bis Détail du delta (Tasks 20-27 — sessions 1→19 byte-stables du clone 11ᵉ)

**Task 20 (suite 176, trace 1a221dc7539d4351)** — directive « test clone-chat (ALL) puis
exécute » : batterie `task20-tests-clone-all.py` 30/30 PASS ×2 (1 faille de test corrigée :
sémantique retour-ligne — leçon suite 174) ; exécution réelle : 7 clones thématiques 9/9 +
index (check 9 FAIL-CLOSE ; enseignements : pointeurs de fichiers ≠ hors-thème, renvois de
thème = §0bis) ; idempotence §1.12.3 PROUVÉE (SHA ×2 identiques ×8) ; verifier indépendant
`verifier-task20-all.py` 29/29 ×2. Commit 2ec35b6c.

**Task 21 (suite 177, trace 1a221e5599452e2d)** — clone-chat v2.3.0 : sortie duale
`--yaml` (alias `--yalm`, formulation propriétaire interprétée YAML) ; SKILL.md 15 éditions
(§1.14, règles R-1..R-6 — non-canonique, provenance, combinabilité, idempotence,
sérialisation, validation ; schéma 9 clés racines ; check 10) SHA 1e3db637 ; tests
`task21-clone-yaml-test.py` 7/7 PASS ×2 + idempotence croisée PASS (PyYAML 6.0.3) ;
échantillon `echantillon-clone-jumeau-yaml-demo.{md,yaml}` + rapport JSON + plan ;
miroirs ×4. Commit bb043381.

**Task 22 (suite 178, message « continue »)** — constat de clôture mécanique : toutes
directives CLOS avec preuves ×2 (fenêtre 15 = Task 19, fenêtre 16 = Task 20 — directive
1a221abc2b446dfd résorbée, fenêtre 17 = Task 21) ; chaîne E clôturée-absorbée
(installation certifiée 6/6 ×2) ; scan jetons rc=0 ; cron 553419 actif ; lignée clones
10ᵉ-11ᵉ intacte. Commit 0666987e.

**Task 23 (trace 1a221f0a9ff7dc1d)** — correct-work (projet) --bloc : plan gen-plan
v3.49.0, 6 blocs B1-B6, arbitres réels (verify-correct-work 16/16 PASS, scan jetons PASS
rc=0), verdict global PASS 6/6 ; finding S4 (résumé de compression obsolète — fenêtre 15
déclarée non entamée alors qu'exécutée) résorbé par ré-ancrage KO-L003. Rapport
`download/rapport-cw-task23-projet.md`. Commit a2b6a49c.

**Task 24 (suite 179, cron 553419)** — continuation automatique : ancrage ls-remote —
parité RÉELLE 0/0 (leçon : un push via URL directe ne met pas à jour origin/main locale —
faux « ahead 1 », toujours `git ls-remote` puis `git fetch origin`) ; aucune directive
ouverte, pendances exécutables AUCUNE. Commit 673382bc.

**Task 25 (suite 180, trace 1a2261864690fd21)** — installation PM INSTALL pin 673382bc :
PREMIER passage bootstrap §3.2-c ECHEC (faille suite 177 : invariant ECO_SKILLS du skill
de clonage figé 2.2.0 après montée v2.3.0 ; archive dépôt périmée ; incident §3.4 — reset
--hard preflight a annulé un recalibrage non commité, leçon C6 committer AVANT bootstrap) ;
correctifs commit 3940ff83 (invariant 2.2.0→2.3.0, archive v2.5 rescellée 15 entrées
round-trip OK, manifeste régénéré) ; SECOND passage VERDICT GLOBAL INSTALLE —
certification 6/6 ALL PASS (174+174+16+120+61+6). gen-plan (step) 2 groupes : G1
relecture clone 11ᵉ + index + suites 176-179 ; G2 continuation — point d'arrêt suite 179.
Commits 3940ff83, 556323db.

**Task 26 (suite 181, trace 1a2261e0e2cc73e5)** — message « continue » : ancrage
HEAD=556323db parité 0/0, directive Task 25 CLOS, aucune directive ouverte, consignation
minimale sans invention de travail. Commit 6453546d.

**Task 27 (présente, trace 1a2262f6cc5e0b51)** — tests fonctionnels clone-chat v2.3.0 :
T1 `--theme` (table 7 thèmes affichée — drift de statut caches-semantiques ACTIF→CLÔTURÉ) ;
T2 `clone-chat (ALL)` utilise `--theme` (7 clones + index 20261129, cache §1.13) ; T3
validité/cohérence/fonctionnalité (check 9 ×7, auto-suffisance périmétrique, faits
spécifiques préservés) ; T4 idempotence de concaténation {union clones (ALL)} ↔ présent
clone complet (comparaison bidirectionnelle des faits clés) ; T5 autres tests (garde thème
inconnu, combinabilité `--yaml`, nommage déterministe, idempotence ×2). Batterie
`task27-tests-clone-chat.py` + rapport.
"""

DELTA_S1BIS = """## §1bis — TABLE DES THÈMES DE LA DISCUSSION (mode `--theme`, actualisée 2026-11-29 — exécution Task 27)

Analyse de l'intégralité de la session (fenêtres 1→17, worklog suites 165-181, 11 clones antérieurs, artefacts disque). Règle de preuve ≥2 respectée pour chaque thème :

| # | Thème | Slug | Sessions / fenêtres | Artefacts associés | Preuves (≥2) | Statut |
|---|-------|------|--------------------|--------------------|--------------|--------|
| 1 | Mise en page et conversion KPS (PDF→KPS, photo) | `kps-conversion` | fenêtres 1-10 (2026-11-23→27) | skills conversion, clones 1ᵉʳ/2ᵉ/5ᵉ, rapports cw-task10 | clones 1ᵉʳ-5ᵉ + suites 165-167 | CLÔTURÉ |
| 2 | Optimisation GIF et photo de l'écosystème | `ecosysteme-gif-photo` | fenêtres 3-10 (2026-11-23→27) | skills iphone17/18/19, gif-animator(+pro), clones 3ᵉ/4ᵉ | clones 3ᵉ-4ᵉ + skills installés | CLÔTURÉ |
| 3 | Installation de l'écosystème | `installation-ecosysteme` | fenêtres 11-15 + suites 178/180 | PM INSTALL ×4, bootstrap, certification 6/6 ×3, rapport-cw-task23 | suite 180 + commits 3940ff83/556323db | ACTIF (garde permanente) |
| 4 | Optimisation gen-plan et disciplines | `gen-plan-optimisation` | fenêtres 10-15 + suites 178/180 | gen-plan v3.49.0, cache-verdicts.py, plans task21/23 | clones 7ᵉ-8ᵉ + suite 180 G1/G2 | ACTIF (évolutions continues) |
| 5 | Git/partage/push et pendances | `git-pendances` | fenêtres 10-15 + suites 178-181 | commits 711c39c7→6453546d, cron 553419, scans rc=0 | suites 179-181 + job 553419 actif | ACTIF (n°1 révocation PATs CRITIQUE ouverte) |
| 6 | Clonage et archivage de session | `clone-chat-archivage` | fenêtres 10-17 + Task 27 | clone-chat v2.3.0, lignée 11ᵉ→12ᵉ, jumeau YAML, tests task20/21/27 | clones 6ᵉ-11ᵉ + KB v2.3.0 + commits 2ec35b6c/bb043381 | ACTIF (tests fonctionnels Task 27 en cours) |
| 7 | Caches sémantiques | `caches-semantiques` | fenêtre 15 (2026-11-28) | R2-CACHE, correct-work §1.4bis, clone-chat §1.13, harnais 52/52 | trace 1a221c134d34e9d1 + commits 334c059a | CLÔTURÉ (livré fenêtre 15, re-jeux en place, aucune activité depuis) |

**Convention de reprise** : pour reprendre un seul sous-projet : `clone-chat (<slug>)` ; carte à jour : `clone-chat --theme` ; tout exporter : `clone-chat (ALL)`.
"""

DELTA_DRIFTS = """| 8 | ENRICHISSEMENT | clone-chat v2.2.0 sans sortie duale | v2.3.0 jumeau YAML `--yaml`/`--yalm` (§1.14, R-1..R-6, check 10) | 21 | suite 177 | directive fenêtre 17 (trace 1a221e5599452e2d) |
| 9 | CORRECTION (constat) | certification installation 6/6 ×2 considérée définitive (chaîne E clôturée) | faille résiduelle détectée : invariant ECO_SKILLS figé → résorbée commit 3940ff83, re-certification 6/6 | 25 | suite 180 | directive installation pin 673382bc |
| 10 | CORRECTION (statut thème) | `caches-semantiques` ACTIF (livré fenêtre 15) | CLÔTURÉ (re-jeux en place, aucune activité depuis) | 27 | Task 27 / exécution `--theme` | exécution `--theme` 2026-11-29 |
| 11 | ENRICHISSEMENT (leçon parité) | vérification parité via origin/main locale | `git ls-remote` systématique après push (référence locale non mise à jour par push URL directe) | 24 | suite 179 | continuation cron 553419 |
"""

DELTA_S2 = """### §2.1bis Skills modifiés (delta Tasks 20-27)

#### clone-chat v2.2.0 → v2.3.0 (MINOR — Task 21)

- **§1.14 Jumeau YAML** : sortie duale `--yaml` (alias `--yalm`) — règles R-1..R-6
  (non-canonique, provenance SHA-256, combinabilité aux modes thématiques, idempotence
  bytes, sérialisation, check 10), schéma 9 clés racines (meta, rule_zero, chronologie,
  artefacts, decisions, drifts, instructions, autoclone, chain) ; modificateur transversal
  combinable (§1.12) ; grille +15-20 %. SHA SKILL.md 1e3db637, miroirs ×4, KB v2.3.0,
  invariant ECO_SKILLS aligné commit 3940ff83 (leçon C7).

### §2.2bis Scripts créés (delta Tasks 20-27)

| Script | Rôle | Verdict |
|--------|------|---------|
| `scripts/task20-tests-clone-all.py` | Batterie mode (ALL) | 30/30 PASS ×2 |
| `scripts/task20-generer-clones-theme.py` | Générateur (ALL) 20261128 | 8 fichiers, 9/9 ×7 |
| `scripts/verifier-task20-all.py` | Verifier indépendant | 29/29 PASS ×2 |
| `scripts/task21-clone-yaml-test.py` | Batterie jumeau YAML | 7/7 PASS ×2 + idempotence croisée |
| `scripts/task27-generer-clones-theme.py` | Générateur (ALL) 20261129 (cache §1.13) | 8 fichiers, 9/9 ×7 ×2 |
| `scripts/task27-generer-clone-complet.py` | Clone complet 12ᵉ génération | présent script |
| `scripts/task27-tests-clone-chat.py` | Batterie tests fonctionnels T1-T5 | rapport JSON |

### §2.3bis Artefacts produits (delta Tasks 20-27)

| Fichier | Description |
|---------|-------------|
| `download/clone-session-web-220878ed-clone-theme-<slug>-20261128.md` ×7 + index | Clones thématiques fenêtre 16 (9/9 ×7) |
| `download/echantillon-clone-jumeau-yaml-demo.{md,yaml}` | Échantillon sortie duale v2.3.0 |
| `download/rapport-task21-clone-yaml.json` | Rapport batterie YAML 7/7 ×2 |
| `download/rapport-cw-task23-projet.md` | Rapport correct-work (projet) PASS 6/6 |
| `download/clone-session-web-220878ed-clone-theme-<slug>-20261129.md` ×7 + index | Clones thématiques Task 27 (9/9 ×7) |
| `download/clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` | Présent clone (12ᵉ génération) |
"""

DELTA_S3 = r"""### §3.1bis Décisions (delta Tasks 20-27)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 9 | Sortie duale YAML (v2.3.0) | Directive fenêtre 17 « YALM » interprétée YAML | Jumeau `.yaml` dérivé, non canonique, idempotent — Markdown demeure l'instantané canonique |
| 10 | Leçon C6 renforcée | Incident §3.4 Task 25 (reset --hard preflight) | Commit local IMMÉDIAT avant tout bootstrap |
| 11 | Parité par ls-remote | Faux « ahead 1 » après push URL directe | `git ls-remote` + `git fetch origin` systématiques |

### §3.2bis Bugs corrigés (delta Tasks 20-27)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 6 | Batterie Task 20 : 1 échec | Sémantique retour-ligne (leçon suite 174) | Normalisation `\s+`→` ` avant comparaison | 30/30 ×2 |
| 7 | 1er bootstrap Task 25 ECHEC | Invariant ECO_SKILLS figé 2.2.0 (montée v2.3.0 non cascadée) + archive périmée | Commit 3940ff83 (invariant + archive v2.5 rescellée + manifeste) | INSTALLE 6/6 ALL PASS |
"""


def main() -> int:
    cache = CACHE.read_text(encoding="utf-8")

    # 1. Entête : régénérée (12ᵉ génération, v2.3.0)
    entete = (
        "# CLONE DE DISCUSSION — TASK 27 : TESTS FONCTIONNELS CLONE-CHAT — SESSION WEB-220878ED (12ᵉ GÉNÉRATION)\n\n"
        "> **Date du clone** : 2026-11-29\n"
        "> **Source** : Discussion entre le propriétaire (Leon, bigleon2) et l'assistant (Z.ai, GLM)\n"
        "> **Sessions couvertes** : session web-220878ed — suites 165-181 (fenêtres 1→17) + Task 27, lignée de 11 clones complets antérieurs (2026-11-23 → 2026-11-28)\n"
        "> **Version clone-chat** : 2.3.0 (modes thématiques + cache d'analyse + jumeau YAML) — clôture produite SOUS v2.3.0, mode incrémental §1.13 (clone 11ᵉ = cache sémantique, delta = Tasks 20-27)\n"
        "> **Trace directive courante** : 1a2262f6cc5e0b51\n"
    )

    # 2. §0 : réutilisé du cache, contexte matériel actualisé
    i0 = cache.find("## §0 —")
    i1 = cache.find("\n### §1.0")
    s0 = cache[i0:i1]
    s0 = s0.replace("80 skills", "80+ skills")

    # 3. §1.0 : chaîne de clonage allongée (11ᵉ → 12ᵉ)
    i10 = cache.find("### §1.0")
    i11 = cache.find("### §1.1")
    s10 = cache[i10:i11]
    s10 = s10.replace("(11ᵉ génération)", "(12ᵉ génération)")
    s10 = s10.replace("La lignée de clones cumule 10 documents avant le présent clone :",
                      "La lignée de clones cumule 11 documents avant le présent clone :")
    s10 = s10.replace(
        "10. `download/clone-session-web-220878ed-20261128-task19-caches-semantiques.md` (10ᵉ — instantané d'entrée fenêtre 15, AVANT l'implémentation ; sert de cache sémantique §1.13 au présent clone)",
        "10. `download/clone-session-web-220878ed-20261128-task19-caches-semantiques.md` (10ᵉ — instantané d'entrée fenêtre 15, AVANT l'implémentation)\n"
        "11. `download/clone-session-web-220878ed-20261128-task19-caches-semantiques-cloture.md` (11ᵉ — clôture fenêtre 15 ; sert de cache sémantique §1.13 au présent clone)")
    s10 = s10.replace(
        "suites **165-168** (fenêtres antérieures, Tasks 5-12), **169** (Task 13), **170** (Task 14),\n**171** (Task 15), **172** (Task 16), **173** (Task 17), **174** (Task 18) et\n**175** (Task 19, présente — CLÔTURÉE).",
        "suites **165-175** (fenêtres 1→15, Tasks 5-19 — sessions 1→19 réutilisées byte-stables\ndu clone 11ᵉ), **176** (Task 20), **177** (Task 21), **178** (Task 22), push Task 23,\n**179** (Task 24), **180** (Task 25), **181** (Task 26) et **Task 27** (présente).")

    # 4. §1.1 résumé : delta ajouté après le résumé du cache
    i1_1 = cache.find("### §1.1")
    i1_2 = cache.find("### §1.2")
    s11 = cache[i1_1:i1_2]
    s11 = s11.replace("La fenêtre 15", "Jusqu'à la fenêtre 15 (cache §1.13), la fenêtre 15", 1)
    s11 += ("\n\n**Delta Tasks 20-27 (re-analysé fraîchement)** : tests + exécution du mode "
            "`(ALL)` (Task 20, 30/30 ×2, 7 clones 9/9 + index) ; montée v2.3.0 jumeau YAML "
            "(Task 21, tests 7/7 ×2) ; constat de clôture (Task 22) ; correct-work projet "
            "PASS 6/6 (Task 23) ; continuation cron avec leçon de parité ls-remote (Task 24) ; "
            "ré-installation PM INSTALL pin 673382bc — 1er passage ECHEC (invariant figé, "
            "incident reset --hard) → correctifs 3940ff83 → INSTALLE 6/6, puis gen-plan (step) "
            "G1/G2 (Task 25) ; consignation minimale (Task 26) ; présente Task 27 = tests "
            "fonctionnels clone-chat (T1-T5) avec table `--theme` actualisée (drift : "
            "caches-semantiques → CLÔTURÉ).\n")

    # 5. §1.2 : table des sessions — lignes delta ajoutées (slice borné à §1.3)
    i12 = cache.find("### §1.2")
    i13 = cache.find("### §1.3")
    i1bis = cache.find("## §1bis")
    s12 = cache[i12:i13]
    marqueur = "| 19 | 2026-11-28 | **Task 19 (15ᵉ fenêtre, suite 175 — présente, CLÔTURÉE)**"
    k = s12.find(marqueur)
    fin_ligne = s12.find("\n", k)
    s12 = s12[:fin_ligne + 1] + DELTA_SESSIONS + s12[fin_ligne + 1:]
    s12 = s12.replace("— présente, CLÔTURÉE)**", "— CLÔTURÉE)**")

    # 6. §1.3 du cache conservé byte-stable + delta inséré après (avant §1bis)
    s13 = cache[cache.find("### §1.3"):i1bis]

    # 7. §1bis : remplacée par la table actualisée 2026-11-29
    i2 = cache.find("\n## §2 —")
    # §2-§3 du cache conservées byte-stables ; deltas insérés CHACUN dans sa section :
    # DELTA_S2 en fin de §2 (avant le titre §3), DELTA_S3 en fin de §3 (avant §3.5)
    i35 = cache.find("### §3.5")
    i3 = cache.find("## §3 —")
    i4 = cache.find("## §4 —")
    s2 = cache[i2 + 1:i3]                      # §2 byte-stable
    s3 = cache[i3:i35]                          # §3 byte-stable (hors §3.5)
    s35 = cache[i35:i4]                         # §3.5 byte-stable
    # drifts delta : insérés en fin de table §3.5, AVANT le séparateur final
    s35 = s35.rstrip()
    if s35.endswith("---"):
        s35 = s35[:s35.rfind("---")].rstrip()
    s35 = s35 + "\n" + DELTA_DRIFTS.rstrip() + "\n"
    s2 = s2.rstrip() + "\n\n" + DELTA_S2 + "\n"
    s3 = s3.rstrip() + "\n\n" + DELTA_S3 + "\n"

    # 8. §4/§5 : régénérées
    s45 = (
        "---\n\n## §4 — INSTRUCTIONS D'UTILISATION\n\n"
        "### Comment utiliser ce clone\n\n"
        "1. Ouvrir une nouvelle session avec un assistant IA (le cron 553419 peut aussi relancer automatiquement la continuation).\n"
        "2. Coller le contenu de ce fichier (ou pointer le fichier dans `download/`).\n"
        "3. Dire : « Exécute le clone de discussion » — ou, pour un seul sous-projet : « clone-chat (<slug>) » avec un slug de §1bis.\n"
        "4. L'assistant recrée le contexte et poursuit le travail.\n\n"
        "### Ce que l'assistant doit faire en premier\n\n"
        "1. Lire §0 (règle zéro) puis §1bis (table des thèmes) — identifier le sous-projet demandé ou l'état global.\n"
        "2. Vérifier l'état disque : `git -C /home/z/my-project/KNOWLEDGE-repo rev-parse HEAD` et parité par `git ls-remote` (attendu HEAD = 6453546d ou descendant, parité 0/0) ; worklog dernière suite ×2.\n"
        "3. Rejouer les garanties : bootstrap ×2 (INSTALLE, ALL PASS 6/6) ; batterie Task 27 (`python3 scripts/task27-tests-clone-chat.py`, attendu PASS intégral ×2).\n"
        "4. Appliquer les conventions §3.3 (C6 flux git, C7 cascade d'invariants même commit, C8 cache d'analyse) et poursuivre le sous-projet ACTIF demandé.\n\n"
        "### Fichiers à reconstruire en priorité\n\n"
        "1. **`/home/z/my-project/KNOWLEDGE-repo/`** (clone git) — si absent : re-clone `github.com/bigleon2/KNOWLEDGE` (branche main) avec jeton propriétaire masqué.\n"
        "2. **Skills** : `skills/clone-chat/SKILL.md` (v2.3.0) + `références/` — depuis le miroir dépôt (parité SHA ×2).\n"
        "3. **Scripts Task 27** : `scripts/task27-generer-clones-theme.py` · `scripts/task27-generer-clone-complet.py` · `scripts/task27-tests-clone-chat.py`.\n"
        "4. **worklog.md** (hôte + dépôt) — append-only, suite suivante = 182.\n\n"
        "---\n\n## §5 — AUTO-CLONAGE\n\n"
        "Ce clone est auto-référentiel. À la fin de la nouvelle session :\n\n"
        "1. Exécuter `clone-chat` (clone complet de clôture) — mode incrémental §1.13 : le présent clone (12ᵉ) servira de cache sémantique (réutilisation byte-stable des sessions 1→27, delta = nouvelles suites).\n"
        "2. Si le travail a porté sur UN sous-projet : `clone-chat (<slug>)` produit un clone thématique 9/9 (check 9).\n"
        "3. `clone-chat --theme` pour la carte à jour ; `clone-chat (ALL)` pour l'export complet par thème + index ; `--yaml` pour le jumeau machine (non canonique).\n"
        "4. Le présent clone (12ᵉ) sera remplacé par le 13ᵉ à la prochaine clôture ; le mécanisme « grandit sans perdre l'historique » est inchangé.\n\n"
        "**Validation du présent clone** : 8 checks standards + cohérence thématique (§1bis : 7 thèmes, preuves ≥2, slugs kebab-case) — vérifiés par `scripts/task27-tests-clone-chat.py`.\n"
    )

    sortie = (entete + "\n---\n\n" + s0.rstrip() + "\n\n" + s10.rstrip() + "\n\n"
              + s11.rstrip() + "\n\n" + s12.rstrip() + "\n\n" + s13.rstrip() + "\n\n"
              + DELTA_DETAIL.rstrip() + "\n\n" + DELTA_S1BIS.rstrip() + "\n\n"
              + s2.rstrip() + "\n\n" + s3.rstrip() + "\n\n" + s35.rstrip() + "\n\n" + s45)
    SORTIE.write_text(sortie, encoding="utf-8")
    print(f"OK — clone complet 12ᵉ génération : {SORTIE.name} ({len(sortie.encode()):,} octets, {sortie.count(chr(10))+1} lignes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
