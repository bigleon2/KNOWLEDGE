# Plan d'actions — Task 120 : analyse d'optimisation de l'économie #token (post-task119) + branche publication (COMMIT + PUSH)

**Horodatage E7-DISP** : 2026-12-06T08:20:00Z — verdict E8 consigné en fin de chaîne (horodatages couplés).
**Directive propriétaire** (trace 1a24a5f6c009a0d9) : « fais une analyse des éléments testés dans ma requête précédente dans l'objectif d'optimiser l'économie sur la consommation de tokens tout en gardant mon écosystème avec ces meilleures performances. Puis si mon écosystème peut être optimisé alors optimise-le. sinon fais un COMMIT + PUSH sur mon dépôt. »

## Contexte (dérivation disque KO-L003 — mémoire supposée interdite)
- Garde É1-INSTALL exécutée en tête : `ensure-installed.py --check` **rc=0, INSTALLE-REPARÉ** (version-management restauré du miroir — présence) — 0 réinstallation PM INSTALL /1 (règle « jamais sinon » respectée).
- Requête précédente (task119, trace 1a24a523d014cc21) : vérification de l'économie #token post-P2-P8 — **PASS 15/15** (SKILL.md −34,6 %, PM-INSTALL −39,4 %, fast-path −96,6 %, quiet 5 tokens, reprise 261 ≤ 800, ratio ×192, disclosure 21 682 tokens à la demande, R2 intact). Les **éléments testés** = les voies de consommation mesurées par le harnais task119 (source : rapport JSON au disque).
- État arbitres au diagnostic (08:13Z) : **cascade ROUGE récurrente** — la garde du matin a restauré version-management depuis le miroir v1.7.48 → en-tête §0 stale → coherence §11b 59/61 FAIL → certification 5/6 marqueur rouge → arbitre P2-P8 P7 FAIL + verifier-cw 15/17. Cycle déjà documenté task118 G2 (résidu S3) — correctif canonique connu (substitution verrouillée 1 ligne + re-jeu chaîne).
- Dépôt miroir `KNOWLEDGE-repo` : PROPRE @ bd988fbc, **origin/main = bd988fbc + 1 commit (1108d032, suite 199, 08:05Z)** — fast-forward requis avant push. Arbre `skills/` du dépôt = état **v3.49.0 pré-P2-P8** ; profil hôte = **v3.50.0** (volatil, S3). KO-L009 (« publication = décision propriétaire ») est LEVÉ par la présente directive explicite (branche SINON).
- Scripts : hôte = sur-ensemble strict du dépôt (35 fichiers hôte-seuls : éditeurs P2-P8, harnais task117-119, golden masters) ; 0 fichier dépôt-seul.

## Objectif
1. **Analyse** : pour chaque voie mesurée par task119, évaluer s'il existe une optimisation SUPPLÉMENTAIRE de consommation de tokens SANS dégradation des performances ni violation des contraintes cadre (plafonds §2.2/DD, auto-portance PM, R4 mono-source, plafond P5).
2. **Branche** : si ≥ 1 optimisation possible → l'exécuter (cascade KO-L004 complète) ; **sinon** → COMMIT + PUSH de l'état v3.50.0 sur le dépôt bigleon2/KNOWLEDGE.

## G0 — Remise au vert de l'état de référence (pré-analyse, correctif canonique task118 G2)
- Substitution verrouillée 1 ligne : `skills/version-management/SKILL.md:17` « (SHARED v1.7.48) » → « (SHARED v1.7.50) ».
- Re-jeu chaîne canonique dans l'ordre : coherence §11b (PASS AVEC RÉSERVES — 1 WARN S3 hérité) → certification ×1 (6/6, marqueur vert) → arbitre P2-P8 (53/53) → verifier-cw-task117 (17/17).
- Constat + correctif + fermeture journalisés journal-fails.md (§1.18 FAIL-CLOSE).
- Vérification garde post-correctif : verdict INSTALLE/INSTALLE-REPARÉ SANS réparation de version-management (garde présence-based — le contenu corrigé n'est pas défait).

## G1 — Harnais d'analyse (addition pure, lecture seule)
- Nouveau `scripts/task120-analyse-optimisation-tokens.py` (stdlib, ×2 idempotent) :
  - **(F)** garde ×3 modes rc=0 ; formes v3.50.0 tailles exactes (30 613 / 40 810 / 59 959 / 238 612 o) ; rapport task119 PASS 15/15 au disque ; rapport task118 11/11 ; baselines pré-P2-P8 miroir SHA-vérifiées (46 841 / 67 352 o).
  - **(M) Candidats O1-O8** (answer key DA2) : O1 condensation SKILL.md supplémentaire — mécanique P2-P8 épuisée (7 passes vérifiées : marge plafond ≤ 0,5 %, 7 sections ##, 3 pointeurs R4, used_at absent, §1.2bis migré) ; O2 condensation PM-INSTALL supplémentaire — marge DD ≤ 0,5 % + fast-path en tête + table §7 déplacée R4 (@historique/historiques-par-skill/install-ecosysteme.md) ; O3 retrait du CONTEXTE SYSTÈME embarqué — REJETÉ (auto-portance PM, conception) ; O4 condensation SHARED — gain voie normale = 0 (la garde ne lit pas SHARED ; le PMI embarque un dérivé déjà compté) ; O5 fast-path raccourci — bloc ≤ 2 500 o + quiet ≤ 30 tokens ; O6 disclosure — tables 21 682 tokens STRICTEMENT hors SKILL.md (à la demande) ; O7 reprise — 261 ≤ 800 (P5) ; O8 PM corpus — hors voie obligatoire (garde ne le lit pas).
  - **(P)** latences garde ×3 médianes < 1 s ET ≤ baseline task119 × 1,2 (42,8-43,0 ms → ≤ 51,6 ms) ; arbitres au vert (marqueur certification_verte, verifier-cw 17/17, P2-P8 53/53 — lecture seule).
  - **(R2)** golden master ×10 cibles SHA inchangées avant/après (lecture seule stricte — la certification N'EST PAS relancée par le harnais).
  - **Verdict global** : OPTIMISABLE ssi ≥ 1 candidat à potentiel > 0 sans contrainte violée ; sinon NON-OPTIMISABLE → branche SINON.
- Levier résiduel quantifié : la **persistance durable** de v3.50.0 au miroir (chaque réversion S3 future coûte ≈ 50 000 #token de réinstallation + chaîne de réapplication — ratio ×192 vs reprise) — réalisé précisément par la branche SINON (COMMIT + PUSH).

## G2 — Verdict + aiguillage de branche
- Rapport `download/rapport-task120-analyse-optimisation.json` + verdict. Branche SINON attendue (NON-OPTIMISABLE) → G3. Toute optimisation réellement détectée (branche ALORS) serait exécutée avec cascade KO-L004 complète + re-certification ×2 — non attendue au vu de l'état mesuré.

## G3 — Publication v3.50.0 (branche SINON — COMMIT + PUSH)
- Nouveau `scripts/task120-publication-v3500.py` (modèle task113-sync-depot.py — SHA-vérifié, idempotent ×2) :
  1. Fast-forward du miroir vers origin/main (1108d032) — `git merge --ff-only` (local sans commit propre, vérifié).
  2. **Réplication profil → dépôt `skills/`** : update-only (fichiers suivis au dépôt, contrepartie profil existante, SHA divergent → copie SHA-vérifiée) + ADD explicites (PM v3.50.0 238 612 o, @historique/prompts-maitres/gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md, @historique/historiques-par-skill/install-ecosysteme.md, nouveaux fichiers sous dossiers écosystème existants) + REMOVE explicite (PROMPT-MAITRE-GEN-PLAN-v3.49.0.md retiré du corpus @mon-ecosysteme/ — retrait R4, contrepartie @historique) + exclusions documentées (plateforme sandbox : ASR/LLM/TTS/VLM, mise-en-page, site-deploy — jamais publiés).
  3. **Scripts** : réplication des 35 fichiers hôte-seuls + update des divergents (exclusions : `__pycache__/`, `*.pyc`) — convention union du dépôt.
  4. **Livrables download/** : plans + rapports + clones + ANALYSE + PROMPTS-GENERIQUES + routage-dernier.json (exclusions documentées : `mon-ecosysteme_archive.zip` et `.zip.bak` — sceau d'intégrité hôte, redondant avec le corpus v3.50.0 publié).
  5. **journal-fails.md** : version hôte (sur-ensemble append-only) → dépôt.
  6. **Consignation worklog** : entrée `## [2026-12-06] Task 120 / suite 200` au worklog du DÉPÔT (fichier append-only du dépôt) + entrée format fil courant au worklog HÔTE (2 fichiers distincts — jamais de cp destructeur).
- **Arbitres fresh pré-commit** (convention suites 197bis/198 — « IMMÉDIATEMENT avant commit ») : dépôt `verify-correct-work.py` 16/16 + `task15-scan-jetons.py` rc=0 (anti-fuite jetons) ; hôte `verifier-cw-task117.py` 17/17 + `verifier-application-p2p8.py` 53/53 + marqueur certification_verte.
- **COMMIT** : auteur bigleon2 (convention historique VERMEERSCH Francois <40187102+bigleon2@users.noreply.github.com>), message conventionnel « Task 120 / suite 200 — … » (français, descriptif, trace directive, verdicts, parité).
- **PUSH** : `git push origin main` ; si rejet (push concurrent — précédent suite 197bis) : `git pull --rebase` sans conflit puis re-push. **Parité vérifiée post-fetch** : HEAD == origin/main.

## G4 — correct-work (projet) EN FIN de chaîne + clôture
- `scripts/verifier-cw-task117.py` 17/17 ALL PASS ×2 idempotent (arbitre correct-work du fil, post-push).
- Rapport final `download/rapport-task120-analyse-optimisation.json` complété (branche SINON exécutée, commit SHA, parité) ; consignation worklog ×2 (dépôt suite 200 + hôte) ; E8 verdict.

## Answer key mécanique (décisions critère/vérification)
| # | Décision | Critère | Vérification |
|---|---|---|---|
| DA1 | Périmètre = voies mesurées par task119, dérivées du disque (rapport JSON), jamais mémoire | rapport task119 PASS 15/15 lu et parsé | harnais F3/F5 |
| DA2 | Candidat OPTIMISABLE ssi gain > 0 sur voie réelle ET contraintes intactes (plafonds §2.2/DD, auto-portance, R4, P5) ET gain ≥ 5 % de la voie | chaque candidat noté potentiel/contraintes mécaniquement | harnais M1-M8 |
| DA3 | Verdict global = OPTIMISABLE ssi ≥ 1 candidat optimisable ; sinon branche SINON (COMMIT+PUSH) | computation sur la table des candidats | harnais verdict |
| DA4 | R2 — analyse strictement lecture seule (certification jamais relancée par le harnais) | golden master ×10 SHA avant = après | harnais R2, ×2 |
| DA5 | Performances gardées : garde ×3 médianes < 1 s ET ≤ baseline task119 × 1,2 | médianes mesurées ≤ 51,6 ms | harnais P1 |
