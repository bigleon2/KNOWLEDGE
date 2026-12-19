# INDEX DES CLONES (ALL) — Session web-220878ed · trace 1a28d278f6ab62d9 · 2026-12-19

> Index canonique consolidé du mode ALL — leçon suite 237 appliquée : la table héritée des 10 thèmes est PRÉSERVÉE (jamais réduite aux seuls thèmes nouveaux). Garde mono-source : le clone complet 19ᵉ est la référence par défaut pour toute demande hors périmètre.

## Table des thèmes (10 — héritage 20261213 + suite 236 + deltas 20261219)

| # | Thème | Slug | Statut | Clone courant | Delta ce tour |
|---|-------|------|--------|---------------|---------------|
| 1 | Mise en page et conversion KPS | `kps-conversion` | CLÔTURÉ (byte-stable, 9/9) | `…clone-theme-kps-conversion-20261129.md` | aucun (SHA ×2) |
| 2 | Optimisation GIF et photo de l'écosystème | `ecosysteme-gif-photo` | CLÔTURÉ (pendance n°5) | `…clone-theme-ecosysteme-gif-photo-20261129.md` | aucun (SHA ×2) |
| 3 | Caches sémantiques | `caches-semantiques` | CLÔTURÉ (byte-stable, 9/9) | `…clone-theme-caches-semantiques-20261129.md` | aucun (SHA ×2) |
| 4 | Installation de l'écosystème | `installation-ecosysteme` | ACTIF (seeds-first v3.53.0) | `…suite238-theme-installation-ecosysteme-20261219.md` | OUI |
| 5 | Optimisation gen-plan et disciplines | `gen-plan-optimisation` | ACTIF (v3.51.0→v3.53.0 100 %) | `…suite238-theme-gen-plan-optimisation-20261219.md` | OUI |
| 6 | Git/partage/push et pendances | `git-pendances` | ACTIF (parent des PATs ; n°1 ×10 traces) | `…clone-theme-git-pendances-20261213.md` | aucun (delta porté par chaine-push-pat) |
| 7 | Clonage et archivage de session | `clone-chat-archivage` | ACTIF (leçon héritage consolidée) | `…suite238-theme-clone-chat-archivage-20261219.md` | OUI |
| 8 | gen-plan-suite236 (directive PMs + WARNs) | `gen-plan-suite236` | CLÔTURÉ (G1-G5) | `…suite236-theme-gen-plan-suite236-20261218.md` | aucun (SHA ×2) |
| 9 | Chaîne push/PAT/archive | `chaine-push-pat` | ACTIF (HEAD 699e0abb, parité) | `…suite238-theme-chaine-push-pat-20261219.md` | OUI |
| 10 | Chaîne gen-link (favori de partage) | `gen-link-optimisation` | ACTIF (v2.1.0, 99 %) | `…suite236-theme-gen-link-optimisation-20261218.md` | aucun (SHA ×2) |

## Fichiers produits au tour 238 (7 nouveaux + hérités préservés)

| Fichier | Type | Verdict |
|---------|------|---------|
| `clone-session-web-220878ed-suite238-complet-20261219.md` | complet 19ᵉ (233-238, cache §1.13) | S1-S8 PASS |
| `clone-session-web-220878ed-suite238-complet-20261219.yaml` | jumeau YAML 9 clés | S7 PASS |
| `…suite238-theme-installation-ecosysteme-20261219.md` | delta thématique | S1-S8 PASS |
| `…suite238-theme-gen-plan-optimisation-20261219.md` | delta thématique | S1-S8 PASS |
| `…suite238-theme-chaine-push-pat-20261219.md` | delta thématique | S1-S8 PASS |
| `…suite238-theme-clone-chat-archivage-20261219.md` | delta thématique | S1-S8 PASS |
| `clone-session-web-220878ed-suite238-themes-index-20261219.md` | ce fichier | S6 héritage 10/10 |
| `scripts/verifier-clones-suite238.py` | vérificateur S1-S8 (stdlib) | ×2 idempotent |

Hérités préservés sans delta (écrasement à l'identique — SHA-256 ×2 identiques) : kps-conversion/ecosysteme-gif-photo/caches-semantiques 20261129 · gen-plan-suite236/chaine-push-pat 20261218 · gen-link-optimisation 20261218 · git-pendances + clone-chat-archivage + gen-plan-optimisation + installation-ecosysteme 20261213 · index consolidé suite 237 · delta suites 221-232.

## Carte de couverture (union ≡ intégralité 1-238)

| Tranche | Document canonique |
|---|---|
| suites 1-219 | complet 18ᵉ `…20261213-suite219-archive-complete.md` |
| suites 216-220 (transverses) | index hérité `…clone-themes-index-20261213.md` (+ 4 deltas 20261213) |
| suites 221-232 | delta suite 237 `…suite237-delta-suites221-232-20261219.md` (+ volets gen-link 225-230) |
| suites 233-238 | complet 19ᵉ `…suite238-complet-20261219.md` (+ 10 clones thématiques + cet index) |

Union {complet 18ᵉ} ∪ {index 20261213} ∪ {delta suite 237} ∪ {complet 19ᵉ} ∪ {clones thématiques} ≡ faits clés de la discussion entière (1-238) — check 9(a) : aucun fait transverse injecté dans un thème.

## Faits transverses (portés par cet index uniquement)

- **suite 237 (1a28d21629ccab5d)** : verdict de couverture du (ALL) suite 236 (3 fautes) + complétion + push `05251c3d..699e0abb` — séquence transverse à tous les thèmes.
- **suite 238 (1a28d278f6ab62d9)** : exécution (ALL) avec leçon héritage appliquée ; 7 fichiers produits ; vérificateur S1-S8 ×2 PASS ; séquence transverse.
- **Pendance n°1 CRITIQUE reconduite** : révocation/rotation immédiate des PATs ×10 traces — propriétaire-seul. Différés propriétaire-seul reconduits : n°3 Flowith, n°5 GIF. Preuves (≥2, R4) : worklog suites 236/237/238 + clones chaine-push-pat ×2 générations.
- **Chronologie des suites du delta** — 236 (PMs + WARNs + différés, clôturé), 237 (vérification + complétion clones), 238 (ALL présent) : séquence transverse. Preuves (≥2, R4) : worklog.md en-têtes + §1.2 du complet 19ᵉ.
- **Identité** : session web-220878ed-c362-40f9-b12a-5aa08335c14d / chat 11059801-f545-4b90-993f-ee8388b25b2b / channel zai-web / owner bigleon2 — présente dans les 7 documents produits.

## Convention de reprise

1. Reprendre UN sous-projet : ouvrir le clone thématique du thème (auto-suffisant sur son périmètre).
2. Reprendre la discussion GLOBALE : complet 19ᵉ (233-238) + delta suite 237 (221-232) + complet 18ᵉ (1-219) selon la carte de couverture.
3. Actualiser la carte : `clone-chat --theme` ; tout regénérer : `clone-chat (ALL)` — TOUJOURS avec la table héritée (leçon suite 237).

**Garde** : le thème demandé doit figurer dans la table ci-dessus — tout autre slug déclenche l'erreur contrôlée « thème non reconnu — choisir dans la table » (aucun clone inventé).
