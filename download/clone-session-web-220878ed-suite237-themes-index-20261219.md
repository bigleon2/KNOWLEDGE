# INDEX DES CLONES (ALL) — Session web-220878ed · trace 1a28d21629ccab5d · 2026-12-19

> Index canonique consolidé du mode ALL — SUPERSEDE `clone-session-web-220878ed-suite236-themes-index-20261218.md` (qui ne portait que 3 thèmes sans héritage) et fusionne l'héritage de l'index 20261213. Garde mono-source : le clone complet canonique reste la référence par défaut pour toute demande hors périmètre.

## Verdict de couverture (motif de ce tour)

Le dernier clone-chat (ALL) (suite 236, trace 1a28d0b1049e1f3d) n'avait PAS cloné l'intégralité :
1. trou 221-232 — aucune génération ne couvrait ces suites → comblé par le delta `clone-session-web-220878ed-suite237-delta-suites221-232-20261219.md` ;
2. héritage perdu — l'index suite 236 ne citait ni les 7 thèmes hérités du 20261213 (dont **kps-conversion**) ni les 3 clones byte-stables 20261129 → réintégrés ci-dessous ;
3. 3 clones hérités byte-stables 20261129 absents du dépôt → commis ce tour (kps-conversion, ecosysteme-gif-photo, caches-semantiques).

## Table des thèmes (10 — héritage 20261213 + production suite 236 + delta suite 237)

| # | Thème | Slug | Statut | Clone courant | Sur dépôt |
|---|-------|------|--------|---------------|-----------|
| 1 | Mise en page et conversion KPS | `kps-conversion` | CLÔTURÉ (byte-stable, 9/9) | `…clone-theme-kps-conversion-20261129.md` | OUI (commis suite 237) |
| 2 | Optimisation GIF et photo de l'écosystème | `ecosysteme-gif-photo` | CLÔTURÉ (pendance n°5 propriétaire-seul) | `…clone-theme-ecosysteme-gif-photo-20261129.md` | OUI (commis suite 237) |
| 3 | Caches sémantiques | `caches-semantiques` | CLÔTURÉ (byte-stable, 9/9) | `…clone-theme-caches-semantiques-20261129.md` | OUI (commis suite 237) |
| 4 | Installation de l'écosystème | `installation-ecosysteme` | ACTIF (garde É1-INSTALL ; seeds-first v3.53.0) | `…clone-theme-installation-ecosysteme-20261213.md` | OUI |
| 5 | Optimisation gen-plan et disciplines | `gen-plan-optimisation` | ACTIF (v3.51.0→v3.52.0→v3.53.0) | `…clone-theme-gen-plan-optimisation-20261213.md` + delta suite 237 (231-232) | OUI |
| 6 | Git/partage/push et pendances propriétaires | `git-pendances` | ACTIF (pendance n°1 révocation PATs ×10 traces) | `…clone-theme-git-pendances-20261213.md` + delta suite 237 (221-222) + `…suite236-theme-chaine-push-pat-20261218.md` | OUI |
| 7 | Clonage et archivage de session | `clone-chat-archivage` | ACTIF (set ALL consolidé suite 237) | `…clone-theme-clone-chat-archivage-20261213.md` | OUI |
| 8 | gen-plan-suite236 (directive PMs + WARNs) | `gen-plan-suite236` | CLÔTURÉ (G1-G5, 0 WARN résorbées) | `…suite236-theme-gen-plan-suite236-20261218.md` | OUI |
| 9 | Chaîne push/PAT/archive d'intégrité | `chaine-push-pat` | ACTIF (PAT n°2 valide, main==origin/main) | `…suite236-theme-chaine-push-pat-20261218.md` | OUI |
| 10 | Chaîne gen-link (favori de partage) | `gen-link-optimisation` | ACTIF (v2.1.0, 99 %) | `…suite236-theme-gen-link-optimisation-20261218.md` + delta suite 237 (223-226) | OUI |

Delta de couverture : `clone-session-web-220878ed-suite237-delta-suites221-232-20261219.md` (suites 221-224, 226, 231-232 — volets non couverts par les clones suite 236).

## Carte de couverture (union ≡ intégralité 1-236)

| Tranche | Document canonique |
|---|---|
| suites 1-219 | clone complet 18ᵉ `clone-session-web-220878ed-20261213-suite219-archive-complete.md` |
| suites 216-220 (transverses) | index hérité `…clone-themes-index-20261213.md` (+ 4 clones delta 20261213) |
| suites 221-232 | delta suite 237 (+ volets gen-link 225-230 dans le clone `gen-link-optimisation`) |
| suites 233-236 | complet suite 236 `…suite236-complet-20261218.md` (+ 3 clones thématiques + index suite 236) |
| suites 237 (tour présent) | ce tour : vérification de couverture, delta, consolidation d'index, commit des hérités |

Union {18ᵉ} ∪ {index 20261213} ∪ {delta suite 237} ∪ {set suite 236} ∪ {cet index} ≡ faits clés de la discussion entière (1-237) — aucun fait clé hors union (check 9(a)).

## Faits transverses (portés par cet index uniquement)

- KPS : le thème `kps-conversion` est CLÔTURÉ depuis suite 174 et byte-stable depuis le 2026-11-29 — aucune activité KPS dans les suites 220-237 (la dernière mention est le ZIP suite 221 qui embarquait le clone hérité). Le thème N'A PAS disparu de la discussion : seul l'index suite 236 l'avait omis.
- Convention de reprise inchangée (héritée du 20261213) : 1) reprendre UN sous-projet = ouvrir le clone thématique ; 2) reprendre la discussion GLOBALE = ouvrir le complet canonique de la tranche, puis les deltas dans l'ordre de la carte ; 3) `clone-chat --theme` actualise un thème, `clone-chat (ALL)` regénère avec héritage (leçon suite 237 : (ALL) ne doit JAMAIS perdre la table héritée).
- Traces consignées : …1a28d0b1049e1f3d (236 clonage) → 1a28d21629ccab5d (237 présent).

**Garde** : le thème demandé doit figurer dans la table ci-dessus — tout autre slug déclenche l'erreur contrôlée « thème non reconnu — choisir dans la table » (aucun clone inventé).
