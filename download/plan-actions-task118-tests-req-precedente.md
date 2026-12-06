# Plan d'actions — Task 118 : tests F+P des éléments de la requête précédente (trace 1a24a478765056b9)

**Horodatage E7-DISP** : 2026-12-06T07:38:15Z — verdict E8 en fin de chaîne.

## Contexte (dérivation disque, KO-L003 — mémoire supposée interdite)
- Garde É1-IMPORT exécutée en tête : rc=0, INSTALLE-REPARÉ — **0 réinstallation PM INSTALL /1** (règle permanente « jamais sinon »).
- État disque : profil intégralement à l'état v3.50.0 post-réapplication (SKILL.md 30 613 o ; corpus 9 entrées byte-exact ; integrity 120/120 ; harnais existant 23/23 PASS ×2).
- Éléments créés/modifiés lors de la requête précédente (session 8, traces 1a24a314fea8000d / 1a24a37555125d15) :
  1. `scripts/task117-restauration-corpus.py` — restauration corpus depuis archive scellée
  2. `scripts/task117-recalibrations.py` — pin ECO_SKILLS + citations vives + sweep §0
  3. `scripts/task117-registre-contingences.py` — registre retraits + contingences P5
  4. `scripts/task117-garde-p3-p7.py` — garde `--quiet` / `--marqueur` + écriture verdict
  5. `scripts/task117-tests-fp.py` — harnais F+P (23 contrôles)
  6. `scripts/task117-clone-all.py` — clones (complet + 5 thématiques + index)
  7. `scripts/verifier-cw-task117.py` — arbitre correct-work (17 contrôles)
  8. Formes : SKILL.md condensé, PM v3.50.0, PM-INSTALL v1.10.10, SHARED v1.7.50, KB v3.50.0, garde ×3 modes, 6 clones download/

## Groupe 0 — Golden master avant (R2)
- SHA-256 des cibles mutables : corpus 9 entrées, SKILL.md, KB, ensure-installed.py, certification-complete.py, clones download/.

## Groupe 1 — Génère : harnais étendu v2 (addition pure, B1)
- Nouveau `scripts/task118-tests-fp-precedente.py` — angles morts du harnais existant :
  - (F) idempotence propre des 4 éditeurs/restaurateurs ×2 (SHA byte-identiques)
  - (F) arbitre correct-work `verifier-cw-task117.py` rc=0
  - (F) 6 clones présents, non vides, en-têtes conformes
  - (P) latence par script (médiane ×3, cible < 60 s chacun)
  - (P) latence suite d'arbitres écosystème (integrity, certification, verify-cross)
  - (P) identité d'état avant/après = 0 régression (R2)

## Groupe 2 — Test ×2 + corrections/optimisations
- Re-jeu ×2 idempotent ; tout FAIL → correction conforme FAIL-CLOSE §1.18 (journalisation) puis re-verdict honnête ; toute latence hors seuil → optimisation interne du script concerné (sans changer ses verdicts — R2).

## Groupe 3 — Clôture
- Rapport `download/rapport-task118-tests-fp-precedente.json` ; entrée worklog ; SHA après → preuve de non-régression.

## Answer key mécanique (décisions critère/vérification)
| # | Décision | Critère | Vérification |
|---|---|---|---|
| D1 | Harnais v2 en addition pure (aucune mutation d'arbitre existant) | SHA scripts arbitres inchangés | comparaison SHA avant/après |
| D2 | Idempotence ×2 des 4 éditeurs/restaurateurs | SHA des cibles byte-identiques après re-jeu | golden master G0 vs G3 |
| D3 | Cibles de latence | chaque script < 60 s ; suite arbitres < 120 s | médianes mesurées rapport |
| D4 | Tout FAIL → FAIL-CLOSE §1.18 | journal-fails entrée fermée, verdict honnête | journal + re-verdict |
| D5 | correct-work (projet) EN FIN de chaîne | arbitre rc=0 ×2 | sortie ×2 idempotente |
