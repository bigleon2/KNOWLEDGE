# Rapport correct-work (projet) --bloc — Task 37 : reproduction kps-converter

Arbitre : `scripts/verifier_cw_task37.py` (correct-work v2.12.2, mode PROJET) · 2026-11-30 · session web-92d3e6e0.

## Verdict : **PASS — 10/10 blocs** (pire des blocs, §1.4)

| # | Bloc | Verdict | Preuve |
|---|---|---|---|
| B1 | Plan + answer key D001-D010 | PASS | plan 15 030+ car., 10 décisions vérifiables, horodatage E8 vérifié 2026-11-30, P1-P5 ALL PASS + answer-key-checker 16/16 |
| B2 | Arbre monorepo reproduit | PASS | 48 fichiers sources ; 25 attendus critiques présents (client 6 vues + composant cerclé, server 11 contrats, prisma, docker, docs) |
| B3 | Schéma Prisma 5 modèles | PASS | Standard / NomenclatureItem / Etape / MediaAsset / IdempotencyRecord ; unique(docNumber, revision) ; cascade enfants |
| B4 | Seed §4 TA-S-3055-020 canonique + transaction | PASS | UPSERT (docNumber, revision), enfants deleteMany+create ; Takt 150 s, SWIP 1, temps 57/36/14/27/10 |
| B5 | 11 contrats REST + erreur unifiée | PASS | health/standards CRUD+409+existingId/demo-reset/convert-parse/uploads/vision 501/exports md+json ; 400 { error, details:[{path,message}] } |
| B6 | Idempotence 4 règles | PASS | requestHash SHA-256 (méthode+chemin+corps+empreinte fichier, multer AVANT la garde), cache 2xx re-servi en 200, 409 avant écriture, purge 7 j, uploads <sha256>.extension dédupliqués |
| B7 | Miroir kpsAudit + simulateur | PASS | octets identiques 6212 = 6212 (test dédié PASS) ; simulateur round(0,7/0,2/0,1 × takt/M) ; jauge masquée si takt null ; print A4 paysage ; « Définir le Takt Time avant de simuler » |
| B8 | Tests 26/26 (re-jeu réel) | PASS | vitest run → **26 passed (26)** (re-exécuté par l'arbitre lui-même) |
| B9 | Docker 15/15 + zip + rapport | PASS | verifier_docker_task37.py 15/15 ; kps-converter-src.zip 2,5 Mo (58 fichiers, 0 node_modules/secret) ; rapport §8.7 présent |
| B10 | KO-L009 + réserves | PASS | scan github_pat_/ghp_ sur l'arbre : 0 jeton ; réserves Docker réel / vision 501 / temps démonstration / Méthodes consignées au rapport |

## Findings corrigés en vol (boucle §1.1, max 1 round/artefact)

1. **F1 (S3, corrigé)** — `DATABASE_URL` système du sandbox primait sur le `.env` Prisma (base 0 octet, « already in sync ») : URL forcée + `.env` corrigé (chemin `file:` relatif au dossier du schéma). Rejeu : 5 tables, seed ×2.
2. **F2 (S3, corrigé)** — `cwd` du `db push` du beforeAll résolvait `src/` → `Could not find Prisma Schema` : corrigé en `__dirname/../..`. Rejeu : suite tests exécutable.
3. **F3 (S4, corrigé)** — fixture JSON du test 18 incomplète (pas de préparé/vérifié → audit 90 %) : complétée — même leçon que la fixture CSV décalée Task 5 (vérifier la donnée de test avant d'incriminer le code).
4. **F4 (S3, corrigé)** — schéma Zod refusait les `null` des exports (ré-import impossible) : champs optionnels `nullable().optional()` (règle d'idempotence n°4 : l'export doit être re-importable).
5. **F5 (S3, corrigé)** — le rejeu d'idempotence renvoyait le statut d'origine (201) au lieu de 200, et l'écriture du cache n'était pas attendue avant la réponse : rejeu = 200 avec corps d'origine, cache écrit avant envoi.
6. **F6 (S3, corrigé)** — upload > 10 Mo renvoyait 500 (LIMIT_FILE_SIZE non traité) : middleware d'erreur → 413 au format unifié.
7. **F7 (S4, corrigé)** — 6 erreurs de typage TS (Buffer narrowing, types Prisma stricts, null/undefined, Standard/StandardApi, champ error upload, expression ambiguë EditeurTemps) : corrigées, tsc 0 erreur ×2.
8. **F8 (faux positif, arbitre recalibré)** — B10 cherchait « vision » en minuscule alors que le rapport écrit « Vision 501 » : prédicateur insensible à la casse (livrable intact — précédent Task 5 : recalibrage du vérificateur, jamais ajuster la réalité en amont de la vérifier).

## Réserves (documentées, non bloquantes — héritées de Task 5)

- `docker compose up -d --build` réel à valider sur poste équipé (binaire absent du sandbox — vérification manuelle mécanisée 15/15 seule exécutable ici).
- `POST /api/vision/extract` : 501 explicite tant qu'aucun fournisseur vision n'est câblé (l'application ne simule jamais une capacité absente).
- Temps de la fiche démo = valeurs de démonstration du seed §4 — chronométrages terrain à faire valider par le service Méthodes.
- 3 photos du zip propriétaire d'origine non récupérables (hôte recyclé) : remplacées par la photo du même document MO-MF-013-F archivée au dépôt — écart consigné (`docs/source/LISEZMOI.md`).
- Vérification navigateur 11/11 (agent-browser) non rejouée ce tour — l'API est prouvée par les 26 tests automatisés.

## Preuves complémentaires

- Checklist §8 : `download/rapport-task37-checklist.md` (7 points prouvés, 6 échecs documentés cause → fix → rejeu).
- Rapport machine : `scripts/cw-task37-projet-report.json` (10 blocs, verdict PASS).
- Rapport Docker : `scripts/cw-task37-docker-report.json` (15 contrôles PASS).

*Scellé sans secret — 0 jeton manipulé (KO-L009).*
