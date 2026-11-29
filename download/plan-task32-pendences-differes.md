# Plan Task 32 — Pendences restantes + différés consignés + erreurs non bloquantes

- **Directive** (trace 1a2266133142ee65, 27ᵉ fenêtre) : « gen-plan : exécutes les pendences restantes et corriges les différés consignés et les erreurs non bloquantes restantes. »
- **Ancrage KO-L003** (mesuré ce tour) : HEAD = origin/main = cf055039, parité 0/0, arbre propre — toutes les directives des fenêtres 15-26 CLOS (suites 180-187, Tasks 25-31).
- **Inventaire mécanique** (re-scan task101 frais : 151 marqueurs, 7 OPEN tous faux positifs) :

| # | Item | Classe | Action |
|---|------|--------|--------|
| D001 | PM corpus clone-chat v2.0.2 en retrait (SKILL v2.3.2 — R2) | différé réel | G1 : cascade KO-L004 (`generer-pm-skill.py --generate clone-chat --delta`) |
| D002 | @historique par-skill clone-chat en retard (table s'arrête v2.0.2 ; 5 versions v2.1.0→v2.3.2 non documentées) | différé réel | G1 : table + en-tête + README @historique |
| D003 | Scanner task101 : 7 faux positifs OPEN (5 littéraux TODO/XXX dans des arbitres qui les détectent + 2 mentions « régularisée » dans rapport CW clos) — verdict RESIDUS_OPEN mensonger | erreur non bloquante | G2 : règles d'adjudication + selftest + re-scan ×2 |
| D004 | Pendances n°1 (révocation PATs) / n°4 (lien de partage) / n°5 (GIF) | PROPRIETAIRE | non exécutables par l'agent — consignées |
| D005 | ASR/LLM/TTS/VLM « REPORTÉS » (garde É1-INSTALL) | PLATEFORME_NON_KB | §0 vérifiés à jour v1.7.47 — report structurel honnête, rien à corriger |
| D006 | Recommandation n°3 (protocole de sécurité, rapport Task 28) | protocole permanent | G3 : appliquée ce tour (batterie task27 + idempotence ×2 + parité avant commit/push) |

- **Groupes** (série justifiée : chaîne de vérification séquentielle, goulot certification commun) :
  - **G1** Cascade PM clone-chat v2.3.2 : delta JSON dérivé mécaniquement du SKILL.md v2.3.2 (aucune invention) → génération (SHARED v1.7.47→v1.7.48, PM-INSTALL v1.10.8→v1.10.9 recalibrage croisé) → archive R4 v2.0.2 (git mv byte-identité) → historiques par-skill (5 lignes : v2.1.0 2026-11-28 99318bba, v2.2.0 2026-11-28 334c059a, v2.3.0 2026-11-28 bb043381, v2.3.1 2026-11-29 abc6b808, v2.3.2 2026-11-29 32478ebe) → README @historique.
  - **G2** Scanner task101 : RESORBE_RX += « régularisé » ; règle CODE littéraux cités (listes/regex d'arbitres) → METHODE_ARBITRE ; cas selftest ; re-scan ×2 → verdict 0_DIFFERE_CORRECTABLE attendu.
  - **G3** Arbitres + propagation : `generer-pm-skill.py --check` (COHERENT ×4) · `test-coherence-interactions.py` · `check-ecosysteme-integrity.py` (manifeste régénéré) · `verify-correct-work.py` · `task15-scan-jetons.py` · batterie `task27-tests-clone-chat.py` ×2 (D006) · bootstrap canonique §3.2-c (propagation §0 v1.7.48, certification 6/6).
  - **G4** Consignation worklog ×2 (hôte + dépôt, suite 188) + commit + push plugin GitHub + parité (ls-remote + fetch) + rapport `download/rapport-task32-pendances-differes.md`.

- Garde R2 : aucune rétrogradation (PM généré ≥ SKILL vivant ; substitutions verrouillées abandon-sans-écriture). Garde R4 : delta copié byte-stable depuis le SKILL.md source ; ancien PM archivé byte-identique.
