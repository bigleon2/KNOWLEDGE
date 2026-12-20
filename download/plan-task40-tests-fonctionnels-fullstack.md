# Plan Task 40 — tests fonctionnels cohérents avec la photo source → full stack corrigé, fonctionnel et optimisé

- **Mode** : gen-plan **step** v3.49.0 (chaîne G1-G3 sans porte, exécution SÉRIE justifiée : le correctif précise sa preuve, la preuve précise sa consignation).
- **Directive propriétaire** (traces 1a28d668b6fbdcb9 + 1a292d0a9350c095) : « grâce à la photo que je viens de t'envoyer, fais des tests fonctionnels cohérents sur le full stack généré dans la discussion en cours dans l'objectif que tu me livre un full stack totalement corrigé, fonctionnel et optimisé » ; correct-work ; correct-work (projet) en fin de chaîne.
- **Garde É1-INSTALL** : AMNESIE-DETECTEE (gen-plan/scripts/ensure-installed.py absent du profil — réinjection plateforme) → repli bootstrap canonique PM-INSTALL §3.2-c → **INSTALLE-REPARÉ rc=0** (installation 58 SHA 0 divergence · sweep §0 réparé 6 en-têtes · certification ALL PASS 6/6). Conformité : réparation uniquement car la garde était non amorçable (rc effectif ≠ 0) — aucune réinstallation sur rc=0.
- **Ancrage (KO-L003, dérivé du disque)** : clone 7ᵉ `KNOWLEDGE-repo/download/clone-session-web-220878ed-20261128-task12-optimisation-gen-plan.md` relu intégralement ; fin de discussion = directive Task 40 ; état disque : Task 39 CLOSE (suite 200, comparatif KPS parent vs full stack livré), arbre `kps-converter/` = 47 fichiers du zip + 1 artefact de build, Task 40 sans aucun artefact antérieur (constaté : 0 fichier plan/rapport/verdict).
- **Source de vérité photo** : `upload/réservoir standard_2.jpg` = document papier MO-MF-013-F « Assemblage Standard — Sous assemblage du tank fuel », TA-S-3055-020, Modèle S/P/H, Page de QA 6-425/430, rév. D (23/09/2024), cachet de réception rouge 21 OCT. 2024. Faits extraits et vérifiables :
  - Signataires : Rédacteur Maxence DEGROOTE (Floteur qualité, 23 SEP. 2024) · **Approbateur Fabien BERNAERT (Team leader, 23 SEP. 2024)** · Vérificateur 1 CAMILLE DEBRUGNE (Team Leader FLQ/FLQ multilignes, 18 OCT. 2024) · Vérificateur 2 KAZUMI D. FUKU… (Assistant production / Quality control kaku S, 21 OCT. 2024).
  - Table révisions A-D : A 23/06/2022 Initialisation Bruno.W · B 10/01/2024 ECN 3597 · C 22/02/2024 Clarification suite défaut · D 23/09/2024 Ajout d'informations outillage (toutes DEGROOTE.M sauf A).
  - Nomenclature 7 pièces : ① 3J070-1002- VALVE(COOLANT) ×1 · ② 3J099-2737-1 BOLT(EN 1665,M8-60,C8.8) ×3 · ③ 3J037-3096- HOSE ×1 · ④ 3J033-9475- CLAMP ×2 (ligne surlignée vert) · ⑤ 3S205-0552- JOINT PIPE ×2 · ⑥ 3J037-3093- HOSE ×1 · ⑦ 3J099-0000-3 SCREW M5 ×1.
  - Étapes 1-5 : couples 12~13,5 Nm (13 Nm) et 9~11 Nm (10 Nm) ; visseuse 12V / visseuse 12V marquage jaune puissance 20 (surlignée orange, étapes 2 et 4) / clé dynamo ; douille ø 7 ; clé dynamométrique ; check sheet X en Pré. (étapes 1-5).
  - **Écarts photo ↔ seed détectés à l'ancrage** : (E-a) champ Approbateur absent du modèle, du seed, de l'API sérialisée, des exports et de l'UI — alors que la fiche porte 4 cases signature ; (E-b) annotation manuscrite « ④ CLAMP → 3J09900182 » de l'étape 2 absente du seed ; (E-c) libellé étape 2 du seed « ⑤ JOINT PIPE » au lieu du littéral source « ⑤ JOINT » (étape 4 du seed, elle, est littérale).

## Chaîne (step) — G1 → G2 → G3

- **G1** — environnement, build et suite existante
  - **T.1.1.** Installer les dépendances (racine, client, serveur) puis `prisma db push` + seed — critère de sortie : rc=0 sans erreur.
  - **T.1.2.** `npm run build` (client tsc -b + vite build ; serveur tsc) — critère : rc=0.
  - **T.1.3.** Suite Vitest existante — critère : N/N PASS rc=0 (comptage consigné).
- **G2** — tests fonctionnels en direct + fidélité photo + correctifs + optimisation
  - **T.2.1.** Script `scripts/task40-tests-api.sh` : les 11 contrats REST en direct contre le serveur démarré — health 200, liste+tri, fiche complète, création 201 puis 409+existingId au doublon (docNumber,revision), PUT remplacement transactionnel (enfants sans duplication), DELETE idempotent {true puis false}, demo reset (count=1), convert/parse depuis un texte dérivé de la photo (warnings visibles, jamais d'invention), vision/extract 501 explicite, exports markdown+json puis ré-import sans duplication, contrat d'erreur 400 { error, details:[{path,message}] } sur les routes.
  - **T.2.2.** Idempotence (4 règles) en direct : replay 2xx en cache avec même clé (Idempotency-Key) et même hash · 409 avant écriture si hash diffère · upload photo réelle `upload/réservoir standard_2.jpg` (2,4 Mo < 10 Mo) stocké sous SHA-256, ré-upload même contenu → même MediaAsset sans réécriture · ré-import export = mise à jour, 0 pièce/étape dupliquée.
  - **T.2.3.** Correctifs de fidélité photo (E-a, E-b, E-c) : ajout `approbateur` (schéma Prisma + seed + validation Zod + sérialisation API + exports markdown/json + UI client VueKps) ; seed étape 2 portant l'annotation manuscrite 3J09900182 et le libellé littéral « ⑤ JOINT » ; test de fidélité dédié ajouté à la suite (champ approbateur et annotation présents au GET).
  - **T.2.4.** Re-jeu complet après correctifs : build + tests + script API — critère : tout au vert ; optimisations mécaniques limitées aux défauts réellement observés (jamais de capacité simulée, jamais d'invention).
- **G3** — clôture de chaîne
  - **T.3.1.** correct-work (bloc) : arbitres de piliers au re-jeu (verify-correct-work, answer-key-checker, scan-jetons) + re-validation E8.
  - **T.3.2.** correct-work (projet) : harnais `scripts/verifier_cw_task40.py` (blocs G1-G3) + rapport `download/rapport-cw-task40-projet.md` + JSON de preuve, idempotent ×2.
  - **T.3.3.** Consignation worklog (suite d'ouverture + suite de clôture, dépôt puis hôte, parité byte-identique rétablie y compris la ligne de restauration plateforme É1-INSTALL) + miroirs dépôt des livrables + commits locaux ×2 ; PUSH NON demandé par la directive → aucun (KO-L009).
  - **T.3.4.** Livrables propriétaire : arbre `kps-converter/` corrigé + archive `download/kps-converter-corrigé.zip` + `download/rapport-task40-tests-fonctionnels-fullstack.md` + le présent plan + rapport CW.

## Answer key

- decision: D001
  criterion: "Environnement complet installé (dépendances racine/client/serveur, prisma db push, seed) et builds client (tsc -b + vite) et serveur (tsc) en succès."
  verification: "npm install ×3 rc=0 · npx prisma db push rc=0 · npx tsx src/seed.ts rc=0 avec count=1 · npm run build rc=0 (client + serveur) — sorties consignées au rapport."
  source: "directive propriétaire (full stack fonctionnel) + README.md Démarrage"
  priority: "P1"
  status: "verified"

- decision: D002
  criterion: "Suite Vitest existante au vert avant correctifs, puis re-jeu au vert après correctifs de fidélité (0 échec, comptage consigné)."
  verification: "npm test --prefix server → sortie vitest rc=0 N/N PASS (avant puis après correctifs)."
  source: "directive propriétaire (totalement corrigé) + README qualité 26 tests"
  priority: "P1"
  status: "verified"

- decision: D003
  criterion: "Les 11 contrats REST testés en direct contre le serveur démarré (health 200, liste triée, fiche complète, 201 puis 409+existingId, PUT transactionnel sans duplication, DELETE idempotent true/false, demo reset count=1, convert/parse texte dérivé de la photo avec warnings sans invention, vision 501 explicite, exports + ré-import sans duplication, contrat 400 { error, details:[{path,message}] })."
  verification: "scripts/task40-tests-api.sh rc=0 avec verdict attendu par route journalisé au rapport + re-jeu."
  source: "directive propriétaire (tests fonctionnels cohérents) + README Contrats API"
  priority: "P1"
  status: "verified"

- decision: D004
  criterion: "Idempotence 4 règles vérifiée en direct : replay 2xx en cache (même Idempotency-Key + même hash), 409 avant écriture si hash diffère, upload photo réelle stocké sous SHA-256 avec dédup (ré-upload même contenu → même MediaAsset), ré-import d'un export = mise à jour sans doublon."
  verification: "réponses API du script (ids identiques, counts stables) consignées au rapport."
  source: "README Idempotence (4 règles) + directive (fonctionnel et optimisé)"
  priority: "P1"
  status: "verified"

- decision: D005
  criterion: "Fidélité photo corrigée : champ approbateur ajouté (schéma Prisma, seed, Zod, sérialisation API, exports markdown/json, UI client) portant « Fabien BERNAERT (Team leader) » ; annotation manuscrite « ④ CLAMP → 3J09900182 » consignée à l'étape 2 du seed ; libellé étape 2 littéral source « ⑤ JOINT » (comme l'étape 4) ; test de fidélité dédié ajouté."
  verification: "GET /api/standards/:id expose approbateur et annotation (curl au rapport) + test dédié PASS au re-jeu vitest."
  source: "photo upload/réservoir standard_2.jpg (faits extraits) + écarts E-a/E-b/E-c du plan"
  priority: "P1"
  status: "verified"

- decision: D006
  criterion: "Upload de la photo réelle upload/réservoir standard_2.jpg (≈ 2,4 Mo < 10 Mo) via POST /api/uploads réussi ; déduplication SHA-256 prouvée (2ᵉ upload → même MediaAsset, pas de réécriture disque)."
  verification: "réponses API id identiques + hash sha256sum photo au rapport."
  source: "directive propriétaire (grâce à la photo) + README uploads SHA-256"
  priority: "P1"
  status: "verified"

- decision: D007
  criterion: "correct-work (bloc) : arbitres de piliers AU VERT en re-jeux frais (verify-correct-work, answer-key-checker, scan-jetons) + re-validation E8 PASS 5/5."
  verification: "python3 scripts/verify-correct-work.py rc=0 · python3 scripts/answer-key-checker.py rc=0 · python3 scripts/task15-scan-jetons.py rc=0 · check_plan_protocol P1-P5 PASS au re-jeu."
  source: "directive propriétaire (correct-work) + correct-work v2.12.x"
  priority: "P1"
  status: "verified"

- decision: D008
  criterion: "correct-work (projet) en fin de chaîne : harnais scripts/verifier_cw_task40.py verdict global PASS (pire des blocs), rapport download/rapport-cw-task40-projet.md hôte+dépôt byte-identiques, consignation worklog suites 201-202 parité byte-identique, commits locaux ×2, français exclusif ; PUSH NON demandé → aucun exécuté (KO-L009)."
  verification: "python3 scripts/verifier_cw_task40.py → rc=0 verdict PASS + cmp worklog hôte/dépôt silencieux + cmp rapport hôte/dépôt silencieux + idempotence ×2 (JSON de preuve)."
  source: "directive propriétaire (correct-work(projet) en fin de chaîne) + règle d'or n°6"
  priority: "P1"
  status: "verified"

#token estimé total : ≈ 5 500 (G1 1 200 · G2 2 500 · G3 1 800) — contingence ×1,2 ⇒ budget global ≈ 6 600

## Orchestration des disciplines (É5-DISCIPLINES — routage-disciplines.py --declencheur step --complexite COMPLEXE)

socle commun : context-engineering, loop-engineering, graph-engineering, harness-engineering, prompt-engineering — disciplines mobilisées : context-engineering (photo + état disque vs mémoire), graph-engineering (traçabilité faits photo → seed → tests), harness-engineering (script API + harnais verifier_cw_task40.py), loop-engineering (re-jeux build/tests/API ×2), prompt-engineering (français exclusif, rapport cohérent) — source : gen-plan/references/disciplines-mobilisation.md (R4 — source unique, jamais dupliquée).

## Hooks de validation (E8)

Horodatage plan : 2026-12-20

**Verdict E8 : PASS (5/5)** — P1 plan présent (hôte + miroir dépôt) · P2 answer key D001-D008 criterion/verification · P3 plan journalisé au worklog (R5) · P4 PLAN-AFFICHE dans la même entrée · P5 verdict E8 consigné dans le plan — scellé AVANT exécution. Horodatage vérifié : 2026-12-20
