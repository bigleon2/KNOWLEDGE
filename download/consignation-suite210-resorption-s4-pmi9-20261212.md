# Consignation suite 210 — Task 47 : résorption S4 PMI9 — correction des 3 références du PM-INSTALL (montée mécanique v1.10.11)

**Directive propriétaire** (gen-plan, trace 1a266174098631f1) : « corriger les 3 références à la prochaine montée mécanique du PM-INSTALL » — exécution de la résorption (ii) documentée suite 209 (option au choix du propriétaire).
**Date** : 2026-12-12 · **Session** : web-220878ed · **Chat** : 11059801.

---

## 1. Correction appliquée (PM-INSTALL v1.10.10 → v1.10.11)

Le résidu S4 PMI9 (suite 209) : l'outil `task23-install-minimale.py` vit en `scripts/_archive/` alors que le PM-INSTALL le citait 3 fois au chemin vivant de `scripts/`. Les 3 zones corrigées :

| Zone | Avant | Après |
|---|---|---|
| §2bis outillage (fermeture MINIMALE) | `task23-install-minimale.py` dans la liste `scripts/` | `task23-install-minimale.py (archivé : scripts/_archive/)` |
| §2bis Propriétés | `scripts/task23-install-minimale.py` | `scripts/_archive/task23-install-minimale.py` |
| §2ter socle (table, Étapes 3-8) | `task23-install-minimale.py` | `scripts/_archive/task23-install-minimale.py` + rôle précisé (outil calcul fermé archivé — manifeste `scripts/install-profile.json` vivant) |

Compléments de montée : en-tête (Version : 1.10.11, Date : 2026-12-12) ; entrée §7 v1.10.11 consignée ; §A.3 « Instantané courant » recalé (v1.10.11, 2026-12-12) ; manifeste `scripts/install-profile.json` inchangé et vivant. Contrôle grep : 0 occurrence résiduelle du chemin vivant (les mentions historiques §7 d'époque restent verbatim, R2).

## 2. Harnais Task 46 recalé et re-passé

- Pin PMI1 recalé v1.10.10 → v1.10.11 (calibration de la forme canonique attendue — le harnais demeure la batterie vivante).
- Résultat : **17/17 PASS ×2** (idempotent, verdicts stables) — PMI9 « 0 référence morte » désormais PASS : **classe de drift S4 ÉTEINTE** sur le PM-INSTALL.
- Note de processus : première passe intermédiaire 15/17 (la ligne d'historique §7 v1.10.11 citait le chemin mort avec backticks — rattrapée par la regex PMI9) ; reformulation sans backticks appliquée, puis 17/17.

## 3. Rescellage archive d'intégrité et arbitres

- Rescellage mécanique (`task21-f2-rebuild-archive.py`) : corpus 9 fichiers, ancienne archive 15 entrées → 9, round-trip v2.2 vérifié ; archive ×2 (dépôt disque + hôte `download/`, cmp byte-identique).
- `check-ecosysteme-integrity.py` : **119/120 → 120/120 PASS, 0 FAIL** — le 1 FAIL baseline préexistant (« Archive byte-identique corpus 5/9 · piliers 1/6 », résidu antérieur à la présente montée) est résorbé ; manifeste `scripts/ecosysteme-integrity.json` réécrit.
- Arbitres fresh : `verify-correct-work.py` **16/16 ALL PASS** rc=0 ; `task15-scan-jetons.py` **PASS** rc=0 (3 837 fichiers texte, 22 faux positifs structurels écartés) ; garde É1-INSTALL `ensure-installed.py --check` verdict **INSTALLE** rc=0 ; `generer-pm-skill.py --check` **4/4 COHERENT** — AU VERT.

## 4. Diffusion

- **PAT propriétaire fourni en session** (trace 1a26620bedce4841) → push direct **one-shot complet** : worklog (suites 209+210), PM-INSTALL v1.10.11, harnais réel + JSON 17/17 (le placeholder `scripts/task46-tests-pm-install-persona.py.txt` sur origin est SUPPRIMÉ — remplacé par le fichier réel), manifestes arbitres, présente consignation.
- KO-L009 respecté : jeton en usage inline unique — ni `.git/config`, ni credential helper, ni `~/.git-credentials` ; parité finale vérifiée par fetch post-push (avance 0) ; grep du jeton sur le projet = 0 occurrence.
- **Rappel propriétaire (pendance n°1 CRITIQUE)** : le jeton partagé en session claire doit être RÉVOQUÉ/ROTATÉ immédiatement après usage — tout jeton collé dans une conversation est considéré compromis.

## 5. Prochaines actions

1. Pendance propriétaire-seul reconduite : **révocation/rotation PATs** (n°1 CRITIQUE), GIF (n°5), Flowith login 1/1.
2. Routine cron Job 553419 reconduite : bootstrap canonique en tête de tour, arbitres fresh, worklog suite 211 au prochain tour.

— consignation ×2 (dépôt puis cp vers hôte, cmp byte-identique) — session web-220878ed, chat 11059801.
