# Plan d'actions — Task 122 : tests PM-INSTALL + E1-INSTALL (performances optimales, zéro redondance via gen-plan), correct-work --bloc ., différés, PUSH, clones

- **Skill de génération** : gen-plan v3.50.0 (chaîne É1-INSTALL → E1-E8, mode step)
- **Directive propriétaire** (trace 1a24a99a24fa9241, 5 items) : (1) tester — en utilisant toutes les disciplines nécessaires — **PM-INSTALL et E1-INSTALL** afin de vérifier que leurs performances lors de leur exécution **via gen-plan** sont optimales et qu'ils n'effectuent pas de redondances inutiles durant leur exécution (ex. : lorsque ce n'est pas la première fois qu'ils sont exécutés via gen-plan dans une discussion) ; (2) correct-work (projet) --bloc . ; (3) corriger les différés consignés et les erreurs non bloquantes non corrigés ; (4) PUSH avec la clé propriétaire (usage transitoire, jamais persistée — convention Task 121) ; (5) clone-chat + clone-chat (ALL).
- **Classification** : Type 3 (vérification/outillage) — tests + corrections + publication + clonage.
- **Profil ressource** : NORMAL (disque, tokens, latences sous seuils §2.4 ; scan-jetons rc=0 attendu pré-commit).
- **Routage É5-ROUTAGE** : verdict `COMPLEXE` (multi-composantes : harnais multi-cibles + correctif garde + correct-work + push authentifié + cascade clones) — série justifiée (dépendance conversationnelle forte, chaîne séquentielle).
- **Disciplines mobilisées** : loop-engineering (harnais, graders, idempotence ×2, critère 2e passage consécutif), harness-engineering (golden master G0, gardes, timeouts), refactor-guard (R2 non-régression, zéro-régression, delta borné sur cible correctif), memory-engineering (isolation de contexte : chaque contrôle auto-contenu), spec-driven-development (answer key mécanique FA1-FA5), script-reviewer/correct-py (normes PEP 8 du harnais).
- **É1-INSTALL** : garde --check rc=0 INSTALLE-REPARÉ (1er passage — version-management restauré du miroir **PUBLIÉ** v3.50.0, forme sweepée v1.7.50 : récidive S3 close à la racine, note racine task120 confirmée) puis INSTALLE (2e passage, 0 réparation — one-shot) — 0 réinstallation PM INSTALL /1 (règle « jamais sinon »).
- **Horodatage plan** : 2026-12-06T09:10:00Z

## État du disque (KO-L003 — dérivé, jamais pré-écrit)

- Miroir KNOWLEDGE-repo : HEAD=origin/main=**89f5305e** (parité publiée — suite 201 clôture Task 121 poussée post-14a63864) ; workdir propre.
- Certification hôte : 6/6 PASS AVEC RÉSERVES (1 WARN S3 hérité) ; marqueur vert ; P2-P8 53/53 ; verifier-cw 17/17 (Task 121).
- **Anomalies candidates découvertes à É1 (analyse du code de la garde, à confirmer par le harnais G1)** :
  - **A1 (voie normale, quantifiée)** : `etat()` lit `skills/KNOWLEDGE.md` (263 592 o) **DEUX FOIS** par invocation (comptage `kb_entrees` ligne 142, regex `skills_kb_manquants` ligne 148) — 263 Ko lus pour rien à CHAQUE `--check`, donc à chaque exécution É1-INSTALL via gen-plan. Cible directe de « zéro redondance inutile ».
  - **A2 (cosmétique, non bloquante)** : ligne 311 `m = BASE_MARQUEUR = Path(...)` — affectation morte (`BASE_MARQUEUR` jamais utilisé, nom résiduel).
- **Différés consignés** : (a) Flowith ré-émission login 1/1 restante — contingence présence propriétaire navigateur (2,5 min), voie d'exécution déjà consignée journal-fails 09:38Z — NON exécutable de façon autonome (règle présencée), à documenter honnêtement ; (b) aucune pendance push ouverte (parité 89f5305e) — le PUSH de la présente chaîne publie la suite 202.

## Groupes

- **G0** : golden master `scripts/golden-master-task122/avant-sha.txt` (cibles : garde, PM-INSTALL, SKILL.md gen-plan, PM corpus, SHARED, KB, verdict-installation.json, journal-versions — la garde = cible correctif contrôlée delta-borné, chaîne P5-P3 ligne 117 verbatim) ; plan + answer key + worklog PLAN-AFFICHE (présent document).
- **G1** : harnais `scripts/task122-tests-pm-e1.py` — contrôles F/R/M/P/R2g :
  - **PM-INSTALL** : fast-path tête (ligne 12, ≤ 800 tokens, instruction « NO-OP immédiat / ne pas relire »), P8 verbatim (« JAMAIS exécuté en direct sans verdict rc≠0 »), CTX embarqué UNIQUE (1 bloc §0 — pas de table dupliquée), auto-portance (dépend CTX embarqué, 0 lecture SHARED externe), cohérence croisée gen-plan §1.16 ↔ fast-path (garde à toute invocation, rc=0 → no-op), émission no-op voie gen-plan = garde --quiet (24 o ≤ 30 P3).
  - **E1-INSTALL** : fonctionnel ×4 modes (--check/--check --quiet/--marqueur/--reinstall no-op), redondances (idempotence 3× consécutifs 0 append worklog — « pas la première fois dans une discussion », one-shot repair propriété : 2e passage INSTALLE sans réparation, 0 bump v3.51, réparation depuis miroir PUBLIÉ = forme sweepée), mesures (reprise ≤ 800 P5, fast-path vs intégral), performances (latences médianes ≤ seuil 51.6 ms task120), lecture KB **1 seule fois** (contrôle A1 — instrumentation du harnais), arbitres verts ×2.
- **G2** : correct-work (projet) --bloc . — blocs B1-B5 (items 1-5), findings = A1/A2 + différés, verdict par bloc (rapport `download/rapport-correct-work-task122-bloc.md`).
- **G3** : corrections — (a) **correctif A1** : lecture unique de KNOWLEDGE.md réutilisée (addition pure, sémantique identique, chaîne arbitre P5-P3 ligne 117 verbatim préservée, delta borné) + re-jeu garde ×4 modes + harnais + certification ×2 + arbitre P2-P8 + verifier-cw ; (b) **correctif A2** : suppression affectation morte ; (c) Flowith documenté honnêtement (contingence, commande de relance déjà consignée).
- **G4** : publication — sync profil→dépôt (fichiers modifiés/ajoutés de la chaîne, exclusions documentées), scan-jetons pré-commit rc=0, COMMIT (auteur bigleon2, suite 202), **PUSH avec clé propriétaire transitoire** (GIT_ASKPASS éphémère, jeton JAMAIS écrit/echoé/persisté — KO-L009), parité HEAD=origin/main attendue.
- **G5** : clone-chat + clone-chat (ALL) — clone n°5 (remplace n°4, mécanisme §5, 12 sessions) + clones thématiques + index (v2.3.2).
- **G6** : clôture — correct-work final ×2 idempotent, verdict E8 consigné aux horodatages couplés, worklog suite 202.

## Answer key (décisions E1 vérifiables mécaniquement — schéma answer-key-template.md)

```yaml
decisions:
  - id: "FA1"
    criterion: "PM-INSTALL performant via gen-plan : fast-path ≤ 800 tokens en tête, P8 verbatim, CTX unique embarqué, no-op voie gen-plan = garde --quiet ≤ 30 tokens"
    verification: "python3 scripts/task122-tests-pm-e1.py (bloc PM-INSTALL)"
    source: "directive propriétaire item 1 (trace 1a24a99a24fa9241)"
    priority: "S1"
    status: "pending"
  - id: "FA2"
    criterion: "E1-INSTALL optimal et zéro redondance en ré-exécution (idempotence 3× 0 append, one-shot repair, --reinstall no-op, 0 bump, latences ≤ 51.6 ms, KNOWLEDGE.md lu 1 seule fois par invocation)"
    verification: "python3 scripts/task122-tests-pm-e1.py (bloc E1-INSTALL — contrôle A1 post-correctif G3)"
    source: "directive propriétaire item 1 — ex. « pas la première exécution via gen-plan dans une discussion »"
    priority: "S1"
    status: "pending"
  - id: "FA3"
    criterion: "correct-work (projet) --bloc . exécuté bloc par bloc (B1-B5), verdict par bloc, corrections A1/A2 re-vérifiées"
    verification: "download/rapport-correct-work-task122-bloc.md + arbitres 53/53 + 17/17 + certification 6/6 ×2"
    source: "directive propriétaire item 2"
    priority: "S1"
    status: "pending"
  - id: "FA4"
    criterion: "Différés consignés et erreurs non bloquantes corrigés (A1 lecture double, A2 affectation morte — ou contingence propriétaire documentée honnêtement : Flowith)"
    verification: "rg 'kb.read_text' garde = 1 occurrence + journal-fails.md entrées Task 122 fermées"
    source: "directive propriétaire item 3"
    priority: "S1"
    status: "pending"
  - id: "FA5"
    criterion: "PUSH exécuté avec la clé propriétaire (transitoire, jamais persistée) et parité finale HEAD=origin/main"
    verification: "git -C KNOWLEDGE-repo fetch origin && git rev-parse HEAD origin/main (égalité)"
    source: "directive propriétaire item 4 (KO-L009, convention Task 121 G4)"
    priority: "S1"
    status: "pending"
```

## Verdict E8

À consigner en fin de chaîne (G6) aux horodatages couplés.
