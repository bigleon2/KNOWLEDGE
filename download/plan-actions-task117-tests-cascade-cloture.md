# Plan d'actions — Task 117 : cascade suivante + tests F+P + correct-work(projet) + clone-chat / clone-chat(ALL)

> gen-plan v3.50.0 · mode step · 2026-12-05 · session web-543e5547 · trace 1a245bbff4d81b01
> Directive propriétaire (5 items) : « effectue la prochaine cascade ; génère + teste (fonctionnel et performances) les éléments créés/modifiés dans cette requête et la précédente — vérifier leurs impacts sur les performances de l'écosystème, corriger leurs failles, optimiser leurs fonctionnements internes (prendre en compte ce qui a été modifié depuis la dernière réflexion) ; correct-work (projet) ; clone-chat ; clone-chat (ALL) ».
> Horodatage plan : 2026-12-05T11:05:00Z
> É1-INSTALL : rc=0, INSTALLE-REPARÉ (garde exécutée avant le plan — prompt conforme grammaire §A : passage direct É1-PROMPT-GATEWAY).
> É5-ROUTAGE : COMPLEXE 3/5 (multi_livrables, multi_domaines, tests) — skills : refactoring-test (évaluateur), harness-engineering (gardes), loop-engineering (arrêt par blocs), correct-work ; portée agents non requise (tout est outillage stdlib local — KO-L003).

## État d'entrée (reprise de contexte — KO-L003 disque)

- Requête précédente (P2-P8, Task 2) : CLÔTURÉE — gen-plan v3.50.0 (SKILL.md 30 610 o), PM-INSTALL v1.10.10 (40 810 o), SHARED v1.7.50, PM v3.50.0 corpus, KB v3.50.0, ECO_SKILLS 3.50.0, ULTRA régénéré, archive rescellée round-trip 9 entrées, 10 citations vives recalibrées, certification ×2 PASS 6/6, 7 FAILs fermés §1.18.
- Réserve n°2 du rapport P2-P8 : marge PM-INSTALL 150 o sous la cible 40 960 — TOUTE montée de version exige un toilettage §7 préalable (~400 o par ligne ajoutée).
- Réserve n°1 (publication dépôt) : décision propriétaire — HORS PÉRIMÈTRE (KO-L009, jamais de poussée distante par l'agent).
- Éléments de la requête COURANTE : harnais scripts/task117-tests-fp.py, livrables plan/tests/correct-work/clones.

## Groupes

| Groupe | Contenu | Sortie attendue |
|--------|---------|-----------------|
| G0 Ouverture | présent plan + answer key + verdict E8 + worklog PLAN-AFFICHE | chaîne E7-DISP complète |
| G1 Tests F+P | harnais `scripts/task117-tests-fp.py` (pattern task114 réutilisé, stdlib, idempotent ×2) : (F) garde ×3 modes, formes v3.50.0/v1.10.10/v1.7.50, KB/ECO_SKILLS/PM/ULTRA, archive round-trip, citations vives sans stale, arbitre conformité 53 contrôles ; (P) latence garde --quiet vs --check ×5, empreinte sortie --quiet ≈ 30 tokens vérifiée mécaniquement, gains poids gen-plan (46 841 → 30 610) et PM-INSTALL (67 352 → 40 810), routage < 1 s (§1.17), temps certification/integrity | rapport JSON + verdict |
| G2 Corrections | tout FAIL découvert → correction méthode B1 (substitutions verrouillées) avant fermeture ; optimisations internes mesurées si pertinentes | FAIL-CLOSE §1.18 satisfait |
| G3 Cascade | « la prochaine cascade » : chaîne KO-L004 vérifiée à l'état courant (KB/ECO_SKILLS/PM/ULTRA/sweep/archive/citations) ; si modifications effectives de formes en G2 → montée + cascade complète (toilettage §7 PM-INSTALL PRÉALABLE — réserve n°2) ; sinon cascade de CONFIRMATION (re-certification ×2, archive round-trip, propagate idempotent) — verdict honnête journalisé | dérivés à jour + certification |
| G4 Clôture projet | correct-work (projet) bloc par bloc (5 étapes) + rapport ; worklog ; bloc récapitulatif chat | rapport cw + verdict final |
| G5 Clonage | clone-chat (clone complet de la discussion — cache sémantique clone antérieur + delta P2-P8/Task 117) ; clone-chat (ALL) : table thèmes + un clone par thème + index récapitulatif + faits transverses | clones + index dans download/ |

## Answer key (5 décisions)

| ID | Décision | Vérification exécutable | Priorité |
|----|----------|------------------------|----------|
| TA | La cascade de l'étape part d'un état KO-L004 vérifié (aucune dérive héritée) : si 0 modification effective de forme en G2, cascade de CONFIRMATION idempotente (certification ×2 identique, archive round-trip inchangée) — jamais de bump de version sans modification | certification-complete.py ×2 verdicts identiques + guardes rc=0 ×2 + rapport cascade (statut explicite) | S1 |
| TB | Le harnais teste les éléments créés/modifiés aux requêtes précédente (P2-P8) ET courante, état disque courant (KO-L003 — « depuis ta dernière réflexion » : v3.50.0/v1.10.10/v1.7.50/marqueur P7/--quiet/--marqueur) | scripts/task117-tests-fp.py exécuté ×2, rc=0, rapport download/rapport-task117-tests-fp.json | S1 |
| TC | Les performances sont MESURÉES (temps réels ×5 médiane, octets réels, tokens estimés sorties/4) et comparées aux baselines d'avant P2-P8 (46 841 o / 67 352 o) — jamais estimées à la main | rapport JSON section perf avec valeurs numériques + cibles | S1 |
| TD | Tout FAIL est corrigé AVANT fermeture (§1.18) par méthode B1 ; les optimisations ne touchent QUE le fonctionnement interne testé (R2 — verdicts d'arbitres inchangés) | journal-fails.md fermé + re-jeu harnais rc=0 + certification ×2 inchangée | S1 |
| TE | clone-chat complet + (ALL) : ≥ 1 clone par thème + index récapitulatif avec faits transverses, noms `<sujet>-clone-theme-<slug>-<date>.md`, union {clones} ∪ {index} ≈ faits clés (v2.3.1) ; le clone complet couvre TOUTES les sessions de la discussion (bootstrap → Task 117) | ls download/*clone-theme* + index + checks 9/9 des clones (check 9) | S1 |

Réponse mécanique (arbitre E8) :

```yaml
- criterion: "TA — cascade au bon état, confirmation ou propagation honnête"
  verification: "certification-complete.py ×2 verdicts identiques + ensure-installed --check --quiet rc=0 ×2 + rapport cascade G3 (statut CONFIRMATION ou PROPAGATION explicite)"
  source: "disque (KO-L003)"
  priority: S1
- criterion: "TB — harnais sur périmètre modifié récent"
  verification: "python3 scripts/task117-tests-fp.py rc=0 ×2 + rapport download/rapport-task117-tests-fp.json synthèse fail=0"
  source: "re-jeu ×2 (idempotence)"
  priority: S1
- criterion: "TC — performances mesurées avec baselines"
  verification: "rapport-task117-tests-fp.json : clés perf avec valeurs numériques réelles + gains gen-plan/PM-INSTALL comparés à 46841/67352 octets"
  source: "disque (KO-L003)"
  priority: S1
- criterion: "TD — FAIL-CLOSE §1.18 satisfait"
  verification: "journal-fails.md : aucune entrée ouverte à la clôture + re-jeu harnais rc=0 + certification ×2 verdicts identiques (R2)"
  source: "disque (KO-L003)"
  priority: S1
- criterion: "TE — clones complets + thématiques + index"
  verification: "download/ : 1 clone complet + N clones theme-* + 1 index themes-index ; index cite table thèmes + faits transverses + tailles"
  source: "disque (KO-L003)"
  priority: S1
```

## Protocole de conformité

- Méthode B1 pour toute édition de forme (substitutions verrouillées, ABANDON sans écriture) ; R2 (verdicts d'arbitres inchangés — le harnais est un ÉVALUATEUR, il ne mute pas les formes) ; R4 (une information une source) ; KO-L003 (invariants dérivés du disque) ; KO-L004 (cascade avant certification) ; FAIL-CLOSE §1.18 ; KO-L009 (aucune poussée distante) ; règle d'or n°6 (français exclusif).
- Le harnais suit le pattern canonique task114-tests-fp.py (réutilisation, zéro duplication) ; seule la sortie rapport est écrite.

## Verdict E8

Verdict E8 : PASS (arbitre check_plan_protocol.py — P1 plan, P2 answer key 5 décisions, P3 worklog R5, P4 PLAN-AFFICHE ; P5 consigné à la présente ligne) · Horodatage vérifié : 2026-12-05T11:05:00Z
