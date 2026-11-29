# RAPPORT — IMPLÉMENTATION DE LA RECOMMANDATION T4 — TASK 29

> **Date** : 2026-11-29 · **Trace directive** : 1a2264508bc0ffdd · **Skill mobilisé** : gen-plan (exécution de plan)
> **Objet** : « implémente d'abord la recommandation T4 » — recommandation n°1 du §6 du rapport d'analyse `download/analyse-idee-prompt-negatif-clone-chat-20261129.md` (directive 1a2263f8002afc81) : clore les 4 écarts du test T4 par une règle d'attribution des faits transverses.
> **Cible mesurable** : T4 (couverture clone complet → production (ALL)) de 66/70 à **70/70**, sans régression (R2) de la batterie Task 27.

---

## VERDICT

**IMPLÉMENTÉ ET PROUVÉ — clone-chat v2.3.1 (PATCH), T4 = 70/70 COUVERTURE INTÉGRALE, batterie 76/76 PASS ×2, intégrité dépôt 120/120, verify-correct-work 16/16, scan jetons rc=0.**

## 1. Ce qui a été implémenté (v2.3.1 — amendement §1.12.1)

**Règle d'attribution des faits transverses** (SKILL.md §1.12.1, volet `--theme`) : à l'exécution de `(ALL)`, tout fait clé de la discussion (commit, suite worklog, trace_id, artefact, version, cron…) n'appartenant au périmètre d'AUCUN thème — constaté par écart entre le clone complet et l'union des clones thématiques — est attribué à l'**index (ALL)**, carte globale de la discussion, dans une section dédiée « Faits transverses » avec preuve d'ancrage ≥2 (R4).

Gardes posées :
1. l'union {clones thématiques} ∪ {index} doit couvrir l'intégralité des faits clés du clone complet (cible : zéro fait perdu) ;
2. un fait transverse n'est JAMAIS injecté dans un clone thématique (contamination check 9(a), cache §1.13 byte-stable préservé) ;
3. aucun fait inventé hors ancrage (R4, preuve ≥2) ;
4. le thème « transverse » explicite demeure une variante documentée — l'index est la voie par défaut ;
5. le clone complet reste le seul instantané canonique (garde §1.12.2 inchangée).

## 2. Cascade exécutée (leçon flux C6 — tout dans le même commit)

| Artefact | Changement |
|---|---|
| `skills/clone-chat/SKILL.md` (hôte + dépôt, SHA identiques) | v2.3.0 → **v2.3.1** : frontmatter, description additive, §1.12.1 règle d'attribution, §1.12.3 index élargi (récapitulatif + faits transverses), §6 convention |
| `skills/KNOWLEDGE.md` (hôte + dépôt) | Entrée KB `## clone-chat v2.3.1` + description additive + calibration Task 29 |
| `scripts/check-ecosysteme-integrity.py` (hôte + dépôt) | Invariant ECO_SKILLS clone-chat → 2.3.1 (commentaire KO-L004) |
| `download/mon-ecosysteme_archive.zip` (hôte + dépôt) | Rescellement des 2 piliers divergents (KNOWLEDGE.md + arbitre intégrité), round-trip OK, parité hôte/dépôt |
| `scripts/task27-generer-clones-theme.py` (hôte + dépôt) | Générateur (ALL) : section « Faits transverses (v2.3.1 §1.12.1) » dans l'index — 4 faits, chacun avec preuves ≥2 ; en-tête index actualisé (trace Task 29) |
| `download/clone-session-web-220878ed-clone-themes-index-20261129.md` | Régénéré : + section Faits transverses ; les 7 clones thématiques REGENERÉS IDENTIQUES (SHA inchangés — R2 prouvé) |
| `scripts/task27-tests-clone-chat.py` (hôte + dépôt) | Arbitre recalibré : union T4 = 7 clones + index (production complète de (ALL), §1.12.3) ; +2 checks (présence de la section, présence des 4 faits avec preuves) ; verdict T4 différencié COUVERTURE INTÉGRALE ; garde de repli ECARTS_T4_CLASSES conservée (tout écart inexpliqué = FAIL) ; version skill attendue 2.3.1 |

## 3. Les 4 écarts T4 clos (portés par l'index)

| Fait | Nature | Traitement v2.3.1 |
|---|---|---|
| commit `99318bba` | ancrage narratif T0 fenêtre 15 (suite 174) — chaîne git globale | index, preuves : clone complet §1bis + worklog suites 173-174 |
| `suites 179-181` | formulation canonique plurielle (§1bis, ligne git-pendances) vs « suite 179 » singulier dans les clones | index, preuves : clone complet §1bis + worklog suites 179-181 |
| `scripts/cw-task19-projet-report.json` | artefact du thème caches-semantiques CLÔTURÉ (§1-§3 byte-stables §1.13 — enrichissement interdit) | index, preuves : clone complet §2 + disque |
| `verify-correct-work.py` | arbitre correct-work v2.12.2 (recalibrage commit 8a0eae0c) — sert à toutes les tâches, y compris transverses | index, preuves : clone complet §2/§3 + disque |

## 4. Preuves mécaniques (re-jeux réels)

- **Batterie Task 27 recalibrée : 76/76 PASS ×2** (74 checks d'origine + 2 nouveaux) — RC 0 aux deux passes ;
- **T4 : COUVERTURE INTÉGRALE 70/70** — zéro écart, zéro fabrication (réciproque : 9 détails historiques de périmètre tous traçables au corpus de cache 20261128 ou au worklog) ;
- **Idempotence §1.12.3/§1.13 : re-jeu ×2 des générateurs → SHA identiques ×8** ; les 7 clones thématiques inchangés byte-à-byte par rapport à la génération Task 27 (R2 : aucune rétrogradation) ;
- **Intégrité dépôt : 120/120 PASS** (manifeste `scripts/ecosysteme-integrity.json` régénéré) ; hôte 119/120 — seul écart préexistant : version-management absent du profil MINIMALE (hors périmètre, inchangé par la présente montée) ;
- **verify-correct-work : 16/16 PASS** ; **task15-scan-jetons : rc=0, 0 jeton réel** (3 644 fichiers) ;
- **Parités hôte/dépôt : SKILL.md, KNOWLEDGE.md, arbitre intégrité, gabarit theme-template, scripts task27 ×4, archive — SHA identiques**.

## 5. Non-régression de l'analyse (rapport 1a2263f8002afc81)

- Le NO-GO « prompt négatif » demeure : la contamination reste zéro (check 9(a) ×7), aucun besoin mesuré ;
- La recommandation n°2 (phrase de garde mono-source au §0 du theme-template) n'est PAS implémentée — la directive du jour (« d'abord la recommandation T4 ») ne porte que sur la n°1 ; la n°2 reste en file, optionnelle ;
- La recommandation n°3 (protocole de sécurité : re-jeu de la batterie + idempotence ×2 + parité avant commit/push) est appliquée ci-dessus et en reste le protocole permanent.

## 6. Observations consignées (hors périmètre, aucune action)

1. `skills/@historique/historiques-par-skill/clone-chat.md` n'a pas été tenu à jour pour les montées 2.1.0→2.3.1 (précédent des Tasks 18/19/21/25 — fichier hors des contrôles mécaniques) — pendance documentaire si le propriétaire le souhaite ;
2. Le PM corpus `@mon-ecosysteme/PROMPT-MAITRE-CLONE-CHAT-v2.0.2.md` demeure en retrait de la forme installée (R2 anti-rétrogradation : la forme certifiée installée fait foi — état inchangé depuis la Task 25, certification 6/6).

## 7. Séquencement

- Directive du jour (1a2264508bc0ffdd) : CLOSE par le présent rapport.
- Régularisation jointe : le rapport d'analyse Task 28 (1a2263f8002afc81), produit mais non consigné, est committé ce tour avec sa suite worklog 183 ; la présente implémentation porte la suite 184.
- File d'attente inchangée après ce tour : 1a2261864690fd21 — ① installation écosystème via PM INSTALL épinglé 673382bc sur profil local → ② gen-plan (step) : relire dernier clone + fin de discussion, continuer le plan où arrêté.
