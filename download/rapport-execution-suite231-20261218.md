# Rapport d'exécution — suite 231 : correctif gen-plan « plan d'actions non généré / non affiché » en mode step (v3.51.0)

> Session web-220878ed, chat 11059801, trace 1a2858844aba21c1 — 2026-12-18 — plan : download/plan-suite231-20261218-garde-entree-step-genplan.md (E8 PASS, arbitre check_plan_protocol.py P1-P5 5/5).

## 1. Constat mécanique (dérivation disque — KO-L003, règle d'or n°5)

- Demande propriétaire : « je viens de m'apercevoir que "gen-plan (step)" ne génère ou n'affiche pas son plan d'actions, trouve pourquoi et corrige ce problème ».
- Dernier fichier plan de `download/` : 2026-11-29 (`plan-task32-pendences-differes.md`) ; dernier marqueur `PLAN-AFFICHE` au worklog : Task 52 (2026-12-12). Depuis, 8 suites exécutées (223-230) sans AUCUN plan ni affichage.
- Suites 226 et 230 pourtant invoquées en mode step : ni fichier plan, ni bloc récapitulatif, ni fenêtre native, ni marqueur — le symptôme déclaré est confirmé mécaniquement.

## 2. Causes racines

- **RC1 — faille de spécification** : le déclencheur §A step v3.50.0 (« enchaînement autonome des groupes séquentiels du plan d'actions ») PRÉSUPPOSE un plan existant ; aucune clause n'exigeait la génération E1-E8 préalable quand les `<instructions>` arrivent sans plan courant. L'affichage E7-DISP n'était exigé qu'à la finalisation d'un plan créé, jamais comme condition d'ENTRÉE du mode step.
- **RC2 — activation/routage** : dans les sessions fraîches (reprise par résumé de continuation), gen-plan n'est pas exposé par le routeur de skills de la plateforme (fichier présent sur disque, absent de la liste des skills invocables — constaté aussi pour gen-link et correct-work) : le protocole ne s'exécute que si l'agent lit `skills/gen-plan/SKILL.md` — ce que rien ne garantissait.

## 3. Correctif v3.51.0 — garde d'entrée du mode step

- §A step : sans plan courant valide ⇒ E1-E8 complet D'ABORD — plan E7 écrit `download/` + E7-DISP intégral AFFICHÉ (bloc récapitulatif au chat + fenêtre native + marqueur PLAN-AFFICHE au worklog + verdict E8 aux horodatages couplés) AVANT l'ouverture du premier groupe ; AUCUN groupe ne s'exécute tant que le plan n'a pas été affiché dans la session courante ; puis enchaînement inchangé (correct-work(groupe)/(projet) — v3.22.0/v3.44.0).
- Variante d'écriture « gen-plan (step) » (espace) reconnue au même rang que « gen-plan(step) » (§A + read_when + description) — l'usage réel du propriétaire.
- §5.5 résumé + `references/protocoles-detailles.md` **Extension v3.51.0** intégrale (directive verbatim, constat, RC1/RC2, correctif normatif 4 points dont la garde anti-dérive d'activation : toute invocation portant « gen-plan » engage la lecture de la forme installée AVANT exécution) + clause `references/regles-or.md` + `evals/trigger_evals.json` 16 cas (+1 variante espace).
- Non-régression R2 : additions pures ; portes de validation toujours exclusives au mode step-ok (v3.45.0) ; blocs R4 byte-identité non touchés ; budget P2 respecté (SKILL.md 30 695 octets < 30 720).

## 4. Vérifications mécaniques exécutées

- Éditions chirurgicales assert count==1, 2 arbres (`skills/` hôte + `KNOWLEDGE-repo/skills/`) — parité cmp 5 fichiers OK ; idempotence ×2 (re-jeu = no-op/SKIP).
- YAML frontmatter valide (2 arbres) ; `check_plan_protocol.py --selftest` 7/7 ; arbitre E7-DISP du présent plan : **PASS P1-P5 5/5**.
- Cascade KO-L004 : PM v3.51.0 généré mécaniquement (`generer-pm-skill.py --generate gen-plan --delta scripts/delta-genplan-v3510.json`, 1 842 lignes, couverture sections OK) + SHARED v1.7.51 + PM-INSTALL v1.10.12 recalibrés ; dates générées normalisées 2026-12-17 → 2026-12-18 (horloge sandbox en retard d'un jour — date autoritaire) ; PM v3.50.0 archivé R4 byte-identité `@historique/prompts-maitres/gen-plan/` (2 arbres, SHA identiques) ; KB « ## gen-plan v3.51.0 » + calibration ; `@historique/historiques-par-skill/gen-plan.md` ligne v3.51.0 + version vivante recalibrée (lag v3.48.0 résorbé) ; README corpus révision v2.1.23.
- FAIL-CLOSE (§1.18) résorbé : pins ECO_SKILLS recalibrés (gen-plan 3.51.0 + rattrapage gen-link 1.0.0→2.1.0, drift suites 229/230 — KB gen-link portée v2.1.0, leçon flux C6 ré-appliquée) ; re-scellement archive canonique v2.2 (9 entrées, round-trip OK, retrait sanctionné PM v3.50.0 documenté) ; lignes vives 9 disciplines v3.50.0→v3.51.0 (18 recalibrages, 2 arbres) ; sweep §0 v1.7.50→v1.7.51 (2 arbres).
- **Certification finale : 6/6 — PASS AVEC RÉSERVES (0 échec, 3 avertissements non bloquants consignés)** : verify-cross 177/177 ×2, verify-correct-work 16/16, check-ecosysteme-integrity **122/122** (0 FAIL), test-coherence-interactions 61/64 (0 FAIL), check-tool-routing 7/7.

## 5. Preuve vivante (le symptôme corrigé, exécuté en réel sous v3.51.0)

La présente suite 231 a été exécutée SELON le protocole corrigé : plan d'actions généré et AFFICHÉ AVANT l'exécution — fenêtre native ouverte au début (point 6, v3.39.0), bloc récapitulatif au chat (point 5), marqueur PLAN-AFFICHE au worklog (point 4), verdict E8 aux horodatages couplés (point 3), answer key D001-D005 (point 2), plan écrit dans `download/` (point 1) — la chaîne E7-DISP complète que les suites 226/230 n'avaient pas produite.

## 6. Non-régression

Aucun fichier antérieur modifié hors périmètre gen-plan (famille) + recalibrages cascade documentés ; v3.50.0 conservée R4 (entrée migrée byte-identité au journal-versions.md + PM archivé @historique) ; artefacts des suites antérieures inchangés ; ULTRA non touché (aucun pin de version gen-plan — vérifié 0 occurrence).

## 7. Livrables et diffusion

- Skill : gen-plan v3.51.0 (2 arbres hôte/dépôt, cmp identiques) + PM v3.51.0 + PM v3.50.0 archivé + KB + pins + archive d'intégrité rescellée.
- Plan d'exécution : `download/plan-suite231-20261218-garde-entree-step-genplan.md` (E8 PASS) ; rapport : `download/rapport-execution-suite231-20261218.md` (le présent fichier).
- Worklog : suite 231 (2 côtés, parité cmp OK, marqueur PLAN-AFFICHE).
- Push GitHub MCP bigleon2/KNOWLEDGE **commit 39a6c86d** : SKILL.md v3.51.0 + trigger_evals.json + le présent rapport ; protocoles-detailles.md / regles-or.md / journal-versions.md + corpus (PM v3.51.0, SHARED v1.7.51, PM-INSTALL v1.10.12, KB, README, historiques) + pins arbitres + archive d'intégrité + propagation §0 v1.7.51 (124 SKILL.md) = **pendance push** (budget contexte de session), intégralement consignées au **commit local 5a1e3eb1** du miroir (re-jeu exact à la suite suivante) ; ligne commits sha-agnostique ; worklog distant conventionnellement maintenu au point suite 224.
- Scripts de la suite (idempotents) : `scripts/suite231-{worklog,parite-worklog,correction,ajustement-p2,cascade,pins,lignes-vives}.py` + `scripts/delta-genplan-v3510.json`.

## Pendance constatée (honnêteté, règle d'or n°5)

Le tableau « Famille GEN-PLAN » de `@historique/historiques-par-skill/gen-plan.md` ne portait pas les lignes v3.46.0-v3.50.0 (lag hérité des montées précédentes — la ligne v3.51.0 l'atteste en note ; journal-versions.md du skill fait foi pour le lignage intégral). Pendances propriétaire-seul reconduites (n°1 CRITIQUE révocation/rotation PATs ×8, n°3 Flowith, n°5 GIF).
