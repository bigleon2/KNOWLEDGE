# CLONE DE DISCUSSION — Optimisation gen-plan & prompts génériques + installation Flowith

> **Date du clone** : 2026-12-05
> **Source** : Discussion entre le propriétaire (bigleon2) et l'assistant Z.ai — session web-543e5547
> **Sessions couvertes** : 1 session consolidée (2026-12-05) : bootstrap écosystème → plan Flowith → projet optimisation gen-plan
> **Version clone-chat** : 2.3.2 (forme installée)

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte matériel cible : sandbox Linux (Python, Node.js), écosystème personnel installé sous `skills/` (garde É1-INSTALL : `python3 skills/gen-plan/scripts/ensure-installed.py --check`, rc=0 attendu, verdict INSTALLE-REPARÉ avec repairs auto).

---

## §1 — CHRONOLOGIE DE LA DISCUSSION

### §1.0 Héritage — chaîne de clonage

Aucun clone prédécesseur : ce document est le clone n°1 de la lignée. Le point de départ est le bootstrap canonique de l'écosystème (PM-INSTALL v1.10.x, dépôt bigleon2/KNOWLEDGE, HEAD bd988fbc, certification 6 arbitres verte, 58 formes installées).

### §1.1 Résumé global

La session a d'abord installé et certifié l'écosystème personnel sur le profil local (bootstrap consolidé en 1 commande, réparation de 2 divergences hôte, re-certification idempotente ×2). Elle a ensuite planifié l'installation de Flowith (canvas-cowork 2.3.3 via npx login) : le plan est exécuté à 80 % mais la connexion ne peut pas se boucler — le CLI exige un clic navigateur dans les 2,5 minutes et le propriétaire n'a pas été présent dans la fenêtre (2 LOGIN_TIMEOUT consécutifs, login3/login4 ; ré-émission 2/2 en attente de la prochaine entrée propriétaire). Enfin, sur demande du propriétaire, la session a analysé le skill gen-plan pour éliminer les redondances coûteuses en tokens — diagnostic chiffré (≈ 50 000 tokens réels gaspillés par session de démarrage, cause : les prompts génériques ordonnent une installation complète là où la garde É1-INSTALL suffit), 8 propositions (P1-P8) et 5 prompts génériques réécrits, validés par correct-work(projet) PASS.

### §1.2 Table des sessions

| # | Date | Thème | Livrables principaux |
|---|------|-------|---------------------|
| 1 | 2026-12-05 | Bootstrap écosystème + certification | skills/ (58 formes), download/mon-ecosysteme_archive.zip, worklog.md |
| 2 | 2026-12-05 | Plan Flowith | download/plan-actions-flowith-install.md, scripts/verifier-answer-key-flowith.py, journal-fails.md |
| 3 | 2026-12-05 | Optimisation gen-plan + prompts génériques | download/ANALYSE-GEN-PLAN-OPTIMISATION.md, download/PROMPTS-GENERIQUES-OPTIMISES.md, download/plan-actions-optimisation-gen-plan.md, download/rapport-correct-work-projet.md, scripts/verifier-optimisation-genplan.py |

### §1.3 Détail par session

**Session 1 — Bootstrap écosystème** : clone bigleon2/KNOWLEDGE (épinglé 673382bc, réaligné main → bd988fbc), `scripts/bootstrap-ecosysteme.py` : dry-run (58 divergences hôte), installation canonique (58 SHA), sweep §0, certification — premier verdict ECHEC 4/6 (faux doublon download/README.md plateforme, worklog absent) → réparations → re-certification idempotente ×2 INSTALLE.

**Session 2 — Plan Flowith** : gen-plan v3.49.0 mode step, plan 4 groupes/10 tâches ≈ 2 800 #token ; G1 exécuté (0 processus résiduel, shim /tmp/bin/xdg-open pour sandbox sans navigateur, cache npx sain) ; G2 : 2 sessions login CLI émises (login3 code PAC-RSK, login4 code BQF-PXS), toutes deux expirées sans approbation (LOGIN_TIMEOUT 2,5 min) ; D002 honnêtement `failed`, ré-émission 1/2 consommée, T2.1.1 en attente de la prochaine entrée propriétaire.

**Session 3 — Optimisation gen-plan** : É5-ROUTAGE COMPLEXE 3/5 ; constat chiffré (gen-plan/SKILL.md 46 841 octets > limite 30 Kio ; PM-INSTALL 67 352 ; grille-token ligne 12 : 12 200 estimé vs ~52 000 réel ×3-4) ; 5 causes racines (C1 ordre d'installation au lieu de garde, C2 URLs blob, C3 surpoids SKILL.md, C4 double chemin garde/pipeline, C5 sémantique creuse) ; 8 propositions P1-P8 (non appliquées — publication = propriétaire) ; 5 prompts génériques réécrits (/1 références, /2 garde, /3 projet compact, /4 gabarit complet, /5 reprise, /R réinstallation explicite) ; correct-work(projet) PASS après correction de 2 FAILs (URL raw de répertoire 404, format numérique de l'arbitre).

---

## §2 — ÉCOSYSTÈME DE SKILLS

### §2.1 Skills créés ou modifiés

Aucun skill modifié (R2 — proposition seule, P6 : 0 mutation `git status skills/`). Mobilisés : gen-plan v3.49.0 (planification mode step, É1-INSTALL, É5-ROUTAGE, É5-DISCIPLINES), correct-work v2.12.2 (validation projet bloc par bloc), clone-chat v2.3.2 (présent document).

### §2.2 Scripts créés ou modifiés

#### verifier-optimisation-genplan.py v1.0.0

- **Description** : arbitre correct-work du projet optimisation — 6 contrôles mécaniques (existence, placeholders, chiffres mesurés au disque, URLs, structure des prompts, non-régression skills).
- **Signature** : 6 fonctions de contrôle, sortie JSON, rc 0/1 ; exécuté ×2 (idempotence prouvée).
- **Chemin** : `scripts/verifier-optimisation-genplan.py` (~4,5 Kio)

#### verifier-answer-key-flowith.py (session 2)

- **Description** : arbitre answer key du plan Flowith (adaptation journalisée — answer-key-checker.py absent de la fermeture minimale).
- **Chemin** : `scripts/verifier-answer-key-flowith.py`

### §2.3 Artefacts produits

| Fichier | Taille | Description |
|---------|--------|-------------|
| download/ANALYSE-GEN-PLAN-OPTIMISATION.md | ~7 Kio | Constat chiffré, 5 causes racines, propositions P1-P8, priorisation, non-régression |
| download/PROMPTS-GENERIQUES-OPTIMISES.md | ~5 Kio | Prompts /1-/R réécrits + règles de style + gains par session |
| download/plan-actions-optimisation-gen-plan.md | ~2,5 Kio | Plan gen-plan mode step (4 groupes, answer key 4 décisions verified) |
| download/rapport-correct-work-projet.md | ~3,5 Kio | Rapport correct-work(projet) bloc par bloc — verdict PASS |
| download/plan-actions-flowith-install.md | — | Plan Flowith (session 2) — D002 en attente de ré-émission login |
| download/routage-dernier.json | — | Sortie É5-ROUTAGE de la session 3 (COMPLEXE 3/5) |
| journal-fails.md | append | 2 entrées fermées (P3/P4) + 3 entrées Flowith (login3, arbitre absent, login4) |

### §2.4 Historique des interactions

gen-plan (É5-ROUTAGE) → prompt-engineering/correct-work/clone-chat mobilisés → correct-work → arbitre verifier-optimisation-genplan.py → FAIL-CLOSE ×2 corrigés → re-verdict PASS ×2 → clone-chat (présent document).

---

## §3 — DÉCISIONS CLÉS

### §3.1 Décisions de l'utilisateur

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Installer Flowith via flowith.io/agent | Demande initiale | Plan 4 groupes ; npx canvas-cowork 2.3.3 login ; bloqué sur l'approbation navigateur (2,5 min) |
| 2 | Installer l'écosystème personnel avant de continuer | Directive intermédiaire | Bootstrap canonique exécuté et certifié |
| 3 | Analyser gen-plan pour éliminer les redondances coûteuses en tokens ; proposer des corrections des prompts génériques (GITHUB INSTALL.txt) ; correct-work(projet) ; clone-chat | Demande finale (trace 1a2456ef4dc59359) | 8 propositions + 5 prompts réécrits + rapport PASS + présent clone |

### §3.2 Bugs corrigés

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | Login Flowith LOGIN_TIMEOUT (×2 : login3, login4) | CLI exige clic navigateur en 2,5 min ; propriétaire absent de la fenêtre ; sandbox sans navigateur contournée par shim /tmp/bin/xdg-open mais l'approbation reste humaine | Ré-émission T2.1.1 à la prochaine entrée propriétaire (2/2) + sondage borné KO-L001 | En attente (pas de bug côté agent — contrainte de présence) |
| 2 | Premier bootstrap ECHEC 4/6 | Faux doublon download/README.md (plateforme) + worklog absent | Suppression du fichier plateforme + worklog créé + re-certification | INSTALLE, idempotent ×2 |
| 3 | URL raw de répertoire 404 dans le livrable prompts | raw.githubusercontent ne sert pas les listings | /1 réécrit : arbre = page github, fichier = raw (HTTP 206 vérifié) | PASS au re-verdict |
| 4 | Faux-négatif de l'arbitre P3 | Chaîne numérique espacée vs grille sans espaces | KO-L003 : invariant dynamisé (normalisation des formats) | PASS ×2 |

### §3.3 Conventions établies

| Convention | Règle | Exemple |
|------------|-------|---------|
| Garde, jamais installation | Tout démarrage/reprise de session appelle É1-INSTALL (rc=0 → no-op) ; l'ordre « installe » est réservé au cas prouvé rc≠0 | Prompt /2 optimisé : ≈ 200 tokens vs ≈ 50 000 |
| Fichiers en raw, arbres en pages | URL raw pour tout fichier à télécharger ; github.com/tree pour la navigation | /1 du fichier PROMPTS-GENERIQUES-OPTIMISES.md |
| Imbrication simple des prompts | Un seul niveau de bloc cité ; une seule invocation du déclencheur §A | Syntaxe `gen-plan (step) : "{ … }"` |

### §3.4 Données de calibration

| Mesure | Valeur |
|---|---|
| gen-plan/SKILL.md | 46 841 octets ≈ 11 700 tokens (limite 30 Kio dépassée de 52 %) |
| PM-INSTALL | 67 352 octets ≈ 16 800 tokens (+ PM-SHARED 58 292 ≈ 14 600 à l'étape 0) |
| PM GEN-PLAN v3.49.0 | 238 304 octets ≈ 59 600 tokens (usage externe) |
| gen-plan/references/ | 181 683 octets ≈ 45 400 tokens (progressive disclosure — conformes) |
| Réinstallation dirigée (profil frais) | ≈ 52 000 tokens réels (grille-token ligne 12, ×3-4) vs 12 200 estimé |
| Garde É1-INSTALL | < 1 s, sortie ≈ 150 tokens (proposition P3 : --quiet ≈ 10) |

### §3.5 Évolutions de contexte (Context Drift)

| # | Type | Avant | Après | Session | Raison |
|---|------|-------|-------|---------|--------|
| 1 | MODIFICATION | Prompt générique /2 : « installe mon écosystème personnel… » | Prompt /2 : « garde É1-INSTALL (installe seulement si rc≠0) » | 3 | Optimisation tokens (C1) — gain ~99,6 % par session de démarrage |
| 2 | CORRECTION | /1 : URL d'arbre en raw (404) | /1 : arbre = page github, fichier = raw | 3 | FAIL P4 corrigé |
| 3 | ENRICHISSEMENT | 5 prompts génériques (/1-/5) | 6 (/1-/5 + /R réinstallation explicite) | 3 | Conserver la voie de réinstallation pour le cas réel |
| 4 | RECALIBRAGE | Estimation session de démarrage : implicite | ≈ 200 tokens (garde) vs ≈ 50 000 (réinstallation) | 3 | Proposition P5 : rendre le coût visible à E4 |

---

## §4 — INSTRUCTIONS D'UTILISATION

### Comment utiliser ce clone

1. Ouvrir une nouvelle session avec un assistant IA
2. Coller le contenu de ce fichier
3. Dire : « Exécute le clone de discussion »
4. L'assistant recrée le contexte et peut poursuivre le travail

### Ce que l'assistant doit faire

1. Lire §0 (Règle zéro) — tout est à reconstruire
2. Exécuter la garde É1-INSTALL (rc=0 attendu — sinon PM INSTALL, fermeture MINIMALE)
3. Relire les livrables de §2.3 (présents sur le profil si persistant)
4. Reprendre le plan Flowith là où il s'est arrêté : G2 — ré-émission login (2/2), émettre une session login fraîche (`npx -y https://edge.flowith.io/cw/canvas-cowork-2.3.3.tgz login --agent 'Z.ai'` avec shim /tmp/bin/xdg-open et setsid nohup), donner le lien + code au propriétaire IMMÉDIATEMENT et sondage borné KO-L001 (≤ 2,5 min)
5. Ne PAS appliquer P2-P8 des propositions sans directive explicite du propriétaire (publication = propriétaire, règle d'or n°4)

### Fichiers à reconstruire en priorité

1. **download/PROMPTS-GENERIQUES-OPTIMISES.md** — livrable principal à adopter par le propriétaire
2. **download/ANALYSE-GEN-PLAN-OPTIMISATION.md** — diagnostic et propositions P1-P8
3. **download/plan-actions-flowith-install.md** — plan en cours (D002 en attente)
4. scripts/verifier-optimisation-genplan.py — arbitre (re-jeu : `python3 scripts/verifier-optimisation-genplan.py`, rc=0 attendu)

---

## §5 — AUTO-CLONAGE

Ce clone est auto-référentiel. À la fin de la nouvelle session :

1. Exécuter le skill `clone-chat` sur la discussion en cours
2. Le nouveau clone contiendra tout le contexte de ce clone (discussion originale) + le nouveau contexte
3. Le nouveau clone remplace ce fichier
4. Le clone « grandit » à chaque session sans perdre l'historique

**Mécanisme** : les sections §1-§3 (incluant §3.5 Context Drift) sont enrichies avec les nouvelles sessions. Les sections §0, §4-§5 sont régénérées à l'identique (auto-référentielles).
