# Écosystème Knowledge — Architecture & Guide de référence

> **Date** : 2026-10-12
> **Version** : 2.1.22
> **Architecture** : v2.2 — SHARED v1.7.37 — Contexte Système 3 niveaux
> **Révision v2.1.24 (2026-12-18, suite 233 — trace 1a289bc1c0924be5 : tests $FACON2 gen-plan 100 %, correctifs structurels FL-1/FL-2 du bootstrap consolidé v1.10.8 [étape 0 SEEDS-FIRST + préflight stash], gen-plan v3.52.0→v3.53.0, PM v3.53.0 généré mécaniquement, PM v3.51.0 archivé @historique/prompts-maitres/gen-plan/ R4, SHARED / PM-INSTALL recalibrés par le générateur, pin ECO_SKILLS 3.53.0, 5 lignes vives disciplines, KB gen-plan v3.53.0, historiques-par-skill gen-plan append + gen-link.md créé, drift gen-link dépôt 1.0.0→2.1.0 rattrapé [garde R2 débloquée — installation pipeline 68 étapes, corpus 9 fichiers, archive v2.5 round-trip]). Précédent — **Révision v2.1.23 (2026-12-18, suite 231 — montée gen-plan v3.50.0→v3.51.0, KO-L004 v1.1.0, directive propriétaire trace 1a2858844aba21c1 : « gen-plan (step) ne génère ou n'affiche pas son plan d'actions, trouve pourquoi et corrige ce problème »)** : garde d'entrée du mode step — sans plan courant valide ⇒ E1-E8 complet D'ABORD + E7-DISP intégral AFFICHÉ (bloc récapitulatif au chat + fenêtre native + marqueur PLAN-AFFICHE au worklog + verdict E8) AVANT l'ouverture du premier groupe, jamais d'exécution d'un plan non affiché ; variante espace « gen-plan (step) » reconnue ; PM v3.51.0 généré mécaniquement (delta verrouillé scripts/delta-genplan-v3510.json, couverture sections OK — WARN §0 mineur consigné), PM v3.50.0 archivé @historique/prompts-maitres/gen-plan/ (R4 byte-identité) ; SHARED v1.7.51 / PM-INSTALL v1.10.12 recalibrés par le générateur ; KB gen-plan v3.51.0 + pin ECO_SKILLS 3.51.0 ; historiques-par-skill append (ligne v3.51.0). Précédent — **Révision v2.1.22 (2026-11-09, Task 84 G3 — session web-ecef7f80, directive propriétaire trace 1a1bed51ccaf78f1 « continue »)** : gen-plan v3.41.0→v3.42.0 (INSCRIPTION SOCLE n°56 agent-engineering — SHARED §7 [définition + registre] v1.7.37 + gen-plan §1.6/§3, pendance P1 Task 83 éteinte ; PM v3.42.0 généré mécaniquement, delta verrouillé scripts/delta-genplan-v3420.json) ; SHARED v1.7.37 ; PM-INSTALL v1.9.14 ; propagation §0 v1.7.37 ; PM v3.41.0 archivé R4 @historique (sceau f0a44d495519c3df…) ; KB gen-plan v3.42.0 + KB n°56 mobilisation déclarée + pin ECO_SKILLS 3.42.0 ; ULTRA régénéré.
> **Révision v2.1.21 (2026-11-08, Task 78/79 G1 — session web-ecef7f80, directive propriétaire trace 1a1bbf9f403a2865 « génère le plan du Task "règle de sondage borné" »)** : gen-plan v3.40.0→v3.41.0 (RÈGLE DE SONDAGE BORNÉ — PM v3.41.0 généré mécaniquement, delta verrouillé scripts/delta-genplan-v3410.json) ; SHARED v1.7.36 (recalibrage croisé générateur — écart au plan D006 consigné) ; PM-INSTALL v1.9.13 ; propagation §0 v1.7.36 (119 skills + 185 scripts + 4 agents, convergée 0/0/0) ; PM v3.40.0 archivé R4 @historique (sceau 8fa129f9…) ; KB gen-plan v3.41.0 + pin ECO_SKILLS 3.41.0 ; ULTRA régénéré ×2 (SHA 1eb7269eb078…).
> **Révision v2.1.20 (2026-11-08, Task 77 G2 — session web-ecef7f80, directive propriétaire trace 1a1ba66f3aff26e9 « vérifie que mon écosystème te permet de lancer 4 commandes en parallèle »)** : gen-plan v3.39.0→v3.40.0 (PROTOCOLE D'ÉMISSION PARALLÈLE — PM v3.40.0 généré mécaniquement, delta verrouillé scripts/delta-genplan-v3400.json) ; SHARED v1.7.35 ; PM-INSTALL v1.9.12 ; PM v3.39.0 archivé R4 @historique (sceau 918bc692…) ; KB gen-plan v3.40.0 + pin ECO_SKILLS 3.40.0 ; ULTRA régénéré.
> **Révision v2.1.19 (2026-11-08, Task 72 G1 — session web-ecef7f80, directives propriétaire « Chantier R1 : re-curation progressive disclosure de gen-plan » [trace 1a1b79af6dcff4c5] + complémentaires 1a1b7b297b7b4975 (skill re-curation implémenté d'un script — plan Task 72) et 1a1b7fe1c7238e8d (fenêtre native AFFICHE-PLAN))** : gen-plan v3.38.0→v3.39.0 (**re-curation progressive disclosure R1** — 9 blocs déplacés R4 byte-identité vers references/ [journal-versions · regles-or + leçons KO · disciplines-mobilisation · protocoles-detailles] + append contingences grille-token.md, résumés NOUVEAUX inline ; SKILL.md 104,0 → 29,95 Kio [−71,2 % #token, CRITIQUE → INTERMÉDIAIRE] ; E7-DISP point 6 « fenêtre native » : la fenêtre des étapes du plan s'affiche via le mécanisme natif de l'agent dédié à ce rôle [Z.ai : liste de tâches TodoWrite/TodoRead] au début de l'exécution du plan d'actions + mise à jour à chaque fin d'étape — canal supplémentaire, points 4/5 et garde P1-P5 inchangés) ; PM v3.39.0 généré mécaniquement KO-L004 (delta verrouillé scripts/delta-genplan-v3390.json — §1.8/§1.9/§1.12/§1.16 → résumés compacts miroirs du SKILL.md, intégraux reportés in extenso en §9.7-§9.10, aucune duplication intra-PM, §9.2 grille-token à jour), v3.38.0 archivé `@historique/prompts-maitres/gen-plan/` (mv byte-identité R4, SHA scellé §5 README @historique — 50 PMs) ; SHARED v1.7.34 / PM-INSTALL v1.9.10 recalibrés (générateur) ; propagation §0 v1.7.34 (69 skills + 173 scripts + 2 agents, contenu stable au re-jeu — 0 divergence SHA) ; ULTRA régénéré ×2 idempotent (SHA 02bf6601…) ; KB gen-plan v3.39.0 + pin ECO_SKILLS 3.39.0 ; sweep citations 9 skills ; arborescence §2 recalibrée (GEN-PLAN v3.35.2→v3.39.0 — lag hérité résorbé) ; archive re-scellée v2.3 (corpus 9/9 + piliers 6/6). Précédent — **Révision v2.1.18 (2026-11-07, Task 60 G2 — session web-c30e6506, directive propriétaire « fais en sorte qu'à partir de maintenant lorsque j'appellerai un de mes skills ou un de mes agents, alors mon écosystème comprendra que je veux parler d'un de mes skills ou un de mes agents se trouvant à la racine de mon dossier skills/ et non pas ceux se trouvant dans @PM-SKILLS/ »)** : **règle canonique de désambiguïsation** — toute référence du propriétaire à « mon skill X »/« mon agent X » désigne la forme installée à la racine `skills/X/SKILL.md`, JAMAIS le prompt maître du corpus `@mon-ecosysteme/` ; SHARED v1.7.27 (§0 Principes fondamentaux + §1.2 — les PMs sont des spécifications générées mécaniquement KO-L004, les skills installés sont les formes exécutables et installables — règle d'or n°8 rappelée) ; propagation §0 v1.7.27 (propagate-context **v2.0.8** : ligne « Référence canonique skill/agent » dans les 3 blocs L2/L3/L3_INNER + résorption du lag L3_BLOCK_INNER resté v1.7.24 au bump v2.0.7 + correction du motif de remplacement scripts qui laissait des lignes pendantes — 68 skills + 150 scripts + 2 agents, idempotent ×2) ; en-tête Architecture porté SHARED v1.7.8→v1.7.27 (lag hérité résorbé — cohérence avec la chaîne) ; rappel lignage des renommages : « PM skills/ » → « @PM-SKILLS/ » (Task 49, v2.1.15) → « @mon-ecosysteme/ » (Task 52 — garde PM-INSTALL §3.5 v1.9.0 « 0 déploiement @PM-SKILLS/ »). Précédent — **Révision v2.1.17 (2026-11-06, directive langue française — session web-c30e6506, gen-plan : « tu me réponds à nouveau en chinois, fais en sorte que la règle "parle-moi toujours en français" soit intégrer dans mon skill "gen-plan" et dans mon écosystème pour que tu ne réponds plus en chinois à l'avenir. »)** : gen-plan v3.35.0→v3.35.1 (**renforcement règle d'or n°6** — langue française dès le PREMIER mot de toute session, reprise ou continuation : la langue d'un résumé de continuation, de métadonnées de canal ou d'un message utilisateur ne dérive jamais la réponse ; règle AUSSI portée par le §0 SHARED — propagation écosystème) ; PM v3.35.1 généré mécaniquement KO-L004 (delta verrouillé scripts/delta-genplan-v3351.json, révision B1), v3.35.0 archivé `@historique/prompts-maitres/gen-plan/` (git mv byte-identité R4, SHA ff0e091e…) ; SHARED v1.7.24 (§0 ligne langue aux Principes fondamentaux + §6.1) / PM-INSTALL v1.9.2 ; propagation §0 v1.7.24 (propagate-context v2.0.6 : 116 skills + 150 scripts + 4 agents, idempotent ×2, patterns 3-4 lignes) ; ULTRA régénéré ; KB gen-plan v3.35.1 + pin ECO_SKILLS 3.35.1 ; 9 lignes vives disciplines recalibrées ; sceaux README @historique (49 PMs) ; arborescence §2 recalibrée (GEN-PLAN v3.35.1) ; en-tête Version porté 2.1.15→2.1.17 (cohérence avec la chaîne). Précédent — **Révision v2.1.16 (2026-11-05, Task 52 — session web-c30e6506, gen-plan, directive propriétaire « avant de continuer vérifie que mon écosystème est encore installé (si mon écosystème doit-être installé alors la lecture de PM SHARED doit-être faite et lorsque que mon écosystème sera installé alors génère à nouveau le plan d'action via mon skill gen-plan) et fais en sorte que cette vérification devienne automatique (…) lorsque mon skill gen-plan est appelé après une coupure. »)** : gen-plan v3.34.0→v3.35.0 (**règle d'or n°9** — vérification automatique de l'installation de l'écosystème à toute invocation post-coupure : piliers + arbitre integrity ; absent/endommagé → lecture intégrale PM SHARED → réinstallation PM-INSTALL voie directe → certification arbitres → re-génération du plan [règle d'or n°2 + KO-L005]) ; hook E1-RES étendu (quatrième vérification préalable) ; PM v3.35.0 généré mécaniquement KO-L004 (delta verrouillé scripts/delta-genplan-v3350.json), v3.34.0 archivé `@historique/prompts-maitres/gen-plan/` (git mv byte-identité R4, SHA ac9de174…) ; SHARED v1.7.23 / PM-INSTALL v1.9.1 ; propagation §0 v1.7.23 ; ULTRA régénéré ; KB gen-plan v3.35.0 + pin ECO_SKILLS 3.35.0 ; arborescence §2 recalibrée (GEN-PLAN v3.35.0). Précédent — **Révision v2.1.15 (2026-11-04, Task 49 — session web-c30e6506, gen-plan(step), directive propriétaire « fais en sorte que ceux soient toujours mes skills (avec le "skill.md") qui soient installés par PM INSTALL et non pas leur prompt maitre dans "PM skills/" qui soient installés (fais en une règle d'or de mon écosystème.) » + « renomme le dossier "PM skills/" en "@PM-SKILLS/", puis adapte mon écosystème à ce changement. » + « teste PM INSTALL. »)** : gen-plan v3.33.1→v3.34.0 (**règle d'or n°8** — PM INSTALL installe exclusivement les formes installées `skills/<skill>/`, jamais les prompts maîtres — garantie mécanique : garde post-installation dans l'installateur, PM-INSTALL §3.5) ; PM v3.34.0 généré mécaniquement KO-L004 (delta verrouillé `scripts/delta-genplan-v3340.json`), v3.33.1 archivé `@historique/prompts-maitres/gen-plan/` (git mv byte-identité R4, SHA 01a57da5…) ; SHARED v1.7.22 / PM-INSTALL v1.9.0 (codification règle d'or n°8 + contrôle §3.5 + §A.1 hors-périmètre) ; **renommage `skills/PM skills/` → `skills/@PM-SKILLS/`** (git mv, 107 dossiers — le préfixe @ aligne le dossier sur la convention d'exclusion des outils : propagation §0 et arbitres ignorent les dossiers @) + générateur `p2-prompt-maitre.py` adapté + miroirs périmés rafraîchis (incohérence d'époque v3.28.1 vs v3.33.1 résorbée) ; propagation §0 v1.7.22 (115 skills + 147 scripts + 4 agents, idempotent ×2) ; ULTRA régénéré ; KB gen-plan v3.34.0 + pin ECO_SKILLS 3.34.0 ; arborescence §2 recalibrée (GEN-PLAN v3.26.0→v3.34.0 — lag résorbé ; PM-INSTALL v1.9.0). Précédent — **Révision v2.1.14 (2026-10-24, cascade gen-plan v3.26.0 — session web-f90062ce)** : leçons de la vérité source PM INSTALL intégrées à gen-plan (philosophie #4 dégradation gracieuse + règle d'or n°5 anti-aspirant) ; PM GEN-PLAN v3.26.0 généré mécaniquement KO-L004 (delta 6 substitutions, 1495 L), v3.25.0 archivé R4 mv byte-identité (SHA cc6cdcdf…) ; SHARED v1.7.13 / PM-INSTALL v1.8.6 recalibrés ; propagate v1.7.13 ; KB recalibrée. Précédent — **Révision v2.1.13 (2026-10-24, cascade SG7.4 Task B2 — session web-f90062ce, GO propriétaire)** : gen-plan v3.24.0→v3.25.0 (re-matérialisation de la structure hiérarchique du mode step — directive propriétaire 2026-10-23 jamais publiée dans la lignée distante [travail local non poussé, analyse B2], restaurée sur GO ; réconciliée avec la parallélisation par défaut v3.24.0 — couches orthogonales organisation/lecture vs exécution) ; PM GEN-PLAN v3.25.0 généré mécaniquement (delta verrouillé 7 substitutions), v3.24.0 archivé @historique/prompts-maitres/gen-plan/ (git mv byte-identité R4, SHA 31ed1a52… scellé index §5) ; SHARED v1.7.12 / PM-INSTALL v1.8.5 (recalibrage mécanique) ; KB 39 entrées (+ cahier-des-charges v1.0.0 restaurée + agent-prompt-engineering v1.0.1 inscrite — trous de synchronisation analyse B2 résorbés) ; SYNC v1.5.5, ULTRA régénéré ; propagate §0 v1.7.12 (106 skills + 110 scripts + 2 agents, idempotent ×2) ; arborescence §2 recalibrée ; note : écart hérité documenté — l'en-tête Version était resté à 2.1.8 alors que la chaîne de révisions atteignait v2.1.12 (porté à v2.1.13 pour rétablir la cohérence). Précédent — **v2.1.12 (2026-10-24, Task 26 — session web-fdf5963c, KO-L004)** : gen-plan v3.23.2→v3.24.0 (parallélisation par défaut sur preuve d'indépendance — philosophie #4 inversée, directive propriétaire Task 26) ; PM GEN-PLAN v3.24.0 généré mécaniquement (complétion agent), v3.23.2 archivé @historique/prompts-maitres/gen-plan/ (mv byte-identité R4) ; SHARED v1.7.11 / PM-INSTALL v1.8.4 (recalibrage mécanique) ; SYNC v1.5.4, ULTRA, KB recalibrés. Précédent — **v2.1.11 (2026-10-23, Task 25bis/25ter — session web-fdf5963c, GO propriétaire)** : alias-eco v1.2.0 — grammaire B mécanique (`--trigger`) + attribution OPT-TRIO ; v1.1.0 Description Optimization (clause d'exclusion sans radicaux étrangers — replay 8/8) ; registre @Alias vivant (ECO-LEON, OPT-TRIO) ; KB, PM-INSTALL v1.8.3 (§A.3), SYNC v1.5.3, ULTRA recalibrés. Précédent — , Task 24 — session web-fdf5963c, directive propriétaire « révisez les §1.9bis des 16 éléments », publication GO)** : révision §1.9bis ×16 (15 restructurées en bullets actionnables — apport → application locale explicite — + agent-creator v2.3.0 §1.9bis créée) ; PM REFACTOR-GUARD v1.8.1 généré mécaniquement KO-L004, v1.8.0 archivé @historique/prompts-maitres/refactor-guard/ (git mv R4, SHA scellé, index 27 PMs) ; SHARED v1.7.10 / PM-INSTALL v1.8.2 (recalibrage mécanique) ; intégration amont origin/main (session photos) rebasée avant cascade.
> **Révision v2.1.9 (2026-10-23, Task 22 — session web-fdf5963c, directive propriétaire gen-plan(step) « analyse pipeline d'installation + disciplines/techniques »)** : refactor-guard v1.7.1→v1.8.0 (§1.9bis apports de veille 2025-2026 : golden master AVANT + mutation testing léger + rollback automatique armé — 12 disciplines/techniques enrichies, agent-creator v2.2.0 dérive critique résorbée) ; PM REFACTOR-GUARD v1.8.0 généré mécaniquement KO-L004, v1.7.1 archivé @historique/prompts-maitres/refactor-guard/ (SHA scellé) ; PM-INSTALL v1.8.0→v1.8.1 (F1 anti-faux-succès rc propagé + F2 exclusion __pycache__ + F3 vérification post-install SHA-256 embarquée) ; SHARED v1.7.9 ; arborescence §2 recalibrée.
> **Révision v2.1.8 (2026-10-23, Task 18 — session web-fdf5963c, directive propriétaire « optimise le système d'installation en regénérant » + skill alias-eco)** : 4 PMs familles régénérés mécaniquement KO-L004 (GEN-PLAN v3.23.2, CORRECT-WORK v2.8.0 — intégration alias-eco mode PROJET, CLONE-CHAT v2.0.2, REFACTOR-GUARD v1.7.1 — note §5 mécanisme dual) ; PM-INSTALL v1.8.0 (MÉCANISME DUAL : installation directe des formes certifiées par défaut — exécutant canonique eco_install_pipeline.py ; assemblage bootstrap ; périmètre += alias-eco §2bis/§4/§A.3) ; SHARED v1.7.8 ; skill alias-eco v1.0.0 créé (registre d'alias $<ALIAS>, déclencheurs « alias-eco »/« liste mes alias »/« alias-eco (chat) », registre @historique/@Alias/) ; KB 34 entrées ; cascade KO-L004 : propagate v1.7.8 (100 skills + 69 scripts + 2 agents), ULTRA régénéré, arbitres recalibrés, archive rescellée round-trip 9/9 ; arborescence §2 recalibrée.
> **Révision v2.1.7 (2026-10-12, Task 12 — directive propriétaire « appliquer les corrections », session web-b4d7dd19, gen-plan(step))** : clone-chat v2.0.0→v2.0.1 (dependencies += skill-creator conventions — F-c1, §5.2 item 8 modèle PM-§7 — F-c2), v2.0.0 archivé `@historique/prompts-maitres/clone-chat/` (git mv byte-identité R4) ; refactoring-engineering v1.1.1 (§5 baseline A2 MESURÉE 7/7 — F1/F3, plancher ref-test >=1.0.1 — F4) ; refactoring-test v1.0.2 (§5 baseline — F2) ; entrées §6 rétrospectives ×5 disciplines (F-d1..F-d5) ; SHARED v1.7.7 (§7 dé-figage pins n°53 — F-e, §6.1) ; PM-INSTALL v1.7.1 (§2ter/§A.3) ; cascade KO-L004 : propagate v1.7.7 (98 skills + 65 scripts + 2 agents), ULTRA régénéré (4 familles + routes refactoring + ECO_SKILLS dérivée KB + date non figée — F5/F6), arbitres recalibrés (integrity ECO_SKILLS, task17, task9), archive rescellée round-trip 9/9 ; arborescence §2 recalibrée (clone-chat v2.0.1, PM-INSTALL v1.7.1, archives gen-plan×19 + clone-chat×1 — ×18 stale résorbé).
> **Révision v2.1.6 (2026-10-12, directive propriétaire PM-INSTALL — session web-b4d7dd19, gen-plan(step))** : PM-INSTALL v1.7.0 — étape 6 refactor-guard au pipeline (10→11 étapes, 4e famille D009 désormais installée depuis le corpus), périmètre COMPLET explicite (formes installées de toutes les entrées KB — 8 disciplines n°54/n°55 + outil refactoring-test + refactor-guard), fermeture MINIMALE étendue +6 éléments, §A.3 extensions +6 entrées + instantané courant, socle §2ter +1 ligne (refactoring-test-graph.py) ; cascade KO-L004 : SHARED v1.7.6 (§3.2/§6.1), ULTRA régénéré (11 étapes), propagate v1.7.6 (98 skills + 65 scripts + 2 agents), SYNC-CONTEXT v1.4.8, archive rescellée round-trip 9/9 ; arborescence §2 recalibrée.
> **Révision v2.1.5 (cascade gen-plan v3.23.1, session web-b4d7dd19 Task 8 gen-plan(step) — fusion discussion externe 468a4c26)** : PM GEN-PLAN v3.23.1 vivant (correction outil n°55 — refactoring-test = outil de la discipline refactoring-engineering, directive propriétaire), v3.23.0 archivé (19 PMs GEN-PLAN) ; SHARED v1.7.4 (§7 : outil + registre ×3 lignes), PM-INSTALL v1.6.4 ; KB 32 entrées (+refactor-guard v1.7.0 garde-fous, +fullstack-dev — fusion 468a4c26 ; n°55 corrigées) ; propagation §0 v1.7.4 (idempotent ×2) ; arborescence §2 recalibrée.
> **Révision v2.1.4 (cascade gen-plan v3.23.0, session web-b4d7dd19 Task 7 gen-plan(step))** : recalibrage état — PM GEN-PLAN v3.23.0 vivant (matérialisation des disciplines de refactoring n°55 : refactoring-engineering + refactoring-test — directive propriétaire), v3.22.1 archivé `@historique/` (18 PMs GEN-PLAN) ; SHARED v1.7.3 (§6.1 + §7 n°55), PM-INSTALL v1.6.3 (§2ter/§A.3) ; KB 30 entrées (2 n°55 + réciproques) ; propagation §0 ×97+51+2 (idempotent ×2) ; arborescence §2 recalibrée.
> **Révision v2.1.3 (cascade gen-plan v3.22.1, session web-b4d7dd19)** : recalibrage état — PM GEN-PLAN v3.22.1 vivant (renommage du mode step-confirm → step-ok + clause mode NULL — directive propriétaire), v3.22.0 archivé `@historique/` (17 PMs GEN-PLAN) ; SHARED v1.7.2 (§6.1), PM-INSTALL v1.6.2 (§2ter/§A.3) ; arborescence §2 recalibrée.
> **Révision v2.1.2 (cascade gen-plan v3.22.0, session web-b4d7dd19)** : recalibrage état — PM GEN-PLAN v3.22.0 vivant (orchestration matérialisations n°54 + déclencheurs de mode step/step-confirm), v3.21.0 archivé `@historique/` (16 PMs GEN-PLAN) ; §7 SHARED : « Définitions des 5 disciplines » → « 5 + 3 matérialisations n°54 » (SHARED v1.7.0, discussion parente 5ef6176f) ; arborescence §2 recalibrée.
> **Révision v2.1.1 (Task 16)** : déduplication des prompts maîtres (directive propriétaire « ne garder que la dernière version ») — le corpus `@mon-ecosysteme/` ne porte plus que les PMs sources (GEN-PLAN v3.21.0, CORRECT-WORK v2.7.0, CLONE-CHAT v2.0.0) + socle ; les 19 PMs historiques sont archivés dans le nouveau dossier `skills/@historique/` (byte-identité SHA-256 scellée, distillation des particularités/améliorations/avantages par version) ; arborescence §2 recalibrée.
> **Révision v2.1.0 (Task 14)** : décision d'architecture v2.2 — canal de fichiers `download/` supprimé (déduplication, le corpus est publié uniquement via l'archive d'intégrité `download/mon-ecosysteme_archive.zip`) ; `sync-download.py` retiré de l'outillage, remplacé par la garde `scripts/task14-scan-doublons.py` ; arborescence et commandes recalibrées (certification-complete.py ajouté) ; drift SHARED §6.1 (GEN-PLAN v3.12.0 → v3.18.0) résorbé au passage.

---

## 1. Vue d'ensemble

L'écosystème Knowledge est un ensemble de **86 skills** conçus pour un assistant IA (9 skills écosystème + 71 skills métier + 6 skills de discipline — dont la discipline de refactoring n°55 refactoring-engineering (refactoring-test = son outil, non discipline — Task 8) ; + refactor-guard (garde-fous) et fullstack-dev inscrits au registre, fusion discussion 468a4c26).

### Principes fondamentaux

1. **Autonomie** : Chaque skill est auto-porteur avec son Contexte Système embarqué
2. **Décentralisation** : Le contenu spécifique est dans les skills, pas dans le SHARED
3. **Vérification** : Scripts d'arbitres pour valider la cohérence
4. **Traçabilité** : Références 📎 pour retrouver le contenu décentralisé

---

## 2. Architecture des répertoires

```
KNOWLEDGE/
├── @mon-ecosysteme/                     ← Prompts maîtres (Niveau 1) — dernières versions seules (Task 16)
│   ├── README.md                        ← Ce guide
│   ├── PROMPT-MAITRE-SHARED.md          ← Socle commun (source de vérité)
│   ├── PROMPT-MAITRE-GEN-PLAN-v3.48.0.md
│   ├── PROMPT-MAITRE-CORRECT-WORK-v2.11.0.md
│   ├── PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md
│   ├── PROMPT-MAITRE-REFACTOR-GUARD-v1.8.2.md  ← 4e famille (décision D009)
│   ├── PROMPT-MAITRE-INSTALL-ECOSYSTEME.md  ← Installation (source unique v1.9.11 — pipeline 11 étapes, mécanisme dual + règle d'or n°8)
│   ├── PROMPT-ULTRA-MAITRE-ORCHESTRATION.md ← Orchestration à l'usage (généré idempotent v1.0.0)
│   └── SYNC-CONTEXT.md                  ← Procédure de synchronisation
│
├── @historique/                         ← Archive des versions historiques des PMs et skills (Task 16)
│   ├── README.md                        ← Objet, règles de conservation (byte-identité R2, unicité R4)
│   ├── historiques-par-skill/{gen-plan,correct-work,clone-chat}.md ← Historique par skill (Task 17-B)
│   ├── historique-autres-elements.md ← Historique du socle non-PM (Task 17-B)
│   └── prompts-maitres/{gen-plan×19, correct-work×7, clone-chat×1} ← PMs historiques déplacés (byte-identité scellée)
│
├── skills/                              ← Skills métier (Niveau 2)
│   ├── gen-plan/
│   ├── correct-work/
│   ├── clone-chat/
│   ├── skill-creator/
│   ├── autonomous-agent/
│   ├── context-engineering/
│   ├── loop-engineering/
│   ├── graph-engineering/
│   ├── harness-engineering/
│   └── ...
│
├── scripts/                             ← Scripts d'arbitres (Niveau 3)
│   ├── verify-cross.py
│   ├── verify-correct-work.py
│   ├── verify-by-sha.py
│   ├── spell-check.py
│   ├── check-ecosysteme-integrity.py
│   ├── certification-complete.py
│   ├── task14-scan-doublons.py
│   ├── sync-context-block.py
│   ├── propagate-context.py
│   ├── install-ecosystem.py
│   └── back-depot.py
│
├── config.json                          ← Configuration centralisée
└── .gitignore                           ← Fichiers ignorés
```

---

## 3. Les 3 niveaux de Contexte Système

### Niveau 1 : Bloc complet (Prompts maîtres)
- **Cibles** : 6 fichiers `PROMPT-MAITRE-*.md`
- **Contenu** : Règle Zéro + Variables + Conventions (complet)
- **Position** : Après le frontmatter, avant §A
- **Taille** : ~1 250 caractères

### Niveau 2 : Bloc compact (Skills et Agents)
- **Cibles** : 84 `SKILL.md` + N fichiers `.agent`
- **Contenu** : 3 lignes (Variables, Conventions, Règle Zéro)
- **Position** : `§0 — Contexte Système` (après frontmatter)
- **Taille** : ~400 caractères

### Niveau 3 : En-tête commenté (Scripts Python)
- **Cibles** : 9 scripts `.py`
- **Contenu** : 3 lignes en docstring
- **Position** : Après le shebang, avant le code
- **Taille** : ~250 caractères

---

## 4. Workflow d'utilisation

> **⚠️ NOTE (Architecture v2.0)** : Les prompts maîtres sont **auto-porteurs**. Le contexte système est embarqué directement dans chaque fichier. Aucune lecture externe n'est requise.

1. **Invoquer le prompt maître souhaité**
2. **Le contexte est automatiquement chargé** via le bloc embarqué
3. **Suivre les instructions** du fichier spécifique
4. **Utiliser les scripts** pour vérifier la cohérence

---

## 5. Décentralisation du SHARED

Les informations spécifiques à un skill ont été extraites du SHARED et intégrées directement dans les fichiers concernés.

### Sections décentralisées

| Section SHARED | Fichier destination | Référence |
| :--- | :--- | :--- |
| §1.3 YAML frontmatter | `skill-creator/SKILL.md §2` | 📎 Décentralisé |
| §1.4 Worklog | `autonomous-agent/SKILL.md §2.1` | 📎 Décentralisé |
| §2.2 Template entrées KB | `skills-inventory/SKILL.md §2.1` | 📎 Décentralisé |
| §2.3 Protocole Découverte | `skills-inventory/SKILL.md §2.2` | 📎 Décentralisé |
| §3.2 Cross-references | `correct-work/SKILL.md §3` | 📎 Décentralisé |
| §4 Matrice agents | `autonomous-agent/SKILL.md §2.2` | 📎 Décentralisé |
| §5 Format SKILL.md | `skill-creator/SKILL.md §3` | 📎 Décentralisé |

### Sections conservées dans le SHARED

- §0 : Règle Zéro
- §1.1 : Variables d'installation
- §1.2 : Conventions de nommage
- §2.1 : Rôle du registre KB
- §3.1 : Tableau complet des relations
- §6 : Architecture des prompts maîtres
- §7 : Définitions des 5 disciplines + 3 matérialisations n°54 (SHARED v1.7.0)

---

## 6. Scripts d'arbitres

### Scripts de vérification

```bash
# Vérification croisée des relations
python scripts/verify-cross.py --check-context

# Vérification des outputs correct-work
python scripts/verify-correct-work.py

# Vérification par empreinte SHA
python scripts/verify-by-sha.py --generate  # Première exécution
python scripts/verify-by-sha.py              # Vérifications suivantes

# Vérification orthographique
python scripts/spell-check.py
```

### Scripts de propagation

```bash
# Propagation du Contexte Système à tous les fichiers
python scripts/propagate-context.py

# Synchronisation après évolution du SHARED
python scripts/sync-context-block.py --level all
```

### Scripts d'infrastructure

```bash
# Installation complète de l'écosystème
python scripts/install-ecosystem.py

# Certification complète (orchestrateur des 5 arbitres)
python scripts/certification-complete.py

# Garde anti-doublons download/ (décision v2.2 — 0 doublon attendu)
python scripts/task14-scan-doublons.py

# Backup du dépôt
python scripts/back-depot.py
```

---

## 7. Procédure de synchronisation

Voir `SYNC-CONTEXT.md` pour la procédure détaillée.

**Commande rapide** :
```bash
python scripts/sync-context-block.py --level all
```

---

## 8. Configuration centralisée

Le fichier `config.json` à la racine contient toutes les variables globales :

```json
{
  "ecosystem": {
    "name": "Knowledge",
    "version": "2.0.0",
    "skills_root": "skills/",
    "kb_path": "skills/KNOWLEDGE.md"
  },
  "context_system": {
    "enabled": true,
    "shared_version": "1.5.2",
    "levels": { ... }
  }
}
```

---

## 9. Installation

```bash
# Cloner le dépôt
git clone https://github.com/bigleon2/KNOWLEDGE.git
cd KNOWLEDGE

# Exécuter le script d'installation
python scripts/install-ecosystem.py

# Vérifier l'installation
python scripts/verify-cross.py --check-context
```

---

## 10. Correction de l'écosystème

Pour exécuter la correction complète de l'écosystème :

```bash
# Exécution complète
corrige-ecosysteme

# Ou phase par phase
corrige-ecosysteme:phase-A
corrige-ecosysteme:phase-B
...
corrige-ecosysteme:phase-I
```

**Durée estimée** : 3h30
**Résultat** : Écosystème stable, autonome, vérifiable

---

*Fin du README.md v2.1.1*
