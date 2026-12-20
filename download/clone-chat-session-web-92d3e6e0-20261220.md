# CLONE DE DISCUSSION — Reproduction du convertisseur KPS, tests photo et conversion 100 % identique à la discussion parente — session web-92d3e6e0

> **Date du clone** : 2026-12-20
> **Source** : Discussion entre le propriétaire (bigleon2) et l'assistant — session web-92d3e6e0, chat 257990c2
> **Sessions couvertes** : 7 sessions worklog (suites 193 → 207, du 2026-11-30 au 2026-12-20)
> **Version clone-chat** : 2.3.2

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte écosystème : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | {{KB_ENABLED}}=true | profil NORMAL. Conventions : kebab-case, semver, #token, @historique/ archive R4. Langue : FRANÇAIS exclusif (règle d'or n°6 gen-plan). Toute référence à « mon skill X » = forme installée skills/X/SKILL.md, jamais le PM du corpus. Le worklog.md (racine + miroir dépôt KNOWLEDGE-repo/worklog.md, parité byte-identique exigée) et le dépôt distant bigleon2/KNOWLEDGE font foi ; l'état se dérive TOUJOURS du disque (KO-L003), jamais de la mémoire supposée.

Contexte matériel cible : sandbox Linux /home/z/my-project (Node 24, Python 3.12, Playwright Chromium, PIL, pdftotext/pdfinfo/pdffonts), base plateforme DATABASE_URL=file:/home/z/my-project/db/custom.db (prime sur .env — échec documenté n° 1 Task 37), photo oracle upload/réservoir standard_2.jpg (sha256 3d4d5109847d9f519c4ed9d83834699083e569edc0a6819eed70c02684e611df, 2479×1723).

---

## §1 — CHRONOLOGIE DE LA DISCUSSION

### §1.0 Héritage — chaîne de clonage (lignée parente : 13 générations, 2026-11-08 → 2026-11-28)

La discussion parente (web-220878ed, chat 11059801, lien de partage https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09 — page JS non lisible côté assistant, substituts canoniques = clones du dépôt) a produit 13 générations de clones scellés S1-S8 ; le dernier général = clone-session-web-220878ed-20261128-task12-optimisation-gen-plan.md (7ᵉ génération disponible au dépôt). Le présent document est le PREMIER clone canonique de la discussion web-92d3e6e0 (aucun clone antérieur de ce chat) — la lignée cumule les sessions des deux discussions via le worklog partagé. Oracles de la parente découverts au dépôt : fiche-kps-standardized-work-TA-S-3055-020.pdf (fiche réelle Task 10 parente), extraction-standard-non-KPS-MO-MF-013-F.json, rapport-cw-task10-conversion.md, scripts/task10-build-fiche.py (générateur exact).

### §1.1 Résumé global

La discussion reproduit, teste et prolonge le convertisseur KPS de la discussion parente : le full stack kps-converter (React 18 + Vite 5 + Express 4 + Prisma 6 + SQLite, 11 contrats REST, 4 règles d'idempotence, audit C1-C10 en miroir client/serveur byte-identique) a été reconstruit depuis les 4 sources documentées (Task 37, 47 fichiers byte-identiques au zip, code original irrécupérable), gouverné par gen-plan mode STEP (plans E8-scellés D001-D010 journalisés avant exécution), arbitré par correct-work (bloc + projet, harnais re-jeuables), comparé à l'original (Task 39, identité de conception totale, 5 raffinements mécaniques), testé fonctionnellement contre la photo réelle du standard non-KPS MO-MF-013-F (Task 40, 27/27 vitest + 36/36 API, 16 éditions de fidélité + 1 bug réel réparé), puis aligné sur le standard canonique de la parente pour que sa conversion de la photo produise une fiche KPS 100 % identique à celle de la discussion parente (Task 41 : seed aligné, schéma étendu qgFlag/signatairesJson, preuve par diff binaire VIDE du HTML contre le générateur parent, PDF rendu par le même chemin html2pdf-next.js, audit C1-C10 = 100 % sur les deux PDF, page 1 à zéro pixel de différence). La complexité a crû de la reproduction documentaire à l'identité binaire mesurée contre l'oracle réel.

### §1.2 Table des sessions

| # | Date | Suites | Task / fenêtre | Livrables principaux |
|---|------|--------|----------------|----------------------|
| 1 | 2026-11-30 | 193 | Task 36bis — « met à jour le dépôt grâce à ma clé » | Consignation Task 37 au miroir, nettoyage marqueur de test (commit 28c0c887), leçon voie plugin |
| 2 | 2026-11-30 | 194-196 | Task 37 — reproduction full stack + continuations cron 553419 | Arbre kps-converter/ 47 fichiers byte-identiques au zip, plan E8 D001-D010, CW 10/10, docker 15/15, zip 2,5 Mo |
| 3 | 2026-12-04 | (cont.) 18:20 + 18:40 | Task 37 — reprise disque + CW différés + PUSH miroir | Re-jeu intégral post-recyclage (npm ci ×3, seed idempotent, tsc, 26/26), amendement « 58 → 47 fichiers », consignation répliquée (dc3dc76c → 848d76e6) |
| 4 | 2026-12-04 | 197-198 | Task 38 — régénération plan gen-plan STEP | Brouillon E8 FAIL 1/5 → plan régénéré PASS 5/5, scanner task101 recalibré (selftest 48/48), harnais CW 8/8, PUSH parité VIDE |
| 5 | 2026-12-19 | 199-200 | Task 39 — comparatif parente vs reproduction | comparatif-kps-parent-vs-fullstack.md (28 dimensions, §2 raffinements, §3 écarts assumés, §4 synthèse), CW projet 7/7 |
| 6 | 2026-12-20 | 201-203 | Task 40 — tests fonctionnels photo → full stack corrigé | 27/27 vitest + 36/36 API en direct, 16 éditions fidélité + bug reset en-tête réparé, kps-converter-corrigé.zip (59 entrées), re-verdict CW projet PASS 7/7 (2 rounds) |
| 7 | 2026-12-20 | 204-207 | Task 41 — PUSH + version KPS de la photo + fiche identique parente + clone-chat (ALL) | Plan E8 amendé (E13, D002 modifié + D006), conversion via full stack 15/15, fiche 100 % identique (diff binaire VIDE, pdf_qa PASS, audit 100 %), le présent set de clones |

### §1.3 Détail par session

**Sessions 1-2 (2026-11-30, suites 193-196)** : directive « installe mon écosystème personnel et reproduis le full stack kps-converter de la discussion parente » — bootstrap canonique (58 SHA, 0 divergence, certification ALL PASS 6/6), reproduction depuis les 4 sources documentées (clone Task 5 parent, résumé 12 p. extrait, worklog, extraction JSON) : 47 fichiers, tsc 0 erreur ×2, build Vite (165,66 kB / gzip 52,83), 26/26 tests, arbitres 10/10 + docker 15/15 ; 6 échecs documentés cause→fix→rejeu (DATABASE_URL plateforme, path beforeAll, 2 fixtures, cache 201→200 écrit avant réponse, 413 sur >10 Mo, 6 typages TS) ; le zip original parent étant perdu (jamais poussé, hôte recyclé), la reproduction fait foi. Suite 193 en parallèle : marqueur de test poussé par erreur via plugin puis nettoyé — leçon : voie plugin réservée aux consignations réelles.

**Sessions 3-4 (2026-12-04, continuations + Task 38)** : reprise après recyclage — É1-INSTALL AMNESIE-DETECTEE → réinjection + bootstrap INSTALLE-REPARÉ ; re-lecture intégrale du dernier clone parent (7ᵉ génération) ; re-jeu prouvant la reproductibilité (npm ci ×3, seed ×2 idempotent même id count=1, tsc, 26/26) ; amendement du comptage (« 58 fichiers » comptait des répertoires → 47 vérifiés SHA-256) ; CW + PUSH miroir par voie plugin authentifiée (jeton brut jamais manipulé, KO-L009). Task 38 : le brouillon de plan échoue l'arbitre check_plan_protocol 1/5 → RÉGÉNÉRATION conforme (E8 PASS 5/5 scellé avant exécution) ; recalibrage chirurgical du scanner task101 (4 édits count==1 + 1 règle « ## » worklog, 6 cas selftest dont 1 contre-cas) → re-scan 0_DIFFERE_CORRECTABLE ; harnais verifier_cw_task38.py B1-B8 PASS 8/8 ; leçons : « un plan non scellé E8 est un brouillon — jamais exécutable ».

**Sessions 5-6 (2026-12-19 → 2026-12-20, suites 199-203)** : Task 39 — comparatif 28 dimensions (identité de conception totale : même mission « standard non-KPS → version KPS de lui-même », 6 vues, composant cerclé CSS, simulateur 70/20/10, 5 modèles Prisma, 11 contrats REST, 4 règles d'idempotence, audit miroir, fiche démo 144 s/150 s, Docker) ; 5 raffinements mécaniques de la reproduction (200 au rejeu, cache écrit avant réponse, 413 explicite, Zod nullable().optional(), .env relatif au schéma) ; écarts assumés (photos sources, comptage, navigateur 11/11 non rejoué, docker réel, vision 501). Task 40 — la photo upload/réservoir standard_2.jpg (byte-identique à l'archive du full stack) sert d'oracle de fidélité : 3 écarts photo corrigés (approbateur Fabien BERNAERT ajouté schéma→seed→Zod→serialiser→PUT→exports→miroir→UI ; annotation manuscrite « ④ CLAMP → 3J09900182 » portée en pointsAttention ; libellé littéral « ⑤ JOINT ») + BUG réel découvert par test (demo/reset ne restaurait pas les en-têtes — upsert update:{{}}) → upsert restaurateur + test dédié → 27/27 ; script API 36/36 rendu re-jeuable ×N (leçon : déduplication SHA-256 = contrat, base fraîche = hypothèse fausse du HARNIS) ; re-verdict CW projet PASS 7/7 en 2 rounds (parité worklog, faux positif garde D007 éteint par +1 règle d'adjudication, idempotence T10).

**Session 7 (2026-12-20, suites 204-207 — EN COURS DE CLÔTURE)** : plan Task 41 E8-scellé (D001-D005 : garde, régénération KPS, PUSH, CW bloc, clone-chat ALL) ; précision propriétaire : la conversion doit être exécutée PAR L'APPLICATION (chaîne S1-S6 uploads→demo/reset→convert/parse→exports, 13/13 ×2, journal-fails #10 sur le verdict S2) ; PUIS nouvelle directive (trace 1a2939f8f797f4b9) : analyse du PDF résumé parent, constat « le résultat de la parente est beaucoup plus abouti », ORDRE d'une fiche 100 % identique à la parente → AMENDEMENT E13 (D002 modifié : identité parente, preuve diff binaire ; D006 nouveau : full stack modifié) ; exécution : schéma étendu (Etape.qgFlag, Standard.signatairesJson — structures libres documentées), seed aligné (dateEffet 21/10/2024, règle d'anomalie parente, signataires nom/fonction/date, désignations parentes, 5 étapes parentes 38/15/4 · 25/8/3 · 12/0/2 · 18/6/3 · 9/0/1, qgFlag QG2×3+Aucun×2), 27/27 vitest + 36/36 API + 15/15 chaîne ; 2 correctifs en vol (référence 3S205-0552 restituée contre l'oracle — transcription erronée 0522 détectée par le harnais lui-même ; fichier uploads/<sha>.jpg re-materialisé après recyclage plateforme) ; preuve d'identité : script parent task10-build-fiche.py exécuté VERBATIM (référence 19 808 octets) vs renderer alimenté par l'export JSON du full stack → DIFF BINAIRE VIDE ; PDF via html2pdf-next.js (poster_validate 0 erreur + 15 TINY_FONT attendus ; pdf_qa PASS après meta.brand ; géométrie 841,92×595,92 pt identique ; 49 polices Inter/JetBrains identiques ; 7 images identiques ; pdftotext identique à 4 artefacts de colonnes près ; page 1 zéro pixel de différence, page 2 0,16 % sous-pixel sur les lignes « pièces : » — build Chromium espacé de 23 jours) ; audit C1-C10 recalculé sur texte extrait = 100 % sur les DEUX PDF (même arbitre, même verdict) ; CW bloc 4 arbitres AU VERT ; le présent set clone-chat (ALL) + consignation suite 207 + PUSH final.

---

## §2 — ÉCOSYSTÈME DE SKILLS

### §2.1 Skills créés ou modifiés

Aucun skill créé dans cette discussion. Skills de l'écosystème mobilisés (formes installées skills/, registre KB source de vérité) :

| Skill | Version | Rôle dans la discussion |
|-------|---------|--------------------------|
| gen-plan | v3.49.0 | Plans d'actions E8-scellés mode STEP (Tasks 37-41), amendement E13, disciplines É5, garde É1-INSTALL |
| correct-work | v2.12.2 | Arbitrage bloc (4 piliers) + projet (harnais par task), journal-fails #7-#10, FAIL-CLOSE §1.18 |
| clone-chat | v2.3.2 | Le présent set (ALL) : complet + 5 thèmes + index + jumeaux YAML |
| pdf | (installé) | Pipeline fiche : poster_validate check-html, html2pdf-next.js (Paged.js + pdf-lib), pdf_qa, meta.brand |
| mise-en-page | (parente) | Règles DA-1..DA-8 de la fiche parente (consommées, non re-exécutées ici) |

### §2.2 Scripts créés ou modifiés (sélection opérationnelle)

| Script | Rôle | Preuve |
|--------|------|--------|
| scripts/verifier_cw_task37/38/39/40.py | Harnais CW projet par task (B1-B7/B8) | rapports download/rapport-cw-task3x-projet.md |
| scripts/task40-tests-api.sh | 36 verdicts API en direct, re-jeuable ×N | 36/36 rc=0 post-correctifs |
| scripts/task40-applique-correctifs.py | 16 éditions chirurgicales count==1 (fidélité photo) | 27/27 vitest |
| scripts/task41-conversion-kps-fullstack.sh | Chaîne S1-S6 conversion via full stack | 15/15 rc=0 |
| scripts/task41-fiche-identique.py | Renderer fiche depuis export JSON + diff binaire vs générateur parent | DIFF VIDE rc=0 |
| scripts/task41-audit-fiche-c1c10.py | Audit C1-C10 sur texte extrait + propreté | 100 % sur 2 PDF |
| scripts/task41-consignation-suite206.py | Consignation append-only + parité hôte↔dépôt | 474 lignes des deux côtés |
| scripts/task101-scan-differes.py | Scanner différés (recalibré Task 38, +1 règle Task 40) | 0_DIFFERE_CORRECTABLE rc=0 |
| scripts/task10-build-fiche.py + task10-crops-source.py | Oracles parents : générateur fiche + coordonnées de découpe | exécutés VERBATIM comme référence |

### §2.3 Artefacts produits

| Fichier | Taille | Description |
|---------|--------|-------------|
| kps-converter/ (arbre, 47 fichiers + build) | ~2,9 Mo | Full stack corrigé + aligné parent (27/27 + 36/36 + 15/15) |
| download/kps-converter-corrigé.zip | ~3 Mo | Archive corrigée+alignée (75 entrées, 0 node_modules) |
| download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-identique-parente-20261220.pdf | 2,55 Mo | LA fiche KPS 100 % identique à la parente (2 pages A4 paysage) |
| download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-identique-parente.html + img/ | ~20 Ko + 7 PNG | Source HTML éditable de la fiche (diff binaire VIDE vs parent) |
| download/conversion-kps-fullstack/fiche-kps-TA-S-3055-020-rev-D.json/.md | 5,4/2,8 Ko | Exports canoniques du full stack (données parentes) |
| download/comparatif-kps-parent-vs-fullstack.md | ~9 Ko | Comparatif 28 dimensions (Task 39) |
| download/plan-task37/38/39/40/41-*.md | ~2-4 Ko chacun | Plans E8-scellés (Task 41 amendé E13) |
| download/rapport-cw-task37/38/39/40-projet.md | ~3-5 Ko chacun | Rapports CW projet (verdicts PASS) |

### §2.4 Historique des interactions

| # | Interaction | Résultat |
|---|-------------|----------|
| 1 | gen-plan (E8 scellé) → exécution → correct-work (bloc) → correct-work (projet) — Tasks 37-40 | Chaîne répétée à chaque task, verdicts AU VERT |
| 2 | arbitres piliers re-jeués avant chaque clôture : verify-correct-work 16/16 · answer-key-checker 16/16 · scan-jetons rc=0 · task101 0_DIFFERE_CORRECTABLE | Garde anti-jeton (KO-L009) tenue sur toute la discussion |
| 3 | pdf skill (poster_validate → html2pdf-next.js → pdf_qa → meta.brand) pour la fiche Task 41 | PASS complet, mêmes portes que la parente |
| 4 | clone-chat (ALL) en DERNIER (leçon E23) | Le présent set absorbe l'état le plus frais |

---

## §3 — DÉCISIONS CLÉS

### §3.1 Décisions de l'utilisateur (propriétaire)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Reproduire le full stack kps-converter de la discussion parente | Code original irrécupérable (zip jamais poussé, hôte recyclé) | Task 37 : reproduction documentaire 47 fichiers, reproductibilité prouvée par re-jeu |
| 2 | « Met à jour le dépôt grâce à ma clé » / PUSH répétés | Clé fine-grained PAT fournie en clair (3 expositions — RÉVOCATION CRITIQUE demandée, KO-L009) | Consignations répliquées par voie plugin GitHub authentifiée ; jeton brut jamais manipulé ni stocké côté assistant |
| 3 | Le plan d'actions doit être élaboré ET exécuté via gen-plan mode STEP | Brouillon non conforme détecté | Task 38 : régénération E8, leçon « un plan non scellé est un brouillon » |
| 4 | Comparatif cohérent convertisseur parent vs full stack reproduit | Lien de partage parent illisible (page JS) | Task 39 : tableau 28 dimensions depuis les clones scellés du dépôt |
| 5 | Tests fonctionnels sur la photo, livrer corrigé/fonctionnel/optimisé | Photo = document source exact byte-identique | Task 40 : 27/27 + 36/36, 3 écarts photo corrigés + 1 bug réel réparé |
| 6 | « Convertis à nouveau la photo EN VERSION KPS grâce au full stack » | Précision : conversion PAR L'APPLICATION, pas par un rendu hors chaîne | Task 41 : chaîne S1-S6 sur l'API réelle, exports régénérés |
| 7 | Fiche « 100 % identique à celle générérée dans la discussion parente » + analyse du PDF résumé parent + mise à jour du plan via gen-plan STEP | Constat : le résultat parent « beaucoup plus abouti » | Amendement E13 : D002 modifié (identité parente, diff binaire) + D006 (full stack aligné) ; rendu parent verbatim |
| 8 | clone-chat (ALL) en fin de chaîne | Préservation du contexte multi-thèmes | Le présent set + index + jumeaux YAML |

### §3.2 Bugs corrigés

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | DATABASE_URL plateforme prime .env | Variable d'env plateforme vs .env relatif | .env relatif au dossier du schéma (convention documentée) | Tests + seed déterministes |
| 2 | Rejeu idempotence servait 201 au lieu de 200 | Écriture du cache APRÈS la réponse | Écriture AVANT réponse ; contrat « → 200 même réponse en cache » | Conforme au résumé parent 12 p. |
| 3 | Upload > 10 Mo → 500 | LIMIT_FILE_SIZE non mappé | 413 explicite via format d'erreur unifié | Contrat renforcé |
| 4 | demo/reset ne restaurait pas les en-têtes | upsert update: {{}} | upsert restaurateur idempotent + test de fidélité dédié | 27/27 (bug réel découvert PAR le test) |
| 5 | Script API FAIL 22/36 puis 1 FAIL T10 | Chemins /api omis ; hypothèse base fraîche (dédup SHA-256 = contrat correct) | Chemins corrigés (#8) ; T10 re-jeuable ×N sur contenu unique (#9) | 36/36 rc=0 à chaque exécution |
| 6 | Brouillon plan Task 38 non conforme E8 | P2-P5 manquants | Régénération complète PASS 5/5 + leçon journalisée | « Jamais exécuter un plan non scellé » |
| 7 | Faux positifs scanner task101 (garde É1-INSTALL) | Trace de réparation hors gabarits d'adjudication | +1 règle « > É1-INSTALL → METHODE » (Task 40) ; reformulations (rond 2) | 0_DIFFERE_CORRECTABLE stable |
| 8 | Verdict S2 attendait 201 sur photo réelle | Asset SHA-256 préexistant en base | Contrat honnête 201 frais / 200 dédup journalisé (#10) | Chaîne 15/15 |
| 9 | Seed référentiel 3S205-0522 (transcription erronée introduite en réécrivant le seed) | Recopie manuelle ; l'oracle (PDF parent, script parent, extraction parente, texte photo) dit 0552 | grep mécanique contre les 5 oracles + correction ; FAIL du harnais = détection correcte | 36/36 + fiche byte-identique |
| 10 | Fichier uploads/<sha>.jpg absent (asset en base) | Recyclage plateforme : disque effacé, base conservée | Re-materialisation byte-identique depuis upload/ | Cohérence disque/base rétablie |
| 11 | pagedjs non résolu par html2pdf-next.js | Champ exports du package bloque le sous-chemin | Copie du package au node_modules projet (chemin candidat n° 1 du script) | Rendu Paged.js identique parent |
| 12 | Audit C1-C10 FAIL sur letter-spacing/césures pdftotext | « TA KT TI M E », « TA-M-3131- / 100 » coupés par les colonnes | Formes désespacées + présence conjointe des fragments (la fiche PARENTE passe ces mêmes conditions) | 10/10 = 100 % sur les deux PDF |

### §3.3 Conventions établies

| Convention | Règle | Exemple |
|------------|-------|---------|
| E8-scellé avant exécution | Plan journalisé + answer key criterion/verification + horodatages couplés AVANT toute action | plan-task41-push-kps-regen-clone.md PASS 5/5 |
| État dérivé du disque (KO-L003) | worklog, verdicts, livrables — jamais la mémoire supposée | Ancrage Task 41 : Task 40 CLOSE constaté disque, oracles parent découverts au dépôt |
| Parité hôte↔dépôt | Consignation au dépôt PUIS cp hôte, byte-identique | scripts/task41-consignation-suite206.py (474 = 474 lignes) |
| KO-L009 jeton transitoire | PAT jamais persisté/commis ; scan-jetons rc=0 exigé pré-commit ; voie plugin authentifiée | scan-jetons rc=0 (3 608 fichiers, 0 jeton réel) |
| Garde É1-INSTALL check-only | Réinstallation SEULEMENT si rc≠0, jamais sinon | INSTALLE-REPARÉ rc=0 à chaque invocation |
| Pendances propriétaire-seul | Reconduites sans invention d'action | RÉVOCATION PAT CRITIQUE · lien de partage (substituts clones) · mouvement GIF (Task 11) |
| Identité mesurée, pas affirmée | diff binaire + polices + images + pixels + audit texte | Page 1 zéro pixel ; 0,16 % page 2 tracé et expliqué |

### §3.4 Données de calibration

| Donnée | Valeur | Source |
|--------|--------|--------|
| Budgets #token plans | Task 38 ≈ 5 800 · Task 39 ≈ 6 600 · Task 40 ≈ 5 500 · Task 41 ≈ 5 000 (+ amendement 206) | Plans E8 |
| Grille clone-chat (ALL) | 4 500-10 000 #token, croît avec les thèmes | clone-chat §2.3 |
| Fiche KPS | cycle 144 s / takt 150 s = 96 % · SWIP 1 · audit C1-C10 100 % · décompositions 38/15/4 · 25/8/3 · 12/0/2 · 18/6/3 · 9/0/1 | seed canonique parent (PM KPS-2 §4) |
| Arbitres piliers | verify-correct-work 16/16 · answer-key-checker 16/16 · scan-jetons (0 jeton, ~3 608 fichiers) · task101 (159 marqueurs, 0 OPEN) | Re-jeus frais suite 206 |

### §3.5 Évolutions de contexte (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | MODIFICATION | D002 : fiche « fidèle à l'oracle Task 40 » | D002 : fiche « 100 % identique à la parente » | suite 206 | worklog l. ~467 | Directive E13 (trace 1a2939f8f797f4b9) |
| 2 | MODIFICATION | Libellé étape 2 littéral « ⑤ JOINT » | Canon parent « ⑤ JOINT PIPE » (littéral conservé en pointsAttention + parse) | suite 206 | idem | Lecture canonique validée Task 5 parente |
| 3 | MODIFICATION | dateEffet 23/09/2024 (rév. D) | 21/10/2024 (valeur fiche parente ; nuance réception/effet suite 201 tracée) | suite 206 | idem | Identité parente |
| 4 | INVERSION | Rendu fiche enrichi task41-build-fiche.py (surlignages, annotation, kicker RÉGÉNÉRATION, polices locales) | Générateur parent VERBATIM + renderer alimenté par l'export JSON | suite 206 | idem | « 100 % identique » — l'enrichissement était l'écart |
| 5 | INVERSION | Rendu ReportLab (gen-fiche-kps-pdf.py, suite 205) | Pipeline HTML → html2pdf-next.js de la parente | suite 206 | idem | Constat propriétaire « moins abouti » |
| 6 | ENRICHISSEMENT | Schéma 5 modèles (Standard, NomenclatureItem, Etape, MediaAsset, IdempotencyRecord) | + Standard.signatairesJson + Etape.qgFlag (structures libres documentées au schéma) | suite 206 | idem | La fiche parente exige signataires datés + flags QG |
| 7 | RECALIBRAGE | Temps par étape 57/36/14/27/10 tout-manuel | Décompositions parentes 38/15/4 · 25/8/3 · 12/0/2 · 18/6/3 · 9/0/1 (somme 144 s inchangée) | suite 206 | idem | Canon parent (C8 décomposition) |
| 8 | CORRECTION | Seed référence 3S205-0522 | 3S205-0552 (oracle ×5 : PDF parent, script parent, extraction, texte photo, harnais) | suite 206 | idem | Détection par le harnais, correction mécanique |
| 9 | MODIFICATION | Tests 26/27 : libellé littéral + assertions anciennes | Lecture canonique (27/27 maintenu, +2 assertions qgFlag/signataires) | suite 206 | idem | Alignement D006 |
| 10 | CORRECTION | Plan Task 41 non miroité au dépôt | Miroir déposé avec l'amendement E13 | suite 206 | idem | Pendance B1 éteinte |

---

## §4 — INSTRUCTIONS D'UTILISATION

### Comment utiliser ce clone

1. Ouvrir une nouvelle session avec un assistant IA
2. Coller le contenu de ce fichier
3. Dire : « Exécute le clone de discussion »
4. L'assistant recrée le contexte et peut poursuivre le travail

### Ce que l'assistant doit faire

1. Lire §0 (règle zéro) — tout est à reconstruire ; état dérivé du DISQUE, jamais de la mémoire
2. Reconstruire l'écosystème : bootstrap canonique (garde É1-INSTALL check-only ; réinstallation seulement si rc≠0), dépôt bigleon2/KNOWLEDGE, parité worklog hôte↔dépôt
3. Appliquer §3 : conventions E8/KO-L009/parité/pendances ; le full stack kps-converter est l'arbre vivant (47 fichiers + build), la fiche identique est le livrable canonique de conversion
4. Se positionner à l'état de fin de discussion : Task 41 CLOSE (fiche identique livrée, PUSH effectué, clones produits)

### Fichiers à reconstruire en priorité

1. **kps-converter/server/src/seed.ts** — le standard canonique parent (toute divergence casse l'identité) ; arbitre : diff binaire du HTML fiche
2. **scripts/task41-fiche-identique.py** — la preuve d'identité (renderer export → diff vs task10-build-fiche.py verbatim)
3. **download/conversion-kps-fullstack/** — le set de livrables conversion (fiche PDF/HTML/img + exports + parse)
4. **download/plan-task41-push-kps-regen-clone.md** — le plan amendé E13 (answer key D001-D006)
5. **worklog.md** — suites 193-207 (parité dépôt)

---

## §5 — AUTO-CLONAGE

Ce clone est auto-référentiel. À la fin de la nouvelle session :

1. Exécuter le skill `clone-chat` sur la discussion en cours
2. Le nouveau clone contiendra : tout le contexte de ce clone (discussion originale) + tout le nouveau contexte
3. Le nouveau clone remplace ce fichier ; il « grandit » à chaque session sans perdre l'historique
4. Les sections §1-§3 (incluant §3.5 Context Drift) sont enrichies ; §0, §4-§5 sont régénérées à l'identique

**Mécanisme** : chaîne de clonage §1.0 mise à jour ; le clone complet demeure l'instantané canonique de clôture, les clones thématiques et l'index (ALL) en dérivent et ne le remplacent jamais (leçon E23 : clonage en DERNIER).
