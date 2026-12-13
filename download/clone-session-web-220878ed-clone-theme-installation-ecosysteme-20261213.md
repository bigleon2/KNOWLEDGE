# CLONE THÉMATIQUE — Installation de l'écosystème (bootstrap canonique, garde É1-INSTALL, sweeps §0, dérive hôte)

> Session `web-220878ed-c362-40f9-b12a-5aa08335c14d` · chat `11059801-f545-4b90-993f-ee8388b25b2b` · canal `zai-web` · fuseau Europe/Paris · langue FRANÇAIS exclusif (règle d'or n°6).
> **Garde mono-source (v2.3.2)** : ce clone se suffit AU PÉRIMÈTRE du thème ; toute demande hors périmètre → orienter vers le clone complet 18ᵉ `clone-session-web-220878ed-20261213-suite219-archive-complete.md` (§0bis). Zéro improvisation hors ancrage.
> **Génération** : delta ALL 2026-12-13 — cache §1.13 (clone 17ᵉ, coupe suite 215) ; périmètre : suite 216 + suite 219 (héritage antérieur : cf. clone thématique `installation-ecosysteme` du 2026-11-29, byte-stable).

## §0 — RÈGLE ZÉRO (rappel) + §0bis — EXCLUSIONS

Règle zéro : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est reconstruit à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ».
Bootstrap canonique obligatoire à chaque activation, arbitres fresh avant tout commit (note d'exploitation).

**EXCLUSIONS (hors périmètre de ce clone — pointeurs)** :
- Thème `git-pendances` → clone thématique `git-pendances` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `gen-plan-optimisation` → clone thématique `gen-plan-optimisation` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `clone-chat-archivage` → clone thématique `clone-chat-archivage` 2026-12-13 + clone complet 18ᵉ §1bis.
- Faits transverses (PATs, chronologie des suites) → index ALL 2026-12-13, section « Faits transverses » (jamais injectés ici — check 9(a)).

## §1 — SESSIONS DU THÈME (suite 216 + suite 219)

| Session | Contenu |
|---------|---------|
| Task 53 / suite 216 | Bootstrap canonique rc=0 → INSTALLE-RÉPARÉ (1,54 s) : 1 divergence-hôte réparée, certification 6/6, garde É1-INSTALL INSTALLE — 17ᵉ occurrence de dérive hôte contenue par le protocole. |
| Task 55 / suite 219 | Directive gen-plan (step) 1a26dd35f8d65fa5 — GARDE É1-INSTALL strictement respectée : bootstrap rc=0 → INSTALLE-RÉPARÉ (1,65 s, 1 commande, 1 tour) ; préflight a réparé la dérive hôte : 5 JSON verdicts divergents (reset --hard LOCAL) + 58 divergences-hôte (post-install 58 SHA, 0 divergence), sweep §0 5 en-têtes alignés, certification 6/6, garde É1-INSTALL INSTALLE. AUCUNE réinstallation PM-INSTALL — règle appliquée : réinstaller via PM INSTALL UNIQUEMENT si rc≠0, jamais sinon (18ᵉ occurrence de dérive hôte contenue). |

## §2 — ARTEFACTS DU THÈME

`scripts/bootstrap-ecosysteme.py` (entrée canonique unique : preflight → dry-run → installation → sweep §0 → certification 6 arbitres 6/6 ; garde É1-INSTALL) ; `scripts/task52-aligne-s0-agents.py` (sweep chirurgical bloc §0 des .agent, 131 en-têtes au canon v1.7.50) ; `scripts/ecosysteme-integrity.json` (manifeste 120/120) ; `scripts/verdict-installation.json` (JSON verdict frais).

## §3 — DÉCISIONS, DRIFTS (périmètre du thème)

**Décisions/conventions** : (a) bootstrap systématique en tête de chaque session AVANT toute action (garde É1-INSTALL) ; (b) réinstallation PM-INSTALL SEULEMENT si rc≠0 — jamais sinon (règle réaffirmée et appliquée suite 219) ; (c) la réparation de la dérive hôte passe par reset --hard LOCAL sur les fichiers divergents (les JSON verdicts d'arbitres sont régénérables — leur dérive est réparée, jamais « préservée ») ; (d) arbitres fresh IMMÉDIATEMENT après bootstrap, avant tout commit (leçon suite 192).

**Context Drift** : CORRECTION (protocole précisé : la garde É1-INSTALL distingue réparation de dérive (reset LOCAL, rc=0) et réinstallation PM-INSTALL (réservée rc≠0) — suite 219) ; ENRICHISSEMENT (dérive hôte : 17 → 18 occurrences confirmées, classe étendue aux JSON verdicts d'arbitres — suite 219).

## §4 — INSTRUCTIONS DE REPRISE (POUR CE THÈME)

**État courant** : à la coupe suite 219 (tour 220), le périmètre de ce thème est AU VERT — bootstrap INSTALLE-RÉPARÉ rc=0, certification 6/6, garde É1-INSTALL INSTALLE, intégrité 120/120. Prochaine étape : appliquer le protocole à chaque activation (bootstrap d'abord, arbitres ensuite) ; surveiller l'évolution de la classe de dérive (18 occurrences).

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
