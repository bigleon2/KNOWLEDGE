# Comparatif — Convertisseur KPS (discussion parente) vs full stack reproduit (notre discussion)

> **Task 39 · 2026-12-19 · session web-92d3e6e0, chat 257990c2** — gen-plan (step) · correct-work v2.12.2 · KO-L003 : chaque chiffre ci-dessous est dérivé du disque et tracé à sa source dépôt ; aucun fait inventé.

## §0 — Méthode et sources

La discussion parente (session web-220878ed, chat 11059801 — lien de partage `https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09`) n'est pas lisible côté assistant (page applicative JS, contenu non chargé). Les **clones scellés du dépôt** — dont c'est précisément la fonction (auto-suffisance S1-S8) — font foi :

| Source | Contenu mobilisé |
|---|---|
| `download/clone-session-web-220878ed-20261123-task5-kps2.md` (2ᵉ clone, thématique convertisseur) | §2 artefacts : identité, stack, 63 fichiers, zip 7,6 Mo, 7 bugs |
| `download/resume-fullstack-kps-converter-bluetech.pdf` (Task 9 parent, 12 p. — texte extrait à `download/task37-extraction-resume-fullstack.md`) | mission, architecture, 11 contrats, 4 règles d'idempotence, C1-C10, simulateur, déploiement, preuves |
| `download/clone-session-web-220878ed-20261127-conversion-kps.md` (5ᵉ clone, Tasks 9-10) | filiation Tasks 9-10 : résumé blue-tech, conversion du standard, seed canonique |
| `download/clone-session-web-220878ed-20261128-task12-optimisation-gen-plan.md` (7ᵉ clone, dernier général) | héritage Tasks 1-12, KPS = Kubota Production System, état final parente |
| `worklog.md` (entrée Task 5, ligne 68) | exécution G1-G6 du PM KPS-2 v2.1, checklist 6/6, navigateur 11/11, zip 7,6 Mo/63 fichiers |
| `download/plan-task37-reproduction-kps-converter.md` + `download/rapport-task37-checklist.md` (notre discussion) | périmètre D001-D010 de la reproduction, checklist §8, échecs, amendement 47 fichiers |
| arbre `kps-converter/` + `download/kps-converter-src.zip` (notre discussion) | relevé mécanique : 47 fichiers au zip (+ 11 entrées répertoires = 58 entrées listées), arbre = 47 fichiers + 1 artefact de build (`client/tsconfig.tsbuildinfo`, régénéré par le re-jeu tsc du 2026-12-04) |

**Identité des deux objets** : le convertisseur KPS de la discussion parente est l'application **originale** générée en exécution directe du PM KPS-2 v2.1 (contrat §1-§8, Task 5, 2026-11-23) ; le full stack de notre discussion est sa **reproduction à l'identique** depuis les spécifications documentées (Task 37, 2026-11-30) — le code original n'étant plus récupérable (zip jamais poussé au dépôt, hôte recyclé). KPS = **Kubota Production System** exclusivement (jamais Kawasaki/VW — PM KPS-2 §0).

## §1 — Tableau comparatif cohérent

| Dimension | Convertisseur KPS — discussion parente (Task 5, original) | Full stack — notre discussion (Task 37, reproduction) |
|---|---|---|
| **Date / session** | 2026-11-23 · web-220878ed (chat 11059801) | 2026-11-30 · web-92d3e6e0 (chat 257990c2) |
| **Voie de génération** | Exécution directe du PM KPS-2 v2.1 (contrat §1-§8 — 8 groupes de conception) | Reproduction depuis les 4 sources documentées du dépôt (clone Task 5, résumé 12 p., worklog, extraction JSON) |
| **Mission** | Convertir les standards d'assemblage mécanique non-KPS (fiche atelier MO-MF-013-F) en **versions KPS d'eux-mêmes** (fiche KPS Standardized Work) | Identique — périmètre confirmé par amendement E13 : « convertir des standards en des versions KPS d'eux-mêmes » |
| **Règle de non-invention** | « Ne recopie que ce qui est lisible, signale le reste » — warnings « à compléter manuellement », vision 501 explicite | Identique — même contrat, warnings exigés par le PM, vision 501 inchangée |
| **Taille livrable** | 63 fichiers · zip `kps-converter-src.zip` **7,6 Mo** (jamais poussé — hôte recyclé) | **47 fichiers** au zip · 2,5 Mo — arbre hôte byte-identique (SHA-256 : 0 manquant, 0 divergence) ; écart = 2 photos sources supplémentaires + artefacts de build + fichiers d'exploitation non reproduits |
| **Client** | React 18 + Vite 5 + TypeScript + Tailwind (port 5173) | React 18.3.1 + Vite 5.4 + TypeScript 5.6 + Tailwind 3.4 (port 5173) — mêmes versions majeures |
| **Vues client** | 6 vues §6 du PM : sélecteur + reset démo, VueKps, EditeurTemps, ImportNonKps, PhotosVignettes, PanneauAudit | Identique — 6 vues aux mêmes rôles (composants `SelecteurFiches`, `VueKps`, `EditeurTemps`, `ImportNonKps`, `PhotosVignettes`, `PanneauAudit`) |
| **Composant cerclé** | CSS pur ①..⑩, aucune police d'icônes — rendu d'impression identique quel que soit le poste | Identique (`NumeroCercle.tsx`, CSS pur ①..⑩) |
| **Impression** | Fiche KPS imprimable A4 paysage, navigation masquée | Identique |
| **Simulateur de temps** | Déterministe 70/20/10 : round(0,7/0,2/0,1 × takt/M) → 21/6/3 sur la démo ; bouton désactivé sans Takt | Identique (même formule, 21/6/3 sur la démo) |
| **Serveur** | Express + TS + Zod + Prisma 6 + SQLite (port 3001) | Express 4.21 + Zod 3.24 + Prisma 6.11 + SQLite (port 3001) |
| **Modèle de données** | 5 modèles Prisma (Standard, NomenclatureItem, Etape, MediaAsset, IdempotencyRecord), UNIQUE(docNumber, revision), enfants en tables liées (pas de listes natives SQLite) | Identique — schéma §3 « 0 écart » (plan D003), mêmes 5 tables |
| **API** | 11 contrats REST + format d'erreur unifié 400 { error, details } | Identique — 11 routes (plans D005 : health, standards CRUD, demo/reset, convert/parse, uploads, vision/extract 501, export markdown\|json) |
| **Idempotence** | 4 règles : UPSERT seed transactionnel · requestHash SHA-256 + Idempotency-Key (cache 2xx / 409 avant écriture / purge > 7 jours) · uploads `<sha256>.ext` · ré-import export sans duplication | Identique — mêmes 4 règles ; 2 raffinements mécaniques (voir §4) |
| **Audit qualité** | C1-C10, miroir client/serveur **byte-identique** garanti par test dédié, fiche démo 100 % | Identique — `kpsAudit.ts` serveur + miroir client, test d'identité byte à byte (1 des 26 tests) |
| **Fiche démo** | TA-S-3055-020 « Sous assemblage du tank fuel » rév. D : 7 pièces, 5 étapes, 144 s / Takt 150 s (96 %), SWIP 1, audit 100 % | Identique — mêmes données canoniques (extraction JSON source), mêmes 7 pièces et 5 étapes, couples 13 Nm / 10 Nm |
| **Docker** | Multi-stage Node 20 Alpine, compose volumes `kps_db`/`kps_uploads`, healthcheck 30s/5s/3, entrypoint LF verbatim, WORKDIR /app/server | Identique — mêmes fichiers (Dockerfile, compose, entrypoint), WORKDIR hérité de la leçon bug #2 du parent |
| **docs/source** | 3 photos du zip propriétaire (MO-MF-013-F / TA-S-3055-020) | 1 photo — la même fiche archivée à la Task 10 de la parente (sha256 3d4d5109847d9f51…) + `LISEZMOI.md` documentant l'écart (photos originales non récupérables) |
| **Tests automatisés** | **26/26** Vitest + Supertest (dont les 7 exigés : 409, cache 2xx, SHA-256, re-DELETE, double seed, audit 100 %, miroir) | **26/26** (api 22 + audit 3 + miroir 1) — mêmes 7 exigés |
| **Vérification navigateur** | **11/11** scénarios agent-browser (audit 100 %, jauge 96 %, simulateur, import + 409 UX, reset, impression A4, 0 erreur console) | Non rejouée — la référence documentée reste le résumé 12 p. (p. 11) de l'original ; l'API est prouvée par les 26 tests |
| **Vérification Docker** | Manuelle mécanisée **15/15** (binaire absent du sandbox de génération) | Manuelle mécanisée **15/15** (`verifier_docker_task37.py`) — `docker compose up -d --build` à rejouer sur poste équipé (réerves des deux côtés) |
| **Compilation** | tsc --noEmit 0 erreur ×2 (client + serveur), build Vite, dist/seed.js | Identique — tsc 0 erreur ×2, build Vite (JS 165,66 kB gzip 52,83), dist/seed.js ; **re-jeu post-recyclage du 2026-12-04** : npm ci ×3, seed ×2 idempotent (même id, count=1), tests 26/26 — reproductibilité prouvée |
| **Correct-work** | --bloc **9/9** (7 findings corrigés, 3 réserves) + CW projet résumé Task 9 21/21 | Projet **10/10** (`verifier_cw_task37.py`) + docker **15/15** ; harnais re-jouable à froid |
| **Bugs/échecs documentés** | **7** (cause → fix → rejeu) : stub @prisma/client, WORKDIR Dockerfile, apostrophes JSX, typages detecterQg, fixture CSV décalée, YAML PORT entier, faux positifs CW | **6** : DATABASE_URL plateforme primant sur .env, path beforeAll des tests, 2 fixtures incomplètes, rejeu cache 201→200 + écriture cache avant réponse, upload > 10 Mo 500→413, 6 typages TS |
| **État du code** | Non récupérable (zip jamais poussé, hôte recyclé) — documenté par 4 sources dépôt | Vivant au dépôt : arbre `kps-converter/` + zip byte-identiques, re-jeu intégral réussi le 2026-12-04 |
| **Documentation** | Résumé blue-tech 12 p. (Task 9, 3 schémas, CW 21/21) + checklist §8.7 (6/6, 7 points prouvés, 4 échecs documentés) | Plan E8-scellé D001-D010 + checklist §8 (amendée : 47 fichiers) + rapport CW 10/10 + le présent comparatif |

## §2 — Ce que la reproduction apporte de plus (rafinements mécaniques, tracés)

| # | Raffinement de la reproduction Task 37 | Source |
|---|---|---|
| 1 | Rejeu idempotent renvoie **200** avec le corps d'origine (l'original resservait le statut d'origine 201) — conforme au contrat « → 200, même réponse servie depuis le cache » du résumé 12 p. | rapport-task37-checklist, échec n° 4 |
| 2 | Écriture du cache AVANT l'envoi de la réponse (sinon un rejeu immédiat passe avant le cache) | idem |
| 3 | Upload > 10 Mo → **413** explicite via le format d'erreur unifié (l'original renvoyait 500 sur LIMIT_FILE_SIZE) | échec n° 5 |
| 4 | Zod `nullable().optional()` sur les champs optionnels : le ré-import d'un export JSON contenant des `null` fonctionne (règle d'idempotence n° 4 renforcée) | échec n° 3 |
| 5 | `.env` Prisma corrigé (chemin `file:` relatif au dossier du schéma) — diagnose du conflit `DATABASE_URL` plateforme | échec n° 1 |

## §3 — Écarts assumés (consignés des deux côtés, jamais masqués)

1. **Photos sources** : 3 photos du zip propriétaire original (non récupérables) → 1 photo archivée au dépôt (même fiche MO-MF-013-F, sha256 3d4d5109847d9f51…) + LISEZMOI.md d'écart.
2. **Comptage** : 63 fichiers (original) vs 47 (reproduction) — l'écart = 2 photos sources supplémentaires + artefacts de build + fichiers d'exploitation de l'époque ; l'amendement du 2026-12-04 a corrigé la mention erronée « 58 fichiers » en 47 vérifiés SHA-256.
3. **Vérification navigateur 11/11** : non rejouée dans la reproduction — la référence documentée reste celle de l'original.
4. **Docker réel** : à rejouer `docker compose up -d --build` sur poste équipé (réerves identiques des deux côtés — binaire absent des deux sandbox).
5. **Vision 501 / temps de démonstration** : inchangés — aucune capacité simulée, Takt 150 s et temps 57/36/14/27/10 = valeurs de démonstration à valider par le service Méthodes.

## §4 — Synthèse

La comparaison montre une **identité de conception totale** : même mission (standard non-KPS → version KPS de lui-même), même monorepo client/serveur, mêmes 11 contrats REST, mêmes 4 règles d'idempotence, même audit C1-C10 en miroir byte-identique, mêmes données de fiche démo (7 pièces, 5 étapes, 144 s / Takt 150 s, audit 100 %), même déploiement Docker mono-conteneur. La reproduction diffère uniquement par ce que l'historique a rendu irrécupérable (2 photos, artefacts) et par **cinq raffinements mécaniques** qui durcissent des contrats que l'original avait écrits mais imparfaitement exécutés (200 vs 201 au rejeu, 413 vs 500, ré-import null-tolérant, cache écrit avant réponse, .env). En retour, la reproduction a prouvé ce que l'original n'avait jamais eu à prouver : la **reproductibilité intégrale depuis la documentation seule** (re-jeu du 2026-12-04 : installs, seed idempotent, tsc, 26/26 tests, arbitres 10/10 + 15/15), validant au passage la fonction d'auto-suffisance des clones du dépôt — la discussion parente a été reconstruite fidèlement sans son code ni son lien de partage.

---
*Sources : clone-session-web-220878ed-20261123-task5-kps2.md §2-§3 · resume-fullstack-kps-converter-bluetech.pdf (extraction task37) · clone-session-web-220878ed-20261127-conversion-kps.md · clone-session-web-220878ed-20261128-task12-optimisation-gen-plan.md §1.0 · worklog.md entrées Task 5 / Task 37 / Task 38 · plan-task37-reproduction-kps-converter.md (D001-D010) · rapport-task37-checklist.md + amendement 2026-12-04 · arbre kps-converter/ + zip (relevé mécanique Task 39).*
