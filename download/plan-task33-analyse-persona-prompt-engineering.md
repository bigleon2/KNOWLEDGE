# Plan Task 33 — Analyse du skill prompt-engineering + mécanisme PERSONA expert-domaine

- **Directive** (trace 1a22680730660b45, 29ᵉ fenêtre) : « gen-plan : "analyse mon skill …/cf055039…/skills/prompt-engineering dans l'objectif d'optimser son fonctionnement, ses performances, ses résultats (ex : en spécifiant un PERSONA qui serait un expert dans le domaine spécifique à la requête … si cela est une idée judicieuse alors crée une fonction ou un skill qui cherchera le domaine spécifique à la requête et le nom des experts dans ce domaine … au début du prompt qu''il va produire. " »
- **Continuation cron 553419** (trace 1a22180f31f0d481-cron-agent-loop-202611291652) : état git vérifié — HEAD = origin/main = 93f8dca3, parité 0/0 ; file d'attente exécutable = cette directive (pendances Task 32 n°1/n°4/n°5 PROPRIÉTAIRE-SEUL).
- **Ancrage KO-L003** : pin cf055039 == v2.3.1 (seule dérive §0 v1.7.47→v1.7.48 propagée Task 32) ; routage É5-ROUTAGE verdict SIMPLE (1/5 — aucun agent), sortie download/routage-dernier.json.
- **Amendement E13 (adoption d'implémentation en vol)** : une continuation concurrente de la même boucle cron a exécuté G1-G4 AVANT son interruption (mtimes 09:02-09:05, aucune écriture vivante sur 8 s constatée) — SKILL.md v2.4.0 + detecteur-persona.py + evals + KB + pin ECO_SKILLS déjà au worktree, sans commit. Traitement (règle d'or n°1) : **adoption intégrale** de la forme en vol (documentée §6 du rapport canonique), corrections pré-commit 17/17→18/18 (rapport canonique ×2 + worklogs hôte/dépôt ×2 chacun), annotation SUPERSEDÉ du brouillon d'analyse concurrent (`rapport-task33-analyse-persona.md`), rescellement archive re-joué (2 piliers re-divergents par les corrections → FAIL intégrité check 2 corrigé, 120/120 ×2). Le plan d'origine (D004 : persona-domaine.py + registre JSON + §1.7) est honoré EN FORME ADAPTÉE — écarts tracés au rapport canonique §6.

## Answer key (hook E1)

```yaml
decisions:
  - id: "D001"
    criterion: "Rapport d'analyse du skill @pin cf055039 (== v2.3.1 courante) : structure §0-§4, modes M1-M5, grille 5 axes, evals, trigger_evals, relations"
    verification: "download/rapport-task33-persona-prompt-engineering.md §1-§2 — ancrage + forces/écart consignés"
    source: "disque — git show cf055039 + diff pin/HEAD"
    priority: "S1"
    status: "verified"
  - id: "D002"
    criterion: "Verdict argumenté sur l'idée PERSONA expert-domaine (judicieuse / non judicieuse) avec fondements"
    verification: "rapport canonique §3 — VERDICT : JUDICIEUSE (précédents internes cahier-des-charges/midi-doc-expert, technique établie, coût/gain, faisabilité mécanique honnête)"
    source: "analyse"
    priority: "S1"
    status: "verified"
  - id: "D003"
    criterion: "Forme retenue = FONCTION (script) dans prompt-engineering plutôt qu'un nouveau skill"
    verification: "rapport canonique §4 — fonction dans le périmètre naturel du skill (non-duplication SHARED §6.3, aucune famille à PM)"
    source: "analyse"
    priority: "S1"
    status: "verified"
  - id: "D004"
    criterion: "Fonction mécanique de détection du domaine + noms d'experts + bloc PERSONA en tête du prompt produit (forme adoptée)"
    verification: "skills/prompt-engineering/scripts/detecteur-persona.py v1.0.0 — registre unique R4 dans le script (15 domaines), selftest 18/18 PASS ×2 idempotent, --requete/--json/--liste/--selftest/--domaine, rc 0/1/2, cas réels vérifiés (cahier des charges → Ingénieur Concepteur en System Engineering ; affiche/charte graphique → Rédacteur graphiste ; system prompt chatbot → Prompt Engineer senior ; résumer → INDETERMINE honnête)"
    source: "implémentation adoptée"
    priority: "S1"
    status: "verified"
  - id: "D005"
    criterion: "SKILL.md v2.3.1 → v2.4.0 : description additive, §1.6 « PERSONA d'expert », §1.2 Rédaction « ouvert par le préambule PERSONA », §2 outil/sorties, evals 1.0.1→1.1.0 (+1 cas), trigger_evals 7→8 (+1 cas true)"
    verification: "frontmatter version: 2.4.0 ; grep §1.6 + préambule ; evals.json 6 cas + trigger_evals.json 8 cas valides JSON (python json.load)"
    source: "implémentation adoptée"
    priority: "S1"
    status: "verified"
  - id: "D006"
    criterion: "Cascade KO-L004 : KB KNOWLEDGE.md (heading v2.4.0 + description + note Task 33) + pin ECO_SKILLS « prompt-engineering » « 2.4.0 » + commentaire KO-L004 daté — même commit que la montée (leçon C6) ; historique par-skill non requis (famille sans PM corpus — convention README @historique §2)"
    verification: "grep v2.4.0 dans skills/KNOWLEDGE.md ; pin 2.4.0 ligne 89 scripts/check-ecosysteme-integrity.py"
    source: "cascade"
    priority: "S1"
    status: "verified"
  - id: "D007"
    criterion: "Non-régression : arbitres ×2 idempotent + rescellement archive (véhicule v2.3)"
    verification: "intégrité 120/120 ×2 (manifeste écrit) · cohérence interactions PASS STRICT ×2 (61/61) · verify-correct-work 16/16 ×2 · scan jetons rc=0 ×2 (3 673 fichiers) · batterie task27 T4 70/70 ×2 · answer-key-checker 16/16 · selftest detecteur 18/18 ×2 · task33-reseal-archive ×2 idempotent (2 substitutions piliers, round-trip OK, parité SHA hôte/dépôt)"
    source: "arbitres"
    priority: "S2"
    status: "verified"
  - id: "D008"
    criterion: "Consignation + livraison : worklog hôte + dépôt suite 189 (entrée d'exécution + clôture) ×2, commit + push, parité origin/main (ls-remote == HEAD)"
    verification: "git ls-remote origin main == git rev-parse HEAD après push"
    source: "livraison"
    priority: "S1"
    status: "verified"
```

## Groupes — tous TERMINÉS (série : chaîne séquentielle analyse→conception→implémentation→cascade→livraison)

- **G1 Ancrage + analyse** [TERMINÉ — rapport canonique §1-§2] #token 2500
- **G2 Conception** [TERMINÉ — verdict JUDICIEUSE §3 + forme fonction §4] #token 1500
- **G3 Implémentation** [TERMINÉ — forme adoptée en vol : detecteur-persona.py + SKILL.md v2.4.0 + evals 1.1.0 + trigger_evals 8 cas] #token 6000
- **G4 Cascade + arbitres** [TERMINÉ — KB + ECO_SKILLS + rescellement ×2 + arbitres ×2 AU VERT] #token 4000
- **G5 Consignation + livraison** [TERMINÉ — worklogs suite 189 ×2 + commit + push + parité] #token 3000

## Hooks de validation (E8)

Horodatage plan : 2026-11-29T10:30:00+01:00
Verdict E8 : PASS (check_plan_protocol P1-P5 rejoué après amendement E13, answer-key-checker 16/16, intégrité 120/120 ×2, interactions PASS STRICT — Horodatage vérifié : 2026-11-29T10:30:00+01:00)

- Garde R2 : aucune rétrogradation (v2.3.1 → v2.4.0 MINOR additions pures ; description additive).
- Garde R4 : registre unique dans le script (une information une source) ; aucune duplication de la méthode-mère SHARED §7.
- Garde anti-invention : intitulés de métiers uniquement (jamais de noms de personnes) ; INDETERMINE honnête à score nul ; FAIBLE_CONFIANCE signalée à score 1 ; égalité consignée.
