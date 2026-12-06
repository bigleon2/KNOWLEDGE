# CLONE THÉMATIQUE — Tests F+P et économie #token mesurée (sessions 5, 8, 9 — Task 117/118/119)

> **Clone parent** : mon-ecosysteme-task121-clone-2026-12-06.md (clone n°4 — source canonique multi-thèmes)
> **Périmètre** : sessions 5/8/9 — harnais tests fonctionnels+performances, vérification de l'économie de tokens sur contenu réel.

## §0 — Garde mono-source

Ce clone couvre UNIQUEMENT le thème « tests-economie-tokens ». Toute demande hors périmètre → clone complet (clone parent).

## Faits clés du thème

- **Task 117 (session 5 : plan E8 PASS, trace 1a245bbff4d81b01 ; session 8 : exécution)** : harnais `scripts/task117-tests-fp.py` — 23/23 PASS ×2 idempotent : garde ×3 modes, formes v3.50.0, KB/ECO_SKILLS/PM/ULTRA, archive round-trip 9/9, arbitre 53/53, réapplication déterministe 30 613 o ; perf garde 39-44 ms, --quiet 5 tokens, gains mesurés −34,6 % / −39,4 % ; cascade de CONFIRMATION TA (AUCUN bump) ; clones (ALL) ×5 + index ; correct-work 17/17 en fin.
- **Task 118 (session 9, trace 1a24a478765056b9)** : harnais `scripts/task118-tests-fp-precedente.py` — 11/11 ×2 : idempotence propre des 4 éditeurs/restaurateurs (SHA byte-identiques), 6 clones présence+en-têtes, identité d'état golden 15/15, latences éditeurs 21-34 ms ; FAIL découvert (en-tête §0 stale version-management restauré du miroir APRÈS certification → cascade marqueur rouge) corrigé 1 ligne → chaîne verte.
- **Task 119 (session 9, trace 1a24a523d014cc21)** : harnais `scripts/task119-verif-economie-tokens.py` — 15/15 ×2, méthode tokens = octets // 4, baselines CONTENU RÉEL depuis `git show bd988fbc:…` (SHA golden vérifiés) :
  - SKILL.md : 11 710 → 7 653 tokens (−34,6 % — exact revendication)
  - PM-INSTALL : 16 838 → 10 202 tokens (−39,4 %)
  - fast-path : lecture courte 569 vs voie ancienne 16 838 tokens (−96,6 %)
  - garde --quiet : 5 tokens (≤ 30 P3) ; reprise 261 ≤ 800 (P5) ; ratio vs réinstallation ≈ 50 000 : ×192 ; disclosure R4 21 682 tokens à la demande (l'ancien SKILL.md portait les tables intégrales — vérifié).
- **CONCLUSION** : l'économie #token des modifications P2-P8 est VRAIMENT EFFECTIVE et MESURÉE — chaque revendication vérifiée sur contenu réel SHA-ancré (source du périmètre d'analyse task120).

## Livrables persistés (disque)

`download/plan-actions-task117-tests-cascade-cloture.md`, `scripts/task117-tests-fp.py`, `download/rapport-task117-tests-fp.json`, `scripts/task118-tests-fp-precedente.py`, `download/rapport-task118-tests-fp-precedente.json`, `scripts/task119-verif-economie-tokens.py`, `download/rapport-task119-verif-economie-tokens.json`, golden masters task118/119.
