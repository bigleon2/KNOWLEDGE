#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P6 passe 3 — marge pour le refresh CTX générateur (+~700 o attendus) (B1 verrouillé)."""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import sys
from pathlib import Path

PMI = Path("/home/z/my-project/skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md")
texte = PMI.read_text(encoding="utf-8")
lignes = texte.split("\n")
abandons = []
taille_avant = len(texte.encode("utf-8"))


def rl(prefixe, nouveau, attendu=1):
    idx = [i for i, l in enumerate(lignes) if l.startswith(prefixe)]
    if len(idx) != attendu:
        abandons.append(f"ligne « {prefixe[:60]}… » : {len(idx)} occ., attendu {attendu}")
        return
    lignes[idx[0]] = nouveau


# §2ter objet : resserré
rl("**Objet (directive utilisateur « faire appel à la dernière version des prompts maîtres »)**",
   "**Objet** : instantané explicite des PMs sources mobilisés aux étapes 3-6 (gen-plan, correct-work, clone-chat, refactor-guard — D009) et des fichiers de socle indispensables ; complète sans les remplacer les mécanismes dynamiques (dérivation « PM le plus récent » KO-L003 = mécanique de référence, garde R2) ; rafraîchi à chaque révision.")
# §2bis objet : resserré une fois de plus
rl("**Objet** : le profil MINIMALE n'installe que",
   "**Objet** : profil MINIMALE = éléments nécessaires à `gen-plan`, `correct-work`, `skills-inventory` (+ liés) et agents ULTRA/SHARED/SYNC-CONTEXT. **SEEDS-FIRST (v1.10.7, C5)** : les 3 seeds vérifiés EN PREMIER — une absence de seed déclenche la réinstallation canonique (§3.2) AVANT tout scan KB (§3.2-d).")
# §3.2 (a) : pin resserré
rl("**(a) Installation DIRECTE — voie PAR DÉFAUT (v1.8.0)**",
   "**(a) Installation DIRECTE — voie PAR DÉFAUT (v1.8.0)** : lorsque le dépôt est disponible (clone git local, règle d'or n°4), les étapes 3-6 copient telles quelles les **formes installées certifiées** du dépôt (SKILL.md, references/, evals/, scripts/) — **garde R2 anti-rétrogradation** + **authenticité** (pin descendant-tolérant v1.10.7 : fetch anonyme systématique, divergence HEAD ↔ origin/main RAPPORTÉE, réalignement si origin/main descend, STOP si historique réécrit). Exécutant : `scripts/eco_install_pipeline.py` (sync union + garde R2 + rescellement archive).")
# §3.5 : resserré
rl("Le contrôle vérifie MÉCANIQUEMENT (v1.9.0, Task 49)",
   "Contrôle mécanique (v1.9.0, Task 49) : (a) 0 `PROMPT-MAITRE-*` sous `skills/<skill>/` hors corpus autorisés (`@mon-ecosysteme/`, `@PM-SKILLS/`, `@historique/`, `@photos/`) ; (b) toute forme sous `skills/` (hors `@`) porte un `SKILL.md` ; (c) sources de déploiement EXCLUSIVEMENT les formes certifiées du clone — garde portée par l'installateur (`install-ecosysteme-local.sh`, exit 1 à toute dérive) ; toute dérive = correction + re-certification (§3.3) — la source de vérité reste `skills/<skill>/SKILL.md`.")
# §2ter socle : 3 lignes fusionnées
rl("| `scripts/refactoring-test-graph.py` |", "| `scripts/refactoring-test-graph.py` | Outil n°55 — graphe d'interactions (blast radius) | Usage refactoring (pré-vol/post-vol) |")
rl("| `scripts/install-ecosystem.py` · `ensure-installed.py` · `task23-install-minimale.py` |", "| `scripts/install-ecosystem.py` · `ensure-installed.py` · `task23-install-minimale.py` | Bootstrap, réinstallation garantie (garde É1-INSTALL), profil MINIMALE | Étapes 3-8 |")
# §2 pipeline : lignes 0-2 resserrées
rl("| 0 | **Contexte** |", "| 0 | **Contexte** | Lire PROMPT-MAITRE-SHARED.md (§0-§7) | — | Conventions, variables, relations connues |")
rl("| 1 | **Corpus** |", "| 1 | **Corpus** | Vérifier `@mon-ecosysteme/` (invariant `CORPUS_ATTENDU` du checker) | SHAs corpus ↔ archive (check-ecosysteme-integrity.py) | N/N présents, byte-identité OK |")
rl("| 2 | **Archive** |", "| 2 | **Archive** | Round-trip `download/mon-ecosysteme_archive.zip` ↔ corpus (miroir supprimé v2.0 ; canal download/ supprimé v2.2) | check-ecosysteme-integrity.py §2 | corpus ⊆ archive byte-identique |")
# dérivation : resserrée
rl("**Dérivation « PM le plus récent » (v1.2.0, KO-L003)**",
   "**Dérivation « PM le plus récent » (v1.2.0, KO-L003)** : le PM source de chaque famille = le plus récent du corpus (tri semver des suffixes `-vX.Y.Z.md` — jamais un numéro figé). **Garde anti-rétrogradation (R2)** : PM dérivé < SKILL.md installé → forme installée conservée (jamais de rétrogradation, écart journalisé). Cas correct-work RÉSORBÉ v1.3.1 (Task 16).")
# pointeur archive §7 : resserré
rl("> **Historique intégral verbatim (pré-compaction P6)**",
   "> **Historique intégral verbatim (pré-compaction P6)** : `skills/@historique/historiques-par-skill/install-ecosysteme.md` (R4 byte-identité — référence ; le tableau ci-dessus est le résumé vivant ; détails : archive + worklog).")
# §2quater : mécanique resserrée
rl("**Mécanique** (`scripts/generer-pm-skill.py`, stdlib",
   "**Mécanique** (`scripts/generer-pm-skill.py`, stdlib — `--check` / `--generate <famille|all> [--delta FILE] [--dry-run]`) : source de vérité = frontmatter `version:` du SKILL.md ; base = PM le plus récent (KO-L003) ; substitutions verrouillées (ABANDON si motif ≠ n, B1) ; garde R2 ; recalibrage croisé inclus (SHARED §6.1, §2ter/§A.3, historiques, CTX dérivé) ; codes retour 0/1/2/3.")

if abandons:
    print("ABANDON SANS ÉCRITURE :")
    for a in abandons:
        print("  -", a)
    sys.exit(2)

nouveau_texte = "\n".join(lignes)
PMI.write_text(nouveau_texte, encoding="utf-8")
taille_apres = len(nouveau_texte.encode("utf-8"))
print(f"PM-INSTALL : {taille_avant} → {taille_apres} octets (cible < 40 960, marge refresh CTX requise)")
sys.exit(0 if taille_apres < 40960 else 3)
