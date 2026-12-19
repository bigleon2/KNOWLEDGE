# CLONE THÉMATIQUE « gen-plan-suite236 » — Session web-220878ed · trace 1a28d0b1049e1f3d

> §0bis — Garde mono-source : ce clone couvre UNIQUEMENT la directive suite 236 (PMs + WARNs). Toute demande hors périmètre → orienter vers le clone complet `clone-session-web-220878ed-suite236-complet-20261218.md`, zéro improvisation hors ancrage.

## §0 — Règle zéro
FRANÇAIS exclusif · « mon skill X » = skills/X/SKILL.md · éditions count==1 · idempotence ×2 · $FACON2 = (cohérent, optimisé et fonctionnel).

## §1 — Chronologie (directive suite 236, trace 1a28d0683553b4d5)
- Requête verbatim : « regénère mes PMs. / correct-work. / corrige tous les WARM, les différés consignés et toutes erreurs non bloquantes. »
- D001 garde É1-INSTALL : INSTALLE-REPARÉ rc=0 (1,727 s). D002 plan plan-suite236-20261218-pms-correctwork-warns.md affiché (D001-D008, G1-G5, horodatage 2026-12-18T16:40:00+01:00, Verdict E8 PASS) — PLAN-AFFICHE, garde-plans PASS.
- G1 : --generate all NO-OP ×2 par design (4/4 COHERENT) ; --refresh-ctx NO-OP ×2 (SHARED v1.7.52 / PM-INSTALL v1.10.13) — régénération = no-op déterministe quand SKILL.md v == PM v.
- G2 : W1 arbitre patché (skip c==a auto-références, py_compile OK) ; W2 clone-chat + gen-link >= v2.1.0 (KB+YAML, optionnel) ; W3 livraison-garantie + gen-link >= v2.1.0 (KB+YAML) ; re-verdict coherence 60 PASS / 0 WARN / 1 FAIL (FAIL = archive périmée — rescellement v2.5 à exécuter).
- Restant : rescellement + re-verdicts (G2 clôture), G3 scanner différés, G4 correct-work 16/16, G5 worklog+push (PAT n°2).

## §2 — Fichiers/Artefacts
scripts/test-coherence-interactions.py (patché) · skills/KNOWLEDGE.md (2 lignes Dépend de enrichies) · skills/clone-chat/SKILL.md + skills/livraison-garantie/SKILL.md (blocs dependencies +1 entrée chacun) · download/plan-suite236-20261218-pms-correctwork-warns.md · scripts/interactions-report.json (re-verdict 0 WARN).

## §3 — Décisions
- Auto-références KB = artefact d'analyse → ignorées par l'arbitre (justification : un skill n'est pas son propre utilisateur ; le nom dans une parenthèse est de la prose).
- Usages réels déclarés réciproquement : ajout gen-link >= v2.1.0 aux deux skills consommateurs (optionnel pour clone-chat).
- Versions des skills INCHANGÉES (déclarations de métadonnées, pas de changement de contrat).
- Rescellement impose re-verdicts ×2 après chaque édition piliers.

## §3.5 — Drifts
| Avant | Après |
|---|---|
| 3 WARN coherence (asymétries héritées suite 233) | 0 WARN (déclarées/ignorées) |
| Auto-référence gen-link ← gen-link = WARN | ignorée par design arbitre |

## §4 — Instructions de reprise
1. `python3 scripts/task-f5-seal-archive-v25.py` → rc=0
2. Re-verdicts ×2 : coherence (0 WARN/0 FAIL), integrity (122/122), cross (100 %), tool-routing (PASS)
3. G3 : task101-scan-differes.py → 0_DIFFERE_CORRECTABLE ; lister n°3 Flowith + n°5 GIF (propriétaire-seul)
4. G4 : verify-correct-work.py → 16/16
5. G5 : worklog suite 236 + commits atomiques + push PAT n°2 + main==origin/main

## §5 — Auto-clonage
Thème 1/3 du mode ALL ; index = clone-session-web-220878ed-suite236-themes-index-20261218.md.
