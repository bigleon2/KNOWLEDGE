# CLONE THÉMATIQUE — Installation & arbitres de l'écosystème (bootstrap, sweeps §0, verrous d'époque)

> Session `web-220878ed-c362-40f9-b12a-5aa08335c14d` · chat `11059801-f545-4b90-993f-ee8388b25b2b` · canal `zai-web` · fuseau Europe/Paris · langue FRANÇAIS exclusif (règle d'or n°6).
> **Garde mono-source (v2.3.2)** : ce clone se suffit AU PÉRIMÈTRE du thème ; toute demande hors périmètre → orienter vers le clone complet 17ᵉ `clone-session-web-220878ed-20261212-suite216-archive-complete.md` (§0bis). Zéro improvisation hors ancrage.
> **Génération** : delta ALL 2026-12-12 — cache §1.13 (clone 16ᵉ, coupe suite 211) ; périmètre : portées transverses des suites 213 et 215 (héritage antérieur : cf. clone thématique `installation-ecosysteme` du 2026-11-29, byte-stable).

## §0 — RÈGLE ZÉRO (rappel) + §0bis — EXCLUSIONS

Règle zéro : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est reconstruit à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ».
Bootstrap canonique obligatoire à chaque activation, arbitres fresh avant tout commit (note d'exploitation).

**EXCLUSIONS (hors périmètre de ce clone — pointeurs)** :
- Thème `git-pendances` → clone thématique `git-pendances` 2026-12-12 + clone complet 17ᵉ §1bis.
- Thème `gen-plan-optimisation` → clone thématique `gen-plan-optimisation` 2026-12-12 + clone complet 17ᵉ §1bis.
- Thème `clone-chat-archivage` → clone thématique `clone-chat-archivage` 2026-12-12 + clone complet 17ᵉ §1bis.
- Faits transverses (PATs, suites worklog hors périmètre) → index ALL 2026-12-12, section « Faits transverses » (jamais injectés ici — check 9(a)).

## §1 — SESSIONS DU THÈME (portées transverses des suites 213 et 215)

| Session | Contenu |
|---------|---------|
| Task 50 / suite 213 (volet infra) | sweep §0 propagate-context : 50 SKILL.md v1.7.48→v1.7.50 (divergence dépôt résorbée) ; verifier-cw-task117 : verrou d'époque documenté (crash FileNotFoundError hôte recyclé — rejeu attendu 16 PASS/1 FAIL pin) ; worklog hôte resynchronisé byte-identique (cmp) ; golden masters rescellés NO-OP ×2. |
| Task 52 / suite 215 (volet infra) | F3 : 4 .agent installés (knowledge-observer v1.7.36 ; tsi-architect, orchestrateur-tsi, agent-TSI v1.7.17) portaient un bloc §0 périmé → outil chirurgical task52-aligne-s0-agents.py, 131 en-têtes §0 au canon v1.7.50, idempotent ×2 ; garde É1-INSTALL INSTALLE rc=0 à chaque tour (head dépôt/hôte concordants) ; bootstrap INSTALLE-RÉPARÉ rc=0 ~1,5 s (certification 6/6). |
| Tour 216 (ce tour) | Bootstrap canonique INSTALLE-RÉPARÉ rc=0 (1 divergence-hôte réparée) ; arbitres fresh AU VERT (verify 16/16, scan-jetons rc=0 3 855 fichiers, intégrité 120/120). |

## §2 — ARTEFACTS DU THÈME

`scripts/bootstrap-ecosysteme.py`, `scripts/task52-aligne-s0-agents.py`, arbitres `verify-correct-work.py` / `task15-scan-jetons.py` / `check-ecosysteme-integrity.py` / `certification-complete.py`.

## §3 — DÉCISIONS, DRIFTS (périmètre du thème)

**Décisions/conventions** : PROTOCOLE OBLIGATOIRE confirmé : bootstrap canonique à CHAQUE activation (dérive hôte récurrente) puis arbitres IMMÉDIATEMENT avant tout commit ; propagate-context.py ÉCARTÉ du sweep §0 des .agent (il réécrit aussi scripts/ → risque R2 sur les goldens) au profit de l'outil chirurgical.

**Context Drift** : CORRECTION : périmètre du sweep §0 étendu aux .agent par outil chirurgical dédié (v1.7.50 partout, 131 en-têtes) — suite 215.

## §4 — INSTRUCTIONS DE REPRISE (POUR CE THÈME)

**État courant** : à la coupe suite 215 (tour 216), le périmètre de ce thème est AU VERT et clos — Ne rien changer au protocole ; surveiller de nouvelles divergences d'en-têtes §0 à chaque sweep (l'outil chirurgical est réutilisable).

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
