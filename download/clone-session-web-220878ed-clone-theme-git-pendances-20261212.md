# CLONE THÉMATIQUE — Git/partage/push et pendances propriétaires (PATs, fusions concurrentes, cron)

> Session `web-220878ed-c362-40f9-b12a-5aa08335c14d` · chat `11059801-f545-4b90-993f-ee8388b25b2b` · canal `zai-web` · fuseau Europe/Paris · langue FRANÇAIS exclusif (règle d'or n°6).
> **Garde mono-source (v2.3.2)** : ce clone se suffit AU PÉRIMÈTRE du thème ; toute demande hors périmètre → orienter vers le clone complet 17ᵉ `clone-session-web-220878ed-20261212-suite216-archive-complete.md` (§0bis). Zéro improvisation hors ancrage.
> **Génération** : delta ALL 2026-12-12 — cache §1.13 (clone 16ᵉ, coupe suite 211) ; périmètre : suites 212 et 214 (Tasks 49, 51) + atterrissage du tour 216 (héritage antérieur : cf. clone thématique `git-pendances` du 2026-11-29, byte-stable).

## §0 — RÈGLE ZÉRO (rappel) + §0bis — EXCLUSIONS

Règle zéro : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est reconstruit à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ».
Bootstrap canonique obligatoire à chaque activation, arbitres fresh avant tout commit (note d'exploitation).

**EXCLUSIONS (hors périmètre de ce clone — pointeurs)** :
- Thème `gen-plan-optimisation` → clone thématique `gen-plan-optimisation` 2026-12-12 + clone complet 17ᵉ §1bis.
- Thème `installation-ecosysteme` → clone thématique `installation-ecosysteme` 2026-12-12 + clone complet 17ᵉ §1bis.
- Thème `clone-chat-archivage` → clone thématique `clone-chat-archivage` 2026-12-12 + clone complet 17ᵉ §1bis.
- Faits transverses (PATs, suites worklog hors périmètre) → index ALL 2026-12-12, section « Faits transverses » (jamais injectés ici — check 9(a)).

## §1 — SESSIONS DU THÈME (suites 212 et 214 (Tasks 49, 51) + atterrissage du tour 216)

| Session | Contenu |
|---------|---------|
| Task 49 / suite 212 | Atterrissage pendance push suite 211 — PAT trace 1a26626e90230e6d, fetch sans concurrent, FAST-FORWARD 0c1d327f, arbitres AU VERT avant push, parité 0, KO-L009 (jeton inline unique), rappel révocation ×3 traces. |
| Task 51 / suite 214 | Atterrissage AVEC concurrent — origin avancé f32ee55b (plugin ABOUTI) vs commit local complet e12f2164 : fusion `merge origin/main -X ours` cc18b732, arbre canonique local préservé byte-identique (diff vide vérifié), historique plugin retenu, push one-shot → parité 0. |
| Tour 216 (ce tour) | Pendance push suite 215 résorbée : PAT propriétaire (trace 1a2686448713da55), push one-shot 2eb91da3..58a43057, parité vérifiée par fetch — 5ᵉ PAT partagé en clair cumulé. |

## §2 — ARTEFACTS DU THÈME

`scripts/task50-cw-bloc.py` (B5 pendances 2/2) ; consignations suites 212-216 au worklog ; voies de push documentées §0 du clone 17ᵉ.

## §3 — DÉCISIONS, DRIFTS (périmètre du thème)

**Décisions/conventions** : Procédure d'atterrissage éprouvée : fetch pré-push systématique ; sans concurrent → fast-forward ; avec concurrent → `merge -X ours` (arbre canonique local préservé, historique plugin retenu) ; arbitres fresh AVANT tout push ; KO-L009 strict (jeton en usage inline unique, sortie désensibilisée sed, HISTFILE=/dev/null, jamais persisté).

**Context Drift** : ENRICHISSEMENT : procédure d'atterrissage étendue au cas concurrent (fusion -X ours) — suite 214, première occurrence de la série.

## §4 — INSTRUCTIONS DE REPRISE (POUR CE THÈME)

**État courant** : à la coupe suite 215 (tour 216), le périmètre de ce thème est AU VERT et clos — À chaque tour : fetch (détection concurrent), bootstrap, arbitres fresh, consignation suite N+1, push si jeton disponible ; pendance n°1 (révocation 5 traces) reconduite propriétaire-seul.

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone thématique grandit par ses propres sessions : à la prochaine activité du thème, régénérer avec un périmètre delta étendu (même slug, date nouvelle) — écrasement à l'identique si le périmètre est inchangé (idempotence §1.12.3) ; le clone complet 17ᵉ reste l'instantané canonique de clôture.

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
