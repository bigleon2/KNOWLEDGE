# Consignation — suite 217 : ronde de vérification de clôture file D-C-A-B-E + correctif F5

**Date** : 2026-12-12 — **Session** : web-220878ed — **Chat** : 11059801
**Directive propriétaire** (gen-plan, trace `1a268710cde3ea59`) : « effectue de façon cohérente et optimisée les taches en file d'attente (D, C, A, B, E) »
**Tête de base** : `2e82cbf9` (origin/main = main local, parité 0 à l'ouverture)

## 1. État de la file à l'ouverture

Les 5 directives sont TOUTES CLOSURES suites 209-216 (Tasks 46 à 53) : la présente ronde exécute une **vérification mécanique de clôture** directive par directive (ouverture canonique + arbitres fresh + rejeu des harnais vivants + inspection des livrables).

## 2. Vérifications de clôture

| Directive | Trace | Livrable vérifié | Verdict |
| --- | --- | --- | --- |
| **A** — tests $FACON/$FACON2 PM-INSTALL + PERSONA | `1a26607db96d3735` | harnais `scripts/task46-tests-pm-install-persona.py` rejeu à HEAD | **17/17 PASS ×2** |
| **C** — 3 références « prochaine montée mécanique » PM-INSTALL | `1a266174098631f1` | corpus `skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` v1.10.11 — 3 références re-pointées `scripts/_archive/task23-install-minimale.py` (lignes 107/109/140) + §7 v1.10.11 + §A.3 recalé | **CONFORME** |
| **D** — correct-work (projet) --bloc | `1a2681d400e2ec0d` | re-scan task101 + harnais `scripts/task50-cw-bloc.py` | **régression détectée → corrigée (F5) → PASS 21/21 ×2** (voir §3) |
| **B** — clone-chat (ALL) + thèmes + actions | `1a265fb3bc4aeaed` | 4 clones thématiques delta (git-pendances, gen-plan-optimisation, installation-ecosysteme, clone-chat-archivage — 20261212) + index `clone-session-web-220878ed-clone-themes-index-20261212.md` + clone 17ᵉ génération 33,9 Ko — tous poussés commit `2e82cbf9` | **CONFORME** |
| **E** — gen-plan tests adversaires des correctifs D | `1a2683a22bfa1b81` | harnais `scripts/task52-tests-post-cw-bloc.py` rejeu post-F5 | **20/20 PASS ×2** |

Arbitres fresh à l'ouverture : verify-correct-work **16/16** ; scan-jetons **rc=0, 0 jeton réel** (3 868 fichiers, 22 faux positifs structurels) ; check-ecosysteme-integrity **120/120 PASS 0 FAIL**.

Note C : la copie `scripts/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` (v1.4.0, anciens chemins) est une **archive R4 jamais éditée** — le scanner l'adjudique `ARCHIVE_R4` par conception ; le fichier canonique est celui du corpus.

## 3. Régression détectée et corrigée — F5

**Symptôme** : au rejeu de D, le harnais CW --bloc tombe à **FAIL 19/21 (B2 4/6)** — les deux re-scans task101 attendus « 0 différés correctables » retournent `RESIDUS_OPEN` avec 1 item ouvert.

**Cause racine** : l'entrée worklog suite 216, ajoutée APRÈS le scan de clôture de la Task 53, cite le nom du clone thématique « **git-pendances** » (ligne 483) — le marqueur `\bpendances\b` se déclenche, et la ligne porte « 3 **CLÔTURÉS** », mot absent de `RESORBE_RX` (qui connaissait fermé/liquidé/résorbé mais pas clôturé). Nouvelle instance de la classe de faille **F4** (faux OPEN auto-référentiel — le journal se cite lui-même).

**Correctif F5** (même schéma que F4, trace Task 52) :
1. `RESORBE_RX` étendu à `clôturé|clôturés|clôturée` dans `scripts/task101-scan-differes.py` ;
2. 2 cas selftest ajoutés : « CLÔTURÉS + git-pendances » → RESORBE ; « pendance … sera clôturée par le propriétaire seul » → PROPRIETAIRE (la **priorité OWNER_RX sur RESORBE_RX** est documentée : une clôture annoncéE par le propriétaire reste une pendance propriétaire) ;
3. compteur `nb_cas` 52 → 54.

**Résultats post-F5** :
- selftest scanner : **PASS, 54 cas, 0 échec** ;
- re-scan ×2 : **0_DIFFERE_CORRECTABLE** (156 marqueurs, items_open vide) ;
- harnais CW --bloc : **VERDICT GLOBAL PASS 21/21 ×2** (B1 3/3, B2 6/6, B3 4/4, B4 6/6, B5 2/2) ;
- harnais task52 ré-attaqué post-F5 : **20/20 PASS ×2** — la correction n'a pas éteint la détection réelle (l'injection adversaire d'un candidat OPEN vivant reste détectée).

**Enseignement consigné** : toute entrée worklog ajoutée après un scan de clôture peut réintroduire des faux OPEN auto-référentiels — le re-scan post-consignation par harnais CW --bloc est le garde-fou mécanique. La classe F4/F5 est **systémique** : l'ajout de mots de clôture au vocabulaire de l'écosystème doit être accompagné de leur entrée dans `RESORBE_RX`.

## 4. Atterrissage et pendances

- Commit local : scanner F5 + worklog suite 217 + consignation présente + JSON frais des rejeus (task46, task52, task50-cw-bloc, task121, task122, verdict-installation).
- **Aucun jeton propriétaire en session** au tour présent → la consignation autonome est soumise via la voie plugin push_files (atterrissage contingent approbation — procédure éprouvée suites 211/214) ; le commit complet reste en pendance push, atterrissage selon la procédure PAT one-shot (KO-L009 strict : jeton en usage inline unique, jamais persisté).
- Pendances propriétaire-seul reconduites : **n°1 CRITIQUE** révocation/rotation PATs ×5 traces (`1a265f58ddeed79d`, `1a26620bedce4841`, `1a26626e90230e6d`, `1a268364de13a7f1`, `1a2686448713da55`) + n°3 Flowith + n°5 GIF.
- **0 différés correctables côté assistant** — le projet reste totalement fonctionnel sur son périmètre exécutable.
