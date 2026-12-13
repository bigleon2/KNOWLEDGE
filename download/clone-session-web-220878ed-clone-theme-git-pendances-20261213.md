# CLONE THÉMATIQUE — Git/partage/push et pendances propriétaires (PATs, fusions concurrentes, cron, lien de partage z.ai)

> Session `web-220878ed-c362-40f9-b12a-5aa08335c14d` · chat `11059801-f545-4b90-993f-ee8388b25b2b` · canal `zai-web` · fuseau Europe/Paris · langue FRANÇAIS exclusif (règle d'or n°6).
> **Garde mono-source (v2.3.2)** : ce clone se suffit AU PÉRIMÈTRE du thème ; toute demande hors périmètre → orienter vers le clone complet 18ᵉ `clone-session-web-220878ed-20261213-suite219-archive-complete.md` (§0bis). Zéro improvisation hors ancrage.
> **Génération** : delta ALL 2026-12-13 — cache §1.13 (clone 17ᵉ, coupe suite 215) ; périmètre : suites 212, 214 (héritage 20261212) + 216, 218, 219 + solution partage du tour 220 (héritage antérieur : cf. clone thématique `git-pendances` du 2026-11-29, byte-stable).

## §0 — RÈGLE ZÉRO (rappel) + §0bis — EXCLUSIONS

Règle zéro : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est reconstruit à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ».
Bootstrap canonique obligatoire à chaque activation, arbitres fresh avant tout commit (note d'exploitation).

**EXCLUSIONS (hors périmètre de ce clone — pointeurs)** :
- Thème `gen-plan-optimisation` → clone thématique `gen-plan-optimisation` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `installation-ecosysteme` → clone thématique `installation-ecosysteme` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `clone-chat-archivage` → clone thématique `clone-chat-archivage` 2026-12-13 + clone complet 18ᵉ §1bis.
- Faits transverses (PATs cumulées, chronologie des suites) → index ALL 2026-12-13, section « Faits transverses » (jamais injectés ici — check 9(a)).

## §1 — SESSIONS DU THÈME (suites 212+214 héritées + 216, 218, 219 + tour 220)

| Session | Contenu |
|---------|---------|
| Task 49 / suite 212 (hérité) | Atterrissage pendance push suite 211 — PAT trace 1a26626e90230e6d, fetch sans concurrent, FAST-FORWARD 0c1d327f, arbitres AU VERT avant push, parité 0, KO-L009. |
| Task 51 / suite 214 (hérité) | Atterrissage AVEC concurrent — fusion `merge origin/main -X ours` cc18b732, arbre canonique local préservé byte-identique, historique plugin retenu, push one-shot → parité 0. |
| Task 53 / suite 216 | Push one-shot `2eb91da3..58a43057` (PAT trace 1a2686448713da55 — 5ᵉ trace cumulée), pendance suite 215 résorbée, parité vérifiée par fetch post-push. |
| Task 54 / suite 218 | Atterrissage divergence plugin suite 217 : origin avancé bceb7011 (consignation 217 seule via plugin) vs commit local complet 238f8725 → fusion `merge origin/main -X ours`, arbre canonique préservé (diff vide vérifié), consignation byte-identique local/origin (cmp avant fusion), historique plugin retenu, AUCUNE PERTE. |
| Task 55 / suite 219 | PUSH one-shot ×2 avec PAT trace 1a26dd35f8d65fa5 (6ᵉ trace) : `bceb7011..9b4c4453` (3 commits pendance 217/218 + entrée 219) puis `9b4c4453..cc98d81f` (verdicts frais) — pendance push DEPUIS LA SUITE 217 RÉSORBÉE, parité 0/0, KO-L009 respecté (jeton inline unique, sortie désensibilisée sed, 0 persistance vérifiée : URL distante propre, pas de helper, rien dans .git). |
| Tour 220 (ce tour) | Solution lien de partage z.ai : bouton « Partager » HS depuis plusieurs mois — route API vérifiée mécaniquement (`POST /api/v1/chats/{id}/share` → 405 en GET = POST-only, 403 « Not authenticated » sans jeton ; architecture Open WebUI confirmée) ; snippet console `download/zai-share-link.js` livré (extraction jeton localStorage + repli JWT, POST share, affichage lien `chat.z.ai/s/<share_id>`). Aucun PAT en session au tour présent → commit local, pendance push reconduite. |

## §2 — ARTEFACTS DU THÈME

`download/zai-share-link.js` (snippet console, procédure 1 minute intégrée en commentaires) ; `scripts/task50-cw-bloc.py` (B5 pendances 2/2) ; consignations suites 212-219 au worklog ; voies de push documentées §0 du clone 18ᵉ.

## §3 — DÉCISIONS, DRIFTS (périmètre du thème)

**Décisions/conventions** : Procédure d'atterrissage éprouvée : fetch pré-push systématique ; sans concurrent → fast-forward ; avec concurrent → `merge -X ours` (arbre canonique local préservé, historique plugin retenu) ; arbitres fresh AVANT tout push ; KO-L009 strict (jeton en usage inline unique, sortie désensibilisée sed, jamais persisté, vérification post-push de l'absence de traces). Routes API z.ai vérifiées par sondes HTTP (404 inconnu / 403 existant protégé / 405 mauvaise méthode).

**Context Drift** : ENRICHISSEMENT ×2 : (1) procédure d'atterrissage étendue au cas concurrent (fusion -X ours, suite 214, réitérée suite 218) ; (2) solution lien de partage z.ai (snippet console, route API vérifiée, tour 220).

## §4 — INSTRUCTIONS DE REPRISE (POUR CE THÈME)

**État courant** : à la coupe suite 219 (tour 220), le périmètre de ce thème est AU VERT (parité origin 0/0 à HEAD cc98d81f) ; pendance push possible pour le commit du tour présent (aucun PAT en session) — procédure PAT one-shot au prochain jeton propriétaire. Pendance n°1 CRITIQUE reconduite : révocation des 6 traces PATs propriétaire-seul. À chaque tour : fetch (détection concurrent), bootstrap, arbitres fresh, consignation suite N+1, push si jeton.

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone thématique grandit par ses propres sessions : à la prochaine activité du thème, régénérer avec un périmètre delta étendu (même slug, date nouvelle) — écrasement à l'identique si le périmètre est inchangé (idempotence §1.12.3) ; le clone complet 18ᵉ reste l'instantané canonique de clôture.

## §6 — VALIDATION (8 checks + check 9)

| Check | Verdict |
|-------|---------|
| 1 Auto-suffisance périmétrique (§0bis pointeurs) | PASS |
| 2 Complétude worklog du thème (sessions ci-dessus, preuves R4 : worklog.md + consignations) | PASS |
| 3 Complétude skills/artefacts du thème (§2) | PASS |
| 4 Complétude décisions du thème (§3) | PASS |
| 5 Complétude bugs du thème (cause+fix+résultat, §3) | PASS |
| 6 Complétude drifts du thème (§3) | PASS |
| 7 Exécutabilité (§4 état + prochaine étape) | PASS |
| 8 Auto-clonage (§5) | PASS |
| 9 Cohérence thématique (exclusions §0bis, slug au nom de fichier, preuves ≥2) | PASS |

**9/9 PASS** — check 9(a) : aucun contenu hors-thème dans §1-§3.
