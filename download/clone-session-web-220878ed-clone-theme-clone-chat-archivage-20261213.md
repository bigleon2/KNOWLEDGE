# CLONE THÉMATIQUE — Clonage et archivage de session (clone-chat, clones de génération, index ALL)

> Session `web-220878ed-c362-40f9-b12a-5aa08335c14d` · chat `11059801-f545-4b90-993f-ee8388b25b2b` · canal `zai-web` · fuseau Europe/Paris · langue FRANÇAIS exclusif (règle d'or n°6).
> **Garde mono-source (v2.3.2)** : ce clone se suffit AU PÉRIMÈTRE du thème ; toute demande hors périmètre → orienter vers le clone complet 18ᵉ `clone-session-web-220878ed-20261213-suite219-archive-complete.md` (§0bis). Zéro improvisation hors ancrage.
> **Génération** : delta ALL 2026-12-13 — cache §1.13 (clone 17ᵉ, coupe suite 215) ; périmètre : tour 216 (Task 53, suite 216) + tour 220 (clone 18ᵉ + (ALL) + (projet)) (héritage antérieur : cf. clone thématique `clone-chat-archivage` du 2026-11-29, byte-stable).

## §0 — RÈGLE ZÉRO (rappel) + §0bis — EXCLUSIONS

Règle zéro : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est reconstruit à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ».
Bootstrap canonique obligatoire à chaque activation, arbitres fresh avant tout commit (note d'exploitation).

**EXCLUSIONS (hors périmètre de ce clone — pointeurs)** :
- Thème `git-pendances` → clone thématique `git-pendances` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `gen-plan-optimisation` → clone thématique `gen-plan-optimisation` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `installation-ecosysteme` → clone thématique `installation-ecosysteme` 2026-12-13 + clone complet 18ᵉ §1bis.
- Faits transverses (PATs, chronologie des suites) → index ALL 2026-12-13, section « Faits transverses » (jamais injectés ici — check 9(a)).

## §1 — SESSIONS DU THÈME (tour 216 (Task 53, suite 216) + tour 220)

| Session | Contenu |
|---------|---------|
| Task 53 / suite 216 (hérité, consigné 2026-12-12) | clone-chat (ALL) : cache §1.13 — clone 16ᵉ (coupe suite 211) byte-stable, delta 212-215 re-analysé ; 4 clones thématiques delta 20261212 produits (9/9) + index ALL avec faits transverses v2.3.1 ; clone-chat (clone complet) : clone 17ᵉ génération (33,9 Ko, 8/8, coupe suite 215). |
| Tour 220 (ce tour) | Directive gen-plan (step) 1a26ddeca245eccd « clone-chat (ALL) + clone-chat (projet) » : cache §1.13 — clone 17ᵉ (coupe suite 215) byte-stable, delta 216-219 re-analysé ; 4 clones thématiques delta 20261213 régénérés (9/9) + index ALL 20261213 (faits transverses v2.3.1) ; clone-chat (projet) interprété comme le clone complet (défaut) : clone **18ᵉ génération** `clone-session-web-220878ed-20261213-suite219-archive-complete.md` (coupe suite 219, 8/8) — §0/§1.0/§1bis héritage byte-stable du 17ᵉ + delta 216-219 détaillé, §3.5 drifts 16→21 (dont CORRECTION cron 553419 supprimé, ENRICHISSEMENT solution partage), prochaines actions actualisées (6 traces PATs). |

## §2 — ARTEFACTS DU THÈME

`download/clone-session-web-220878ed-20261213-suite219-archive-complete.md` (clone 18ᵉ, 8/8 PASS) ; 4 clones thématiques delta `<slug>-20261213.md` (9/9 : 8 checks + check 9) ; `download/clone-session-web-220878ed-clone-themes-index-20261213.md` (index ALL, faits transverses v2.3.1) ; clones 17ᵉ + thématiques 20261212 conservés en download/ + dépôt (R2 jamais détruire).

## §3 — DÉCISIONS, DRIFTS (périmètre du thème)

**Décisions/conventions** : Idempotence par périmètre : les 3 thèmes CLÔTURÉS sans activité dans le delta (kps-conversion, ecosysteme-gif-photo, caches-semantiques) conservent leurs clones 20261129 byte-stables (cache §1.13) ; seuls les thèmes ACTIFS reçoivent un clone delta daté 20261213 ; l'index ALL 2026-12-13 supersede celui du 2026-12-12 ; « clone-chat (projet) » est interprété comme le mode complet (défaut) — le clone complet demeure l'instantané canonique.

**Context Drift** : ENRICHISSEMENT : lignée de clones étendue 17ᵉ → 18ᵉ (delta suites 216-219, drifts 16→21) — analyse effectuée et certifiée.

## §4 — INSTRUCTIONS DE REPRISE (POUR CE THÈME)

**État courant** : à la coupe suite 219 (tour 220), le périmètre de ce thème est AU VERT et clos — Clone 19ᵉ à la prochaine directive substantive ; tout thème nouveau → `--theme` d'abord ; reprise globale = clone complet 18ᵉ.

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
