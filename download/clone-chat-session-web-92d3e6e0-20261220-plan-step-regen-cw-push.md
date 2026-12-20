# CLONE THÉMATIQUE — PLAN STEP RÉGÉNÉRÉ — Reproduction KPS, tests photo, conversion identique parente (web-92d3e6e0)

> **Date du clone** : 2026-12-20
> **Mode** : `clone-chat (ALL)` — v2.3.2
> **Thème** : Régénération du plan gen-plan STEP + CW projet + PUSH (slug : plan-step-regen-cw-push)
> **Périmètre** : suites 197-198 (2026-12-04, traces 1a24236a2f5d1d09 · 1a2421f825a60695)
> **Preuves du périmètre (≥2)** : worklog l. 360-376 · plan-task38 régénéré + brouillon FAIL conservé · rapport-cw-task38-projet.md 8/8 · journal-fails (E8 FAIL 1/5)
> **Projet global** : clone complet de référence clone-chat-session-web-92d3e6e0-20261220.md
> **Version clone-chat** : 2.3.2

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session. Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document. Ne jamais utiliser le verbe « conserver » — tout est à recréer.

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème plan-step-regen-cw-push. La reprise GLOBALE exige le clone complet ou `clone-chat (ALL)` — ce clone thématique ne remplace jamais l'instantané canonique.

**Garde mono-source (v2.3.2)** : toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | Reproduction du full stack (193-196) | clone thématique reproduction-kps-converter |
| 2 | Comparatif (199-200) | clone thématique comparatif-kps-parente |
| 3 | Tests photo (201-203) | clone thématique tests-fonctionnels-photo |
| 4 | Conversion identique parente (204-207) | clone thématique conversion-kps-identique-parente |
| 5 | Garde É1-INSTALL, parité (transverses) | clone complet §3.3 + index |

---

## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

Le propriétaire a exigé que le plan d'actions soit élaboré ET exécuté via gen-plan en mode STEP. L'arbitre check_plan_protocol a FAILé le brouillon existant (1/5 : answer key sans criterion/verification, jamais journalisé, PLAN-AFFICHE hors entrée, horodatages absents) → régénération conforme E8 PASS 5/5 scellée AVANT exécution, puis chaîne G1-G3 : ancrage + arbitres, recalibrage chirurgical du scanner task101 (faux positifs de la garde), harnais correct-work projet 8/8, consignation ×2 et PUSH final par voie plugin avec parité VIDE post-fetch. Leçon fondatrice consignée au journal-fails : « un plan non scellé E8 est un brouillon — jamais exécutable ».

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-12-04 19:30 | Task 38 / suite 197 — ouverture | Verdict E8-DISP FAIL 1/5 du brouillon → régénération STEP scellée |
| 2 | 2026-12-04 19:50 | Task 38 / suite 198 — clôture | Chaîne G1-G3 exécutée · CW 8/8 · PUSH parité VIDE |

### §1.3 Détail par session

**Suite 197** : garde É1-INSTALL INSTALLE rc=0 (check only) ; plan régénéré par groupes SANS porte (v3.45.0) : G1 ancrage scellé (#token 800) · G2 journal-fails FAIL-CLOSE + recalibrage scanner (#token 1 500) · G3 harnais + consignation + PUSH (#token 2 500) ; état disque dérivé : 7 OPEN résorbables par adjudication corrigée ; HEAD local ≠ origin/main (consignation Task 37 jamais répliquée) → achèvement PUSH exécutable G3.
**Suite 198** : G1 E8 PASS 5/5 + arbitres frais AU VERT · G2 adjudication append-only + scanner +1 règle (4 édits count==1 sur règles sœurs + 6 cas selftest dont 1 contre-cas) → re-scan 0_DIFFERE_CORRECTABLE rc=0 · G3 harnais verifier_cw_task38.py B1-B8 PASS 8/8 (re-jeus ×2 + ×1 post-clôture, commit b0e460bb) + consignations ×2 + commits ×2 + PUSH voie plugin incluant la consignation Task 37 jamais répliquée, parité VIDE, HEAD réaligné.

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

Aucun — mobilisés : gen-plan v3.49.0 (E8/E13, chaîne sans porte), correct-work v2.12.2 (§1.18 FAIL-CLOSE).

### §2.2 Scripts créés ou modifiés (thème)

| Script | Description | Preuve |
|--------|-------------|--------|
| scripts/verifier_cw_task38.py | Harnais CW projet B1-B8 | PASS 8/8, re-jeus ×3 |
| scripts/task101-scan-differes.py | +1 règle d'adjudication, 6 cas selftest | selftest 48/48 rc=0 |

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| download/plan-task38-regeneration-step-cw-differes-push.md | ~3 Ko | Plan régénéré E8 PASS 5/5 |
| download/plan-task38-cw-differes-push.md | ~2 Ko | Brouillon FAIL (preuve de la dérive corrigée) |
| download/rapport-cw-task38-projet.md | ~4 Ko | Rapport CW 8/8 + pendances reconduites |
| KNOWLEDGE-repo/journal-fails.md | append | Entrée E8 FAIL (NON-BLOQUANT, FAIL-CLOSE) |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | « Le plan doit être élaboré avec gen-plan mode STEP » | Brouillon existant non conforme | Régénération E8 + leçon journalisée |
| 2 | PUSH avec la clé | Consignation Task 37 non répliquée | Voie plugin, parité VIDE |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | Brouillon plan non exécutable | P2-P5 manquants (pas d'answer key criterion/verification, pas de journalisation) | Régénération complète E8 PASS 5/5 | Leçon « plan non scellé = brouillon » |
| 2 | Faux positifs scanner | Trace de garde hors gabarits | +1 règle d'adjudication | 0_DIFFERE_CORRECTABLE |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Garde check_plan_protocol | AVANT exécution de tout plan | FAIL 1/5 détecté avant action |
| Éditions chirurgicales | count==1 sur règles sœurs + contre-cas selftest | Recalibrage scanner |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | INVERSION | Brouillon plan « CW différés + PUSH » accepté | Rejeté (FAIL 1/5) → plan régénéré STEP | suite 197 | worklog l. 362 | Directive gen-plan STEP |

---

## §4 — INSTRUCTIONS DE REPRISE DU THÈME

### État courant du sous-projet

CLOSE — plan Task 38 exécuté intégralement, scanner recalibré, harnais 8/8, PUSH parité VIDE, leçons consignées.

### Prochaine étape exécutable

Aucune (CLOSE) — le gouvernance STEP est la convention durable : tout nouveau plan suit le protocole E8 (cf. plans Task 39-41).

### Fichiers à reconstruire en priorité

1. **download/plan-task38-regeneration-step-cw-differes-push.md** — le plan conforme de référence
2. **scripts/task101-scan-differes.py** — scanner recalibré (selftest 48/48)
3. **download/rapport-cw-task38-projet.md** — preuve 8/8

---

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone est auto-référentiel SUR SON PÉRIMÈTRE : reprise par ce clone, croissance par ré-exécution `clone-chat (plan-step-regen-cw-push)` à la clôture du sous-projet, carte des thèmes par `clone-chat --theme`, canon absorbé par le clone complet.

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
