# Plan d'actions — Task 121 : tests gen-plan (redondances/perf), correct-work --bloc ., corrections différés, PUSH, clones

- **Skill de génération** : gen-plan v3.50.0 (chaîne É1-INSTALL → E1-E8)
- **Directive propriétaire** (trace 1a24a88856c78885, 5 items) : (1) tester le skill gen-plan — performances d'exécution optimales + zéro redondance inutile (ex : ré-exécution dans une même discussion) ; (2) correct-work (projet) --bloc . ; (3) corriger les différés consignés et les erreurs non bloquantes non corrigés ; (4) PUSH avec la clé propriétaire (usage transitoire, jamais persistée — KO-L009 levé par directive explicite) ; (5) clone-chat + clone-chat (ALL).
- **Classification** : Type 3 (vérification/outillage) — tests + corrections + publication + clonage.
- **Profil ressource** : NORMAL (disque, tokens, latences sous seuils §2.4 ; scan-jetons rc=0).
- **Routage É5-ROUTAGE** : verdict `COMPLEXE` (multi-composantes : harnais + correct-work + push authentifié + cascade clones) — série justifiée (dépendance conversationnelle forte, chaîne séquentielle).
- **É1-INSTALL** : garde --check rc=0 INSTALLE-REPARÉ (version-management restauré du miroir PUBLIÉ v3.50.0 — récidive S3 close à la racine, « Note racine » task120 confirmée) — 0 réinstallation PM INSTALL /1 (règle « jamais sinon »).
- **Horodatage plan** : 2026-12-06T09:05:00Z

## État du disque (KO-L003 — dérivé, jamais pré-écrit)

- HEAD miroir 72bfdd22 (commit publication Task 120, 439 chemins, **push en pendance** — fast-forward attendu) ; consignation suite 200 poussée via plugin (6b623368).
- Certification hôte : 6/6 PASS AVEC RÉSERVES (1 WARN S3 hérité) ; coherence 60/61 ; integrity 120/120 ; marqueur vert 08:15:54Z.
- Sweep propagate exécuté au G0 : 5 scripts alignés (en-têtes §0 stale), 0 skill.
- **Anomalie découverte É1** : `ensure-installed.py --quiet` (isolé) → rc=64 + dump `__doc__` complet (~2,3 Ko ≈ 600 tokens) — `--quiet` est un modificateur, pas un mode ; l'appel isolé tombe dans le chemin usage. Correctif prévu G3 : mode par défaut `--check` quand `--quiet` isolé (addition pure, chaîne `QUIET = "--quiet" in sys.argv` préservée verbatim — contrainte arbitre P2-P8 contrôle P5-P3 ligne 117).
- **Différés consignés** : (a) push git Task 120 — LEVÉ par la clé fournie (G4) ; (b) Flowith ré-émission login 1/1 restante — contingence présence propriétaire navigateur (2,5 min), logs /tmp disparus (non persistants) — documentée avec voie d'exécution, non exécutable de façon autonome.

## Groupes

- **G0** : golden master (scripts/golden-master-task121/avant-sha.txt) scellé APRÈS sweep ; plan + answer key + worklog PLAN-AFFICHE (présent document).
- **G1** : harnais `scripts/task121-tests-genplan.py` — tests F/M/P/R : garde idempotence en-session (3× --check, 0 réparation répétée), `--reinstall` no-op (protection « pas la première exécution »), `--check --quiet` 5 tokens ≤ 30 (P3), `--marqueur` sans lecture lourde, fast-path PM-INSTALL en tête (voie de ré-exécution courte 569 vs 10 202 tokens), garde sans lecture SHARED/PM corpus (présence seule), 0 bump en ré-exécution (aucun v3.51.x, journal-versions monovalué), propagate idempotent (SHA inchangés), reprise ≤ 800 (P5), latences garde (médianes < 1 s §1.17, seuil baseline ×1,2), arbitres verts ×2 idempotent, R2 golden master.
- **G2** : correct-work (projet) --bloc . — décomposition en blocs B1-B5 (items 1-5 de la directive), verdict par bloc, findings = différés + anomalie --quiet (journal-fails §1.18 FAIL-CLOSE).
- **G3** : corrections — (a) correctif `--quiet` isolé (substitution verrouillée B1, re-jeu garde ×3 modes + harnais + certification ×2 + arbitre P2-P8 + verifier-cw) ; (b) clôture pendance push (G4) ; (c) Flowith documenté honnêtement (contingence propriétaire, commande de relance consignée).
- **G4** : publication — sync profil→dépôt (fichiers modifiés/ajoutés, exclusions .zip/.bak + états runtime documentées), scan-jetons pré-commit rc=0, COMMIT (auteur bigleon2), **PUSH avec clé propriétaire transitoire** (GIT_ASKPASS éphémère, jeton JAMAIS écrit ni persisté — KO-L009), parité HEAD=origin/main attendue.
- **G5** : clone-chat + clone-chat (ALL) — clone n°4 (remplace n°3, mécanisme §5) + clones thématiques + index (v2.3.2).
- **G6** : clôture — correct-work final ×2 idempotent (verdicts par bloc tous PASS), commit+push de parité (clones + rapports), verdict E8 consigné, worklog.

## Answer key (décisions E1 vérifiables mécaniquement — schéma answer-key-template.md)

```yaml
decisions:
  - id: "EA1"
    criterion: "Performances d'exécution gen-plan optimales (garde médiane < 1 s, quiet ≤ 30 tokens, reprise ≤ 800 P5, skill ≤ 8000 tokens)"
    verification: "python3 scripts/task121-tests-genplan.py"
    source: "directive propriétaire item 1 (trace 1a24a88856c78885)"
    priority: "S1"
    status: "pending"
  - id: "EA2"
    criterion: "Zéro redondance inutile en ré-exécution (idempotence garde 0 réparation, --reinstall no-op, fast-path lu court, 0 bump, propagate 0 update, --quiet isolé 5 tokens)"
    verification: "python3 scripts/task121-tests-genplan.py (bloc REDONDANCES)"
    source: "directive propriétaire item 1 — ex. « pas la première exécution »"
    priority: "S1"
    status: "pending"
  - id: "EA3"
    criterion: "correct-work (projet) --bloc . exécuté bloc par bloc (B1-B5), verdict par bloc, corrections re-vérifiées"
    verification: "download/rapport-correct-work-task121-bloc.md + arbitres 16/16 + 17/17 + 53/53"
    source: "directive propriétaire item 2"
    priority: "S1"
    status: "pending"
  - id: "EA4"
    criterion: "Différés consignés et erreurs non bloquantes corrigés (ou contingence propriétaire documentée honnêtement)"
    verification: "journal-fails.md entrées fermées + rg '--quiet' rc=0 + git log push"
    source: "directive propriétaire item 3"
    priority: "S2"
    status: "pending"
  - id: "EA5"
    criterion: "PUSH exécuté avec la clé propriétaire (transitoire, jamais persistée) et parité finale HEAD=origin/main"
    verification: "git -C KNOWLEDGE-repo fetch origin && git rev-parse HEAD origin/main (égalité)"
    source: "directive propriétaire item 4 (KO-L009 levé explicitement)"
    priority: "S1"
    status: "pending"
```

## Verdict E8

À consigner en fin de chaîne (G6) aux horodatages couplés.
