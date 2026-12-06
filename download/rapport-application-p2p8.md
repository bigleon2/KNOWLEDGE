# Rapport correct-work — Projet « Application P2-P8 aux formes installées (cascade KO-L004) »

> Mode PROJET, bloc par bloc (v2.12.0) · correct-work v2.12.2 · 2026-12-05 · session web-543e5547
> Plan de vérification : `download/plan-actions-application-p2-p8.md` (gen-plan v3.50.0 installé — contrat §1.5 respecté, E8 PASS ×5 aux horodatages couplés 2026-12-05T09:40:06Z).
> Directive propriétaire trace 1a245924e61d7105 : « tout doit être modifié en suivant les protocoles et les règles de mon écosystème — vérifie que tout a été modifié en suivant les protocoles et les règles de mon écosystème » — la vérification de conformité est matérialisée par l'arbitre dédié `scripts/verifier-application-p2p8.py` (53 contrôles), exécuté ×2 idempotent.
> Arbitre answer-key-checker absent de la fermeture minimale installée (constat journalisé 2026-12-05T08:15Z, règle d'or n°1) — vérification mécanique par script local conforme au schéma answer-key-template.md (adaptation déjà appliquée au projet frère).

## Conformité protocoles (arbitre verifier-application-p2p8.py ×2 — 53/53 PASS)

| Protocole | Contrôles | Verdict |
|---|---|---|
| **B1 — substitutions verrouillées** | 12 éditeurs `scripts/p2-*.py`/`p6-*.py`/`p8-*.py` : verrou ABANDON SANS ÉCRITURE + comptage d'ancrage — 2 ABANDONs effectivement déclenchés en vol (ancres invalides détectées avant écriture, preuve du verrou) | PASS |
| **R2 — non-régression** | verdicts d'arbitres inchangés (certification ×2 identique), déclencheurs §A intacts, 0 section ## supprimée (7/7), frontmatter complet (check-tool-routing 7/7), 0 mention stale 3.10.0 | PASS |
| **R4 — une information une source** | entrée v3.49.0 migrée byte-identité journal-versions.md (SHA ligne 291fc10c…), PM v3.49.0 archivé @historique/prompts-maitres/gen-plan/ (SHA 51a07820… = golden master), table §7 originale verbatim @historique/historiques-par-skill/install-ecosysteme.md, table §1.2bis verbatim protocoles-detailles.md §hooks-patterns (SHA b08ed355…), champ `used_at` retiré (usage porté §3 + KB) | PASS |
| **KO-L004 — cascade** | PM v3.50.0 généré mécaniquement (generer-pm-skill.py — 1 841 lignes, version en tête, invariant §11 1200-1900 L) + SHARED v1.7.49 (P8) → v1.7.50 (recalibrage §6.1) + PM-INSTALL v1.10.10 (§2ter/§A.3/CTX dérivé « Extrait SHARED v1.7.50 ») + KB v3.50.0 + pin ECO_SKILLS 3.50.0 + ULTRA régénéré + sweep §0 (6+1 en-têtes) + propagate + archive rescellée round-trip 9 entrées (retrait v3.49.0 inscrit RETRAITS_SANCTIONNES, garde anti-perte 1 PM vérifié byte-identique) + 10 citations vives recalibrées (10 skills) | PASS |
| **KO-L003 — invariants dynamisés** | CORPUS_ATTENDU intact (9, comptage inchangé — aucune mutation de périmètre), retrait sanctionné documenté, drift correct-work v2.12.1→v2.12.2 résorbé (classe F5 Task 76), jamais ajuster la réalité (3 FAILs corrigés côté livrables, arbitres inchangés) | PASS |
| **P3/P5/P7 — additions** | `--quiet` (rc + verdict ~30 tokens) et `--marqueur` (MARQUEUR-CONCORDANT rc=0 en fin de chaîne) implémentés addition pure ; contingences grille-token explicites (reprise 300-800 / réinstallation ≈ 50 000) ; marqueur `scripts/verdict-installation.json` écrit par la certification (certification_verte=true, head_miroir=bd988fbc) | PASS |
| **P8 — normative** | SHARED §1.2 (bullet v1.7.49) + §3.2 (ligne v1.7.49) + PM-INSTALL fast-path tête + gen-plan §1.16 : toute demande d'installation passe par la garde É1-INSTALL, pipeline JAMAIS en direct sans rc≠0 | PASS |

## Blocs vérifiés

| Bloc | Livrables | Findings | Verdict |
|---|---|---|---|
| B1 gen-plan v3.50.0 | SKILL.md 46 841 → **30 610 octets** (< 30 Kio §2.2, décision DB) ; ensure-installed.py (--quiet + --marqueur, addition pure) ; grille-token.md (P5) ; journal-versions.md (migration R4) ; protocoles-detailles.md (§hooks-patterns R1/R4) | 1 FAIL initial (§1.2bis tables dupliquées passe 2) **intercepté par le verrou B1 avant écriture** — correction passe 4 (fusion des 2 tables) ; 2 FAILs E8 du plan corrigés (§1.18) ; 1 FAIL PEK (.md) corrigé | **PASS** |
| B2 SHARED v1.7.49→v1.7.50 | P8 §1.2/§3.2 (v1.7.49) ; recalibrage générateur v1.7.50 (§6.1 + révision + CTX PM-INSTALL dérivé) | 1 ABANDON B1 (pointeur §3.2 non unique — 6 occurrences) corrigé par ancrage précis | **PASS** |
| B3 PM-INSTALL v1.10.10 | 67 352 → **40 810 octets** (< 40 960, décision DD) ; fast-path P1+P8 en tête ; doublons §0/§1 fusionnés ; lignage → §7 ; §7 compacté 1 ligne/version (62 versions préservées) ; drift correct-work résorbé ; CTX dérivé SHARED v1.7.50 (contient désormais la règle P8 — propagation mécanique) | 2 FAILs rescellement archive (PM retiré non inscrit RETRAITS_SANCTIONNES — mécanisme canonique des cascades précédentes) corrigés : registre + SHA, garde anti-perte 1 PM vérifié, round-trip 9/9 | **PASS** |
| B4 garde + certification | certification ×2 : **CERTIFICATION COMPLÈTE — PASS AVEC RÉSERVES (6/6, 0 échec, 1 avertissement hérité S3 « historique B1 non cloné » — artefact historique propriétaire, sans rapport avec les présentes modifications)** ; garde rc=0 ×2 (`--quiet` : `{"verdict": "INSTALLE"}` ; `--marqueur` : MARQUEUR-CONCORDANT) ; arbitre conformité ×2 : 53/53 ALL PASS | version-management disparu 2× (volatilité sandbox L55-3) → AUTO-RÉPARATION garde (INSTALLE-REPARÉ rc=0, comportement canonique) | **PASS** |

## Answer key — statuts dérivés du disque (KO-L003)

| ID | Décision | Preuve d'exécution | Statut |
|----|----------|--------------------|--------|
| DA | Bump unique gen-plan 3.50.0 | frontmatter + KB `## gen-plan v3.50.0` + ECO_SKILLS `"3.50.0"` + PM v3.50.0 corpus (arbitre P4, 4 contrôles) | **verified** |
| DB | SKILL.md ≤ 30 720, 0 section supprimée | 30 610 octets ; 7 sections ## ; arbitre P2 | **verified** |
| DC | Garde intacte avant/après, schéma JSON inchangé | rc=0 ×2 avant ET après ; `--quiet` = rc+verdict seuls ; re-jeu ×2 (arbitre P5) | **verified** |
| DD | PM-INSTALL ≤ 40 960 + fast-path + P8 + invariant recalibré | 40 810 octets ; fast-path avant CONTEXTE SYSTÈME ; phrase P8 présente ; CORPUS_ATTENDU=9 intact ; integrity 120/120 | **verified** |
| DE | Cascade KO-L004 complète | PM généré + KB + ECO_SKILLS + ULTRA + sweep §0 + propagate + archive round-trip + @historique R4 + SHARED v1.7.50 + PM-INSTALL v1.10.10 (arbitre P3-P4, 20 contrôles) | **verified** |

## Détail des 5 étapes (projet)

- **Étape 1 — Plan d'actions** : plan écrit + answer key mécanique (criterion/verification ×5) + verdict E8 PASS ×5 aux horodatages couplés (check_plan_protocol) + worklog R5 PLAN-AFFICHE + bloc au chat — conforme §1.5/E7-DISP.
- **Étape 2 — Erreurs et omissions** : 7 FAILs découverts, tous corrigés avant fermeture d'étape (FAIL-CLOSE §1.18, journal-fails.md fermé) : 4× E8 plan (chaîne E7-DISP incomplète), 2× rescellement archive (retrait non sanctionné), 1× PEK sans extension ; + 2 ABANDONs de verrous B1 (ancre §5.4, pointeur §3.2) et 1 duplication §2.4 interceptée par les verrous — le mécanisme de garde a fonctionné ; + 5+5 citations vives recalibrées au fil des re-verdicts (KO-L004).
- **Étape 3 — Structure et conflits** : 0 section supprimée (7 ## du SKILL.md, structure §0-§7/§A du PM-INSTALL conservée) ; doublons §0/§1 du PM-INSTALL fusionnés (R4) ; tables compactées sans perte de ligne de version (62/62 dans §7).
- **Étape 4 — Interactions** : gen-plan v3.50.0 ↔ KB ↔ ECO_SKILLS ↔ PM corpus alignés (integrity 120/120, coherence §11 PASS) ; 10 skills dépendants recalibrés (citations vives) ; SHARED ↔ PM-INSTALL ↔ CTX dérivé cohérents (v1.7.50).
- **Étape 5 — Cohérence des raisonnements** : l'application suit la priorisation validée de l'analyse (P2-P8), la règle d'or n°4 (publication = propriétaire — aucune poussée distante, modifications locales sur le profil installé), la frontière R2-CACHE (le marqueur P7 est un raccourci, la preuve demeure la certification ×2), et la précision trace 1a21e38435b96641 (fermeture MINIMALE, voie complète réservée).

## Verdict final

| Contrôle | Résultat |
|---|---|
| Arbitre conformité protocoles ×2 (53 contrôles B1/R2/R4/KO-L004/KO-L003/P3/P5/P7/P8) | **ALL PASS ×2** (idempotent) |
| Certification complète ×2 (6 arbitres) | **PASS AVEC RÉSERVES ×2** (0 échec, 1 WARN S3 hérité) — verdicts identiques (R2) |
| Garde É1-INSTALL ×2 | rc=0 (INSTALLE) ; `--quiet` et `--marqueur` opérationnels (P3/P7 en réel) |
| FAILs fermés avant clôture (§1.18) | 7/7 fermés dans journal-fails.md |
| Décisions answer key DA-DE | 5/5 **verified** |

**Verdict global : PASS** (pire des verdicts de blocs = PASS ; 7 FAILs découverts corrigés immédiatement et re-vérifiés — journal-fails.md fermé).

## Réserves et suites (hors périmètre P2-P8)

1. **Publication dépôt** : les modifications portent le PROFIL INSTALLÉ local (règle d'or n°4) — la poussée vers `bigleon2/KNOWLEDGE` (sync KNOWLEDGE-repo + commit + push) est une décision du propriétaire (jamais l'agent, KO-L009) ; le sync union du bootstrap réalignera depuis main tant que le dépôt distant n'est pas mis à jour — la garde répare les formes depuis le miroir local : pour PÉRENNISER v3.50.0 côté dépôt, une tâche push dédiée est requise.
2. **PM-INSTALL à 40 810 octets** (marge 150 sous la cible 40 960 après refresh CTX v1.7.50) — la prochaine cascade ajoutera ~400 o au §7 : un toilettage §7 complémentaire sera nécessaire à la montée suivante.
3. **Avertissement hérité** : « historique B1 non cloné » (S3 plateforme, artefact propriétaire) — inchangé avant/après.
