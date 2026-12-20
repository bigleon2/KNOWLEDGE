# Plan d'actions — Task 39 : comparatif convertisseur KPS (discussion parente) vs full stack reproduit (notre discussion) + correct-work

- **Directive** (session web-92d3e6e0, chat 257990c2, trace 1a28d3d2ec98bb29) : « garde É1-INSTALL (réinstalle via le PM INSTALL /1 seulement si rc≠0 — jamais sinon) ; relis le dernier clone (download/*-clone-*.md le plus récent) et la fin de cette discussion, pour comprendre le contexte et les livrables ; continue le plan d'actions là où il s'était arrêté (état dérivé du disque : worklog, verdicts, livrables — jamais de mémoire supposée) ; ceci est le lien de partage de la discussion parente "https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09". dedans, grâce aux derniers clones thématiques et au dernier clone général, cherche toutes les informations sur le convertisseur "KPS" qui a été généré dans cette discussion parente dans l'objectif de le comparer (fais un tableau comparatif cohérent) au full stack que l'on a généré dans notre discussion ; correct-work ; correct-work(projet) en fin de chaîne. »
> **Mode** : gen-plan **step** (chaîne par groupes SANS AUCUNE validation du propriétaire pour passer aux étapes suivantes ; correct-work(groupe) après chaque groupe, correct-work(projet) en fin de chaîne ; seuls les verdicts mécaniques jalonnent la progression)
> **Date** : 2026-12-19 · gen-plan v3.49.0 · correct-work v2.12.2 · clone-chat v2.3.2 · SHARED v1.7.47
> **Contexte disque** (KO-L003 — dérivé du disque, re-jeux frais, jamais la mémoire) :

| Élément constaté | État mécanique (re-jeu frais) | Action |
|---|---|---|
| Garde É1-INSTALL | ensure-installed.py --check → **INSTALLE rc=0** (head 2666070d, 58 entrées KB, 0 manquant) | G1 : AUCUNE réinstallation (la directive l'interdit quand rc=0 — « jamais sinon ») |
| Plan interrompu Task 38 | E8 FINAL PASS — chaîne G1-G3 CLOSE (harnais 8/8, re-scan 0_DIFFERE_CORRECTABLE, PUSH achevé, parité distante diff VIDE, HEAD 2666070d = origin/main) | G1 : continuation = présent chaîne comparatif (aucune pendance exécutable restante — pendances propriétaire-seul reconduites) |
| Dernier clone (download/*-clone-*.md le plus récent) | `clone-session-web-220878ed-20261128-task12-optimisation-gen-plan.md` (7ᵉ génération — les 8ᵉ/12ᵉ/13ᵉ jamais poussés, hôte recyclé) — relu intégral | G1 : contexte + livrables reconstitués |
| Fin de la discussion courante | worklog suites 197-198 (Task 38 CLOSE) — lues | G1 : ancrage de continuation |
| Convertisseur KPS discussion parente | documenté par 4 sources dépôt : clone task5-kps2 §2 (63 fichiers, zip 7,6 Mo) + résumé 12 pages resume-fullstack-kps-converter-bluetech.pdf (texte extrait download/task37-extraction-resume-fullstack.md) + worklog Task 5 (ligne 68) + clone conversion-kps (Tasks 9-10) | G1 : extraction exhaustive des caractéristiques |
| Full stack notre discussion | Task 37 : arbre `kps-converter/` 47 fichiers byte-identique au zip download/kps-converter-src.zip (2,5 Mo) + plan-task37 D001-D010 + rapport-task37-checklist (amendé 47 fichiers) + verifier_cw_task37 10/10 + verifier_docker_task37 15/15 + tests 26/26 | G2 : comparatif |
| Lien de partage parent | https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09 — page JS, contenu NON lisible côté assistant (WebFetch : contenu non chargé) | G1 : substituts canoniques = clones du dépôt (fonction même des clones — scellés S1-S8, la discussion parente y est intégralement consignée) ; écart consigné, aucune invention |
| État git | arbre propre (0 porcelain), HEAD 2666070d = origin/main (parité Task 38) | G3 : commits locaux de consignation ; PUSH NON demandé par la directive → aucun |

## Items de la directive (ordre d'exécution)

1. Garde É1-INSTALL — check only, réinstallation interdite si rc=0.
2. Relecture du dernier clone + fin de discussion → contexte et livrables.
3. Continuation du plan là où arrêté (état disque).
4. Extraction exhaustive du convertisseur KPS de la discussion parente (clones thématiques + dernier clone général) et tableau comparatif cohérent vs le full stack de notre discussion.
5. correct-work (bloc).
6. correct-work (projet) en fin de chaîne.

## Groupes d'exécution (mode step — enchaînement sans porte)

**Dépendances : G1 → G2 → G3 strictement séquentiels** (G2 exige les sources extraites par G1 ; G3 vérifie le livrable de G2 ; SÉRIE justifiée — l'objet comparé précède sa comparaison, la consignation clôture la chaîne).

### G1 — Ancrage scellé + sources comparatif (#token ≈ 1 200)

- **T1.1.1** Garde É1-INSTALL : ensure-installed.py --check → INSTALLE rc=0 — exécutée à l'ouverture, consignée suite 199. AUCUNE réinstallation (directive : seulement si rc≠0, jamais sinon). #token 100
- **T1.2.1** E8 initial scellé : présent plan journalisé worklog suite 199 (P3) + PLAN-AFFICHE dans la même entrée (P4) + check_plan_protocol P1-P5 PASS — AVANT exécution. #token 400
- **T1.3.1** Relecture contextuelle : dernier clone (7ᵉ génération) + fin de discussion (suites 197-198) + clones thématiques parente (task5-kps2, conversion-kps, tache11-partage-push §1.0) + résumé 12 p. + plan/checklist Task 37 + tentative lien de partage (écart consigné : JS illisible). #token 700

### G2 — Livrable : tableau comparatif cohérent (#token ≈ 2 500)

- **T2.1.1** Extraction exhaustive convertisseur KPS parent (Task 5, PM KPS-2 v2.1) : identité, mission, architecture, contrats, idempotence, audit, données démo, tests, preuves, bugs, écarts — depuis les sources dépôt uniquement (jamais d'invention). #token 1 200
- **T2.2.1** Extraction exhaustive full stack reproduction (Task 37) : mêmes dimensions — arbre réel + rapports + worklog. #token 800
- **T2.3.1** Rédaction `download/comparatif-kps-parent-vs-fullstack.md` (tableau comparatif cohérent + synthèse des écarts documentés) + miroir dépôt byte-identique + correct-work(groupe G2) : cmp silencieux + lecture croisée des chiffres. #token 500

### G3 — correct-work + consignation (#token ≈ 1 800)

- **T3.1.1** correct-work (bloc) : arbitres de piliers re-jeux frais (verify-correct-work 16/16 + answer-key-checker 16/16 + scan-jetons rc=0) + re-scan task101 (rc=0, verdict 0_DIFFERE_CORRECTABLE attendu). #token 600
- **T3.2.1** correct-work (projet) : harnais `scripts/verifier_cw_task39.py` (blocs B1-B7 : plan E8 + miroirs, comparatif hôte↔dépôt byte-identique, arbitres piliers, relecture clones ancrée, worklog suites 199-200, KO-L009, git local) + rapport `download/rapport-cw-task39-projet.md` + miroir dépôt. #token 700
- **T3.3.1** E8 FINAL : answer key D001-D006 verified + Verdict E8 FINAL (P1-P5 re-validés, horodatages couplés) + miroir hôte↔dépôt byte-identique. #token 200
- **T3.4.1** Consignation worklog suite 200 (clôture, append-only) ×2 (dépôt puis cp hôte) + commits locaux (convention) — PUSH NON demandé : aucun. #token 300

## Answer key

- decision: D001
  criterion: "Garde É1-INSTALL exécutée en check only : verdict INSTALLE rc=0 consigné ; AUCUNE réinstallation déclenchée (la directive ne la permet que si rc≠0 — jamais sinon)."
  verification: "python3 skills/gen-plan/scripts/ensure-installed.py --check → rc=0, verdict INSTALLE ; aucune exécution de bootstrap/installation ce tour (absence de rapport d'installation frais daté du jour)."
  source: "directive propriétaire (garde É1-INSTALL) + gen-plan v3.49.0 §1.16"
  priority: "P1"
  status: "verified"

- decision: D002
  criterion: "Relecture du dernier clone réellement disponible (clone-session-web-220878ed-20261128-task12-optimisation-gen-plan.md, 7ᵉ génération) et de la fin de la discussion (worklog suites 197-198, Task 38 CLOSE) : contexte et livrables reconstitués."
  verification: "rg -c \"task12-optimisation\" worklog.md ≥ 1 (ancrage continuation) + lecture effective des deux sources constatée au harnais (bloc B4)."
  source: "directive propriétaire (relire le dernier clone + fin de discussion) + KO-L003"
  priority: "P1"
  status: "verified"

- decision: D003
  criterion: "Continuation du plan là où arrêté, état dérivé du disque : Task 38 E8 FINAL CLOSE constaté (harnais 8/8, re-scan 0_DIFFERE_CORRECTABLE, PUSH parité diff VIDE) ; aucune pendance exécutable restante ; la continuation = présente mission comparatif — pendances propriétaire-seul reconduites SANS invention d'action (révocation PAT [CRITIQUE — KO-L009], lien de partage [substituts clones], mouvement GIF [Task 11])."
  verification: "rg -c \"Statut : CLOSE\" worklog.md ≥ 1 en fin de fichier + git diff HEAD origin/main --quiet → rc=0 + liste des pendances reprise au rapport CW."
  source: "directive propriétaire (continuer le plan) + KO-L003 + rapport-cw-task38-projet.md (pendances)"
  priority: "P1"
  status: "verified"

- decision: D004
  criterion: "Tableau comparatif cohérent KPS-parent vs full-stack-notre-discussion : livrable download/comparatif-kps-parent-vs-fullstack.md présent hôte+dépôt byte-identiques, couvrant dimensions parallèles (identité/mission/stack/contrats/idempotence/audit/données démo/tests/preuves/bugs/écarts), chaque chiffre tracé à une source dépôt (clone task5-kps2, résumé 12 p. extrait, worklog Task 5, plan/checklist Task 37, arbre kps-converter/), écart du lien de partage consigné (JS illisible — substituts clones), aucune invention."
  verification: "cmp download/comparatif-kps-parent-vs-fullstack.md (hôte) /home/z/my-project/KNOWLEDGE-repo/download/comparatif-kps-parent-vs-fullstack.md silencieux + rg -c \"63 fichiers|47 fichiers\" ≥ 2 dans le comparatif + lecture croisée des chiffres vs sources."
  source: "directive propriétaire (tableau comparatif cohérent) + clones thématiques + dernier clone général"
  priority: "P1"
  status: "verified"

- decision: D005
  criterion: "correct-work (bloc) : arbitres de piliers AU VERT en re-jeux frais (verify-correct-work 16/16 ALL PASS + answer-key-checker 16/16 ALL PASS + scan-jetons rc=0) et scan différés task101 re-scan rc=0 verdict 0_DIFFERE_CORRECTABLE attendu."
  verification: "python3 scripts/verify-correct-work.py → 16/16 + python3 scripts/answer-key-checker.py → 16/16 + python3 scripts/task15-scan-jetons.py → rc=0 + python3 scripts/task101-scan-differes.py → rc=0 verdict 0_DIFFERE_CORRECTABLE."
  source: "directive propriétaire (correct-work) + correct-work v2.12.2"
  priority: "P1"
  status: "verified"

- decision: D006
  criterion: "correct-work (projet) en fin de chaîne : harnais scripts/verifier_cw_task39.py verdict global PASS (pire des blocs B1-B7), rapport download/rapport-cw-task39-projet.md hôte+dépôt byte-identiques, consignation worklog suite 200 (clôture) append-only ×2 avec parité hôte↔dépôt, commits locaux, français exclusif sur toute la chaîne ; PUSH NON demandé → aucun exécuté."
  verification: "python3 scripts/verifier_cw_task39.py → rc=0 verdict PASS + cmp worklog hôte/dépôt silencieux + cmp rapport hôte/dépôt silencieux + git log -1 --oneline (commit local présent)."
  source: "directive propriétaire (correct-work(projet) en fin de chaîne) + correct-work v2.12.0 bloc par bloc + règle d'or n°6"
  priority: "P1"
  status: "verified"

#token estimé total : ≈ 5 500 (G1 1 200 · G2 2 500 · G3 1 800) — contingence ×1,2 ⇒ budget global ≈ 6 600

## Orchestration des disciplines (É5-DISCIPLINES — routage-disciplines.py --declencheur step --complexite COMPLEXE)

socle commun : context-engineering, loop-engineering, graph-engineering, harness-engineering, prompt-engineering — disciplines mobilisées : context-engineering (sources dépôt vs lien illisible), graph-engineering (traçabilité chiffres→sources), harness-engineering (harnais verifier_cw_task39.py), loop-engineering (re-jeux idempotence), prompt-engineering (français exclusif, livrable cohérent) — source : gen-plan/references/disciplines-mobilisation.md (R4 — source unique, jamais dupliquée).

## Hooks de validation (E8)

Horodatage plan : 2026-12-19

Verdict E8 : PASS — FINAL (chaîne G1-G3 exécutée : G1 ancrage scellé — garde check-only INSTALLE rc=0, E8 PASS 5/5 AVANT exécution, relecture dernier clone 7ᵉ + fin de discussion + 4 sources parente, écart lien de partage consigné (JS illisible — substituts clones) · G2 livrable comparatif miroir byte-identique + tranchage comptage zip 47 fichiers/arbre 47+1 artefact · G3 correct-work bloc AU VERT (16/16 ×2 + scan-jetons rc=0 + re-scan 0_DIFFERE_CORRECTABLE 159 marqueurs 0 OPEN) + FAIL-CLOSE journal-fails #7 (reformulation ligne T3.1.1, re-jeu rc=0) + harnais B1-B7 VERDICT GLOBAL PASS ×2 idempotent + rapport + consignation suites 199-200 ×2 + commits locaux (PUSH NON demandé → aucun) ; answer key D001-D006 verified, P1-P5 re-validés, horodatages couplés). Horodatage vérifié : 2026-12-19
