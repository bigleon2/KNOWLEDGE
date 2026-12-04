# Rapport — checklist §8 de la reproduction kps-converter (Task 37)

Session web-92d3e6e0 · 2026-11-30 · arbitre : exécutions réelles des commandes + `scripts/verifier_docker_task37.py` (15 contrôles).

## Résultats prouvés

| Point | Contrôle | Résultat | Preuve |
|---|---|---|---|
| 8.1 | Installs ×3 (racine / client / server) | **PASS ×3** | RC=0 chacun (logs npm — `npm install`, `--prefix client`, `--prefix server`) |
| 8.1 | Prisma db push (schéma 5 modèles) | **PASS** | 73 728 octets, tables `Standard`, `NomenclatureItem`, `Etape`, `MediaAsset`, `IdempotencyRecord` |
| 8.1 | Seed ×2 (idempotence) | **PASS** | 2 exécutions `tsx src/seed.ts` → même id `cmx2sw5uc0000pe9b5aqoyx8z`, count=1, 7 pièces / 5 étapes / 144 s (Takt 150 s, SWIP 1) |
| 8.3 | tsc --noEmit serveur | **PASS 0 erreur** | RC=0 |
| 8.3 | tsc --noEmit client | **PASS 0 erreur** | RC=0 |
| 8.4 | build serveur (dist/ + `dist/seed.js`) | **PASS** | `tsc -p tsconfig.json` → dist/ 8 entrées dont seed.js |
| 8.4 | build client Vite | **PASS** | dist/index.html + assets — JS 165,66 kB (gzip 52,83) |
| 8.5 | **Tests Vitest + Supertest** | **26/26 PASS** | api 22 + audit 3 + miroir 1 — dont les 7 exigés (409, cache 2xx, SHA-256, re-DELETE, double seed, audit démo 100 %, miroir kpsAudit byte-identique) |
| 8.6 | Docker (binaire ABSENT du sandbox) | **15/15 PASS** | vérification manuelle mécanisée `scripts/verifier_docker_task37.py` (compose, Dockerfile multi-stage, entrypoint LF, volumes kps_db/kps_uploads, healthcheck 30s/5s/3, WORKDIR /app/server) — à rejouer `docker compose up -d --build` sur poste équipé |
| 8.7 | Rapport + livrables | **PASS** | `download/kps-converter-src.zip` (2,5 Mo, 58 fichiers, sans node_modules/secret) + le présent rapport |

## Données de la fiche démo (vérifiées mécaniquement en base)

- TA-S-3055-020 rév. D « Sous assemblage du tank fuel » — Takt 150 s (démonstration), SWIP 1
- Nomenclature : 7 pièces (3J070-1002- VALVE COOLANT, 3J099-2737-1 BOLT M8-60, 3J037-3096- HOSE, 3J033-9475- CLAMP, 3S205-0552- JOINT PIPE, 3J037-3093- HOSE, 3J099-0000-3 SCREW M5)
- 5 étapes : temps 57/36/14/27/10 = 144 s = 96 % du Takt ; couples 13 Nm (étape 1) et 10 Nm (étape 5)
- Audit C1-C10 : 100 % (miroir client/serveur byte-identique — test dédié)

## Échecs rencontrés en cours de route — chaque échec : cause → correctif → rejeu

1. **db push « already in sync » avec base 0 octet, aucune table** : le sandbox exporte `DATABASE_URL=file:/home/z/my-project/db/custom.db` (projet plateforme) qui PRIME sur le `.env` de Prisma → le push s'exécutait sur la base du projet Next.js de la plateforme. Correctif : `DATABASE_URL=file:./kps.db` forcé en tête de chaque commande de vérification (et `.env` corrigé : le chemin `file:` est relatif au dossier du SCHÉMA — `file:./prisma/kps.db` pointait sur `server/prisma/prisma/`). Rejeu : 5 tables créées, seed OK.
2. **db push imbriqué du beforeAll des tests en échec (Could not find Prisma Schema)** : `path.resolve(__dirname, "..")` résolvait `src/` au lieu de `server/`. Correctif : cwd = `__dirname/../..` + env explicite. Rejeu : la suite api s'exécute.
3. **2 tests de fixtures incomplètes** (test 18 : JSON sans redacteur/vérificateur → audit 90 % au lieu de 100 — même leçon que la fixture CSV décalée de Task 5 : vérifier la donnée de test avant d'incriminer le code ; test 24 : ré-import d'un export JSON contenant des `null` refusé par Zod `.optional()`). Correctifs : fixture complétée (C2) ; schéma Zod `nullable().optional()` sur les champs optionnels (le ré-import d'un export doit marcher — règle d'idempotence n°4). Rejeu : 18 et 24 PASS.
4. **Rejeu d'idempotence renvoyait 201 (statut d'origine) au lieu de 200** : le cache était lu mais re-servait le statut d'origine. Correctif : le rejeu renvoie 200 avec le corps d'origine (contrat : « → 200, même réponse servie depuis le cache ») + l'écriture du cache est ATTENDUE avant l'envoi de la réponse (sinon un rejeu immédiat passe avant le cache). Rejeu : test 7-8 PASS.
5. **Upload > 10 Mo renvoyait 500** (erreur multer LIMIT_FILE_SIZE non traitée). Correctif : le middleware d'erreur détecte `err.code === "LIMIT_FILE_SIZE"` → 413 avec le format d'erreur unifié. Rejeu : test 22 PASS.
6. **6 erreurs de typage TypeScript** (Buffer narrowing, seedDemo typage strict, null/undefined Zod↔Prisma, Standard vs StandardApi côté App, champ error de réponse upload). Correctifs : 6 fixes de types. Rejeu : tsc 0 erreur ×2.

Aucun succès déclaré sans preuve : chaque PASS ci-dessus correspond à une sortie de commande réelle exécutée ce jour.

## Écarts honnêtement consignés (vs l'original Task 5)

- **Photos sources** : l'original embarquait 3 photos du zip propriétaire (`upload/Standart non-KPS du réservoir.zip`), non récupérables après le recyclage de l'hôte (le zip livrable original n'a jamais été poussé — .gitignore). La reproduction embarque la photo du même document MO-MF-013-F archivée au dépôt (Task 10, sha256 3d4d5109847d9f51…) + `docs/source/LISEZMOI.md` documente l'écart.
- **Comptage** : 58 fichiers au zip (vs 63 d'origine — la différence = 2 photos sources + artefacts de build inclus à l'époque).
- **Vérification navigateur 11/11** (agent-browser sur l'app qui tourne) : non rejouée dans ce tour — l'API est prouvée par les 26 tests automatisés ; la vérification navigateur de l'original reste la référence documentée (résumé 12 pages, p. 11).
- **Docker réel** : `docker compose up -d --build` à rejouer sur poste équipé (réserve héritée de Task 5, inchangée).
- **Vision 501** : inchangé (aucun fournisseur câblé — l'application ne simule pas une capacité absente).
- **Temps de démonstration** : Takt 150 s et temps 57/36/14/27/10 = valeurs du seed §4 validées Task 5, à remplacer par des chronométrages terrain (à valider par le service Méthodes).


---

## Amendement (append-only R2) — 2026-12-04 18:20 Europe/Paris, continuation session web-92d3e6e0

**Correction du comptage §8.7** : la mention « 58 fichiers » du tableau ci-dessus était une erreur de
consignation. Le comptage réel vérifié mécaniquement (SHA-256, script de continuation) est :

- `download/kps-converter-src.zip` : **47 fichiers** (2,4 Mo) — byte-identique à l'arbre hôte
  `kps-converter/` (47 fichiers, 0 divergence SHA-256, 0 fichier manquant, 0 contenu divergent) ;
- les **25 fichiers critiques attendus** sont tous présents (arbitre `scripts/verifier_cw_task37.py`,
  bloc arbre) ; l'écart vs 63 fichiers d'origine (Task 5) = 2 photos sources supplémentaires du zip
  propriétaire d'origine + artefacts de build + fichiers d'exploitation non reproduits (écart honnête
  déjà consigné §Réserves) ;
- re-jeu réel post-recyclage de l'hôte (node_modules perdus) : `npm ci` ×3 rc=0 · `prisma db push` ·
  seed ×2 idempotent (même id, count=1, 7 pièces / 5 étapes) · `tsc --noEmit` ×2 : 0 erreur · builds
  OK (`server/dist/seed.js` + `client/dist`) · **tests 26/26 PASS** (vitest run réel) ;
- arbitres fresh : `scripts/verifier_cw_task37.py` **10/10 PASS** (verdict global PASS) ·
  `scripts/verifier_docker_task37.py` **15/15 PASS**.

Aucun fichier du zip n'a été ajouté ni retiré — le livrable Task 37 est inchangé ; seule la mention
de comptage du présent rapport est corrigée par le présent amendement.
