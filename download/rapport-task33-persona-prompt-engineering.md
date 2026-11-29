# Rapport Task 33 — Analyse & optimisation de prompt-engineering : préambule PERSONA d'expert

**Session** : web-220878ed-c362-40f9-b12a-5aa08335c14d · **Trace directive** : 1a22680730660b45 · **Date** : 2026-11-29
**Directive propriétaire (verbatim)** : « gen-plan : "analyse mon skill …/tree/cf055039…/skills/prompt-engineering dans l'objectif d'optimser son fonctionnement, ses performances, ses résultats (ex : en spécifiant un PERSONA qui serait un expert dans le domaine spécifique à la requête (ex : expert en "Engineering Design" ou en "Prompt Engineering" ou en "rédacteur graphiste". si cela est une idée judicieuse alors crée une fonction ou un skill qui cherchera le domaine spécifique à la requête et le nom des experts dans ce domaine … au début du prompt qu'il va produire." »

---

## 1. Ancrage (KO-L003)

- Commit épinglé par la directive : `cf055039` — **ancêtre du HEAD** au moment du traitement ; diff épinglé→HEAD sur le skill : 1 ligne (en-tête §0 SHARED v1.7.47→v1.7.48, balayage Task 32). L'analyse porte donc sur la forme vivante à jour.
- État analysé : `skills/prompt-engineering/SKILL.md` **v2.3.1** (4 opérations, 5 modes M1-M5, grille 5 axes, boucle ≤ 3 itérations, idéation ToT M5, veille §1.9bis), annexes `references/` (grille, protocole d'idéation) et `evals/` (5 évals, 7 trigger_evals).

## 2. Analyse — fonctionnement, performances, résultats

**Forces (conservées — R2)** : itération ancrée sur métriques (trigger_evals, baselines A2) ; grille 5 axes avec verdict « le pire des axes » ; non-duplication stricte de la méthode-mère (SHARED §7) ; idéation ToT documentée ; veille 2025-2026 actionnable (JSON-schema, self-consistency).

**Écart identifié (objet de la directive)** : l'opération **Rédaction** produisait un prompt structuré mais **sans ancrage initial de compétence domaine-spécifique** — aucun mécanisme n'installe d'emblée le vocabulaire, les méthodes et les standards du métier concerné par la requête. C'est précisément le vide que comble le PERSONA.

## 3. Évaluation de l'idée PERSONA — VERDICT : JUDICIEUSE

1. **Précédents internes (cohérence écosystème)** : cahier-des-charges (« Ingénieur Concepteur en System Engineering expert du domaine technique du projet — domaine détecté AUTOMATIQUEMENT ») et midi-doc-expert (« Rédacteur Technique Expert en Mappings MIDI ») materialisent déjà des personas experts ; prompt-engineering, skill central de rédaction, en était dépourvu.
2. **Technique établie** : l'ancrage de rôle en tête de prompt est une pratique de référence de l'ingénierie de prompts (le §1.9bis du skill documente déjà l'importance de l'amorçage).
3. **Coût/gain** : préambule de ~4 lignes, gain qualitatif immédiat (vocabulaire métier dès la première réponse), mesurable par la suite via evals.
4. **Faisabilité mécanique honnête** : détection déterministe par lexiques (stdlib, zéro LLM, zéro appel réseau), gardes anti-hallucination (intitulés de métiers uniquement — jamais de noms de personnes inventés), règles d'honnêteté explicites (INDETERMINE / FAIBLE_CONFIANCE / égalité consignée).

## 4. Implémentation (MINOR v2.3.1 → v2.4.0)

- **Nouveau script** `skills/prompt-engineering/scripts/detecteur-persona.py` (v1.0.0, Python stdlib) : registre unique R4 de **15 domaines** (engineering-design, prompt-ia, redaction-graphique, dev-web, data-analyse, doc-technique, marketing-contenu, traduction, photo, audio-midi, ux-ui, video-animation, finance-analyse, formation-pedagogie, gestion-projet) → intitulé d'expert du métier (ex. « Rédacteur graphiste », « Ingénieur Concepteur en System Engineering », « Prompt Engineer senior ») ; détection insensible casse/accents, pluriels tolérés ; sorties bloc PERSONA (défaut) ou JSON machine ; `--liste`, `--selftest` (18 vérifications) ; codes retour 0/1/2.
- **SKILL.md v2.4.0** : description additive ; §1.2 Rédaction « ouvert par le préambule PERSONA (§1.6) » ; **nouveau §1.6** (règle d'ouverture, garde anti-hallucination, règles d'honnêteté) ; §2 outil + sortie « préambule PERSONA ».
- **evals.json v1.0.1 → v1.1.0** : +1 éval « APE-persona-domaine » (4 attentes vérifiables, reproductible mécaniquement).
- **Cascade KO-L004 (même commit — leçon C6)** : KB `skills/KNOWLEDGE.md` entrée v2.4.0 + note Task 33 ; invariant `ECO_SKILLS["prompt-engineering"] = "2.4.0"` dans `scripts/check-ecosysteme-integrity.py` ; le tout ×2 hôte/dépôt (parité 5/5 fichiers vérifiée).
- **Rescellage archive** `scripts/task33-reseal-archive.py` : 2 substitutions de piliers (KNOWLEDGE.md + arbitre intégrité), round-trip OK, ×2 idempotent, parité hôte/dépôt SHA `b0221bb1…`.

## 5. Preuves mécaniques

| Arbitre / test | Verdict |
|---|---|
| detecteur-persona.py --selftest (dépôt ×2, hôte) | **18/18 PASS ×2** (idempotent) |
| Cas réels (exemples propriétaire) | « cahier des charges mécatronique » → Ingénieur Concepteur ; « affiche + charte graphique + typographie » → Rédacteur graphiste ; « system prompt chatbot » → Prompt Engineer senior ; « résumer ce texte » → INDETERMINE honnête |
| check-ecosysteme-integrity.py | **120/120 PASS** (manifeste régénéré) |
| test-coherence-interactions.py | **61/61 PASS STRICT** |
| verify-correct-work.py | **16/16 ALL PASS** |
| task15-scan-jetons.py | **rc=0** (0 jeton réel, 3 669 fichiers) |
| Parité hôte/dépôt | 5 fichiers cascade + archive zip SHA identiques |

## 6. Recommandations complémentaires (consignées, non implémentées — pas d'action sans directive)

1. **Extension du registre** : ajouter des domaines à la demande (le registre vit dans le script seul — R4, une ligne par domaine).
2. **Mesure d'effet** : une fois des evals A2 mesurées sur des prompts avec/sans PERSONA, chiffrer le gain (voie §1.9bis « couplage itération ↔ evals »).
3. **Suggestion automatique d'expert secondaire** en cas d'égalité stricte (aujourd'hui : consignée dans la sortie JSON, premier domaine du registre retenu).
