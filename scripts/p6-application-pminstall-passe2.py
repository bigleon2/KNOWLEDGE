#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P6 passe 2 — PM-INSTALL < 40 960 (B1 verrouillé). 0 OK · 2 ABANDON · 3 dépassement."""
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


# §2 table : critères de passage resserrés
rl("| 3 | **gen-plan** |", "| 3 | **gen-plan** | PM gen-plan le plus récent §5 → `skills/gen-plan/` (SKILL.md + `references/` + `evals/`) | Checks §6 du PM | Lignes ±tolérance ; refs présentes ; JSON valide |")
rl("| 4 | **correct-work** |", "| 4 | **correct-work** | PM correct-work le plus récent §5 → `skills/correct-work/SKILL.md` (assemblage §4+§A+§1+§2+§3+§10) | Checks §6 du PM | ~200-400 L ; 3 modes ; 5 étapes |")
rl("| 5 | **clone-chat** |", "| 5 | **clone-chat** | PM clone-chat le plus récent §5 → `skills/clone-chat/SKILL.md` + `références/clone-template.md` (§9.1) | Checks §6 du PM | ~300-450 L ; 7+1 étapes ; template présent |")
rl("| 6 | **refactor-guard** |", "| 6 | **refactor-guard** | PM refactor-guard le plus récent §5 → `skills/refactor-guard/` (4e famille D009 — installation N0, `enabled: false`) | Checks §6 du PM | 11 scripts stdlib + 2 references + 2 evals ; self-tests 79/79 |")
rl("| 10 | **Publication** |", "| 10 | **Publication** | Archive zip (round-trip byte-identique) + worklog — canal download/ supprimé (décision v2.2, garde `scripts/task14-scan-doublons.py`) | Round-trip + scan doublons 0 | N/N round-trip OK ; 0 doublon download/ |")
rl("| 11 | **Clôture** |", "| 11 | **Clôture** | clone-chat (archivage session) + KNOWLEDGE.md si nouveau skill | 8 checks S1-S8 clone-chat | Clone scellé, idempotent |")

# §2bis fermeture : liste resserrée
rl("- leurs éléments liés, dérivés MÉCANIQUEMENT au moment de l'installation",
   "- leurs éléments liés, dérivés MÉCANIQUEMENT (jamais figés — KO-L003) : dépendances déclarées (frontmatter + KB « Dépend de ») et affectations SHARED §7 — à date : `resource-monitor`, `prompt-engineering`, les 4 disciplines d'exécution (context/loop/graph/harness), les 5 disciplines n°54/n°55/56 (fleet, memory, spec-driven, refactoring-engineering, agent-engineering), `refactoring-test`, `refactor-guard`, `knowledge-observer`, `audit-provenance`, `skill-creator`, `agent-creator`, `script-creator`, `script-reviewer`, `script-mon-ecosysteme-infrastructure`, `skill-finder-cn`, `alias-eco` ;")

# §2ter socle : lignes resserrées
rl("| `download/mon-ecosysteme_archive.zip` |", "| `download/mon-ecosysteme_archive.zip` | Véhicule d'intégrité v2.2 — unique voie de diffusion du corpus | Étapes 1-2, 10 |")
rl("| `scripts/bootstrap-ecosysteme.py` |", "| `scripts/bootstrap-ecosysteme.py` | ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap de session (GO-1 Task 107 — 1 commande : préflight git → dry-run → installation → sweep §0 → certification → É1-INSTALL) | Toutes étapes |")

# §4 interactions : natures resserrées
rl("| gen-plan —délègue→ prompt-engineering |", "| gen-plan —délègue→ prompt-engineering | 0-11 | Optimisation fine des prompts |")
rl("| correct-work —délègue→ alias-eco |", "| correct-work —délègue→ alias-eco | 4, 9(b) | Mode PROJET — registre des phrases récurrentes (v2.8.0) |")

# §5 : ligne fusion condensée
rl("| (fusion v1.1.0) | Périmètre absorbé |", "| (fusion v1.1.0) | Périmètre absorbé | INSTALL-ECOSYSTEME.md v1.0.0 supprimé 2026-10-02 — périmètre porté par le §A ; recréer un second installateur est interdit (R4) |")

# §7 : lignes détaillées resserrées
rl("| v1.7.0 | 2026-10-12 |", "| v1.7.0 | 2026-10-12 | Directive Task 9 — étape 6 refactor-guard au pipeline (10→11) ; périmètre COMPLET explicite (toutes entrées KB) ; fermeture MINIMALE +6 ; §A.3 +6 ; cascade SHARED v1.7.6/ULTRA/propagate/archive |")
rl("| v1.8.0 | 2026-10-23 |", "| v1.8.0 | 2026-10-23 | Directive Task 18 — MÉCANISME DUAL (§3.2 : installation directe défaut / assemblage bootstrap) ; alias-eco au périmètre ; 4 PMs régénérés |")
rl("| v1.9.0 | 2026-11-04 |", "| v1.9.0 | 2026-11-04 | Task 49 — règle d'or n°8 codifiée (note §2, contrôle §3.5, §A.1) ; renommage `PM skills/` → `@PM-SKILLS/` (git mv 107 dossiers) ; CASCADE PRÉALABLE v1.8.16 |")
rl("| v1.10.0 | 2026-11-19 |", "| v1.10.0 | 2026-11-19 | GO-1 Task 107 — §3.2(c) ENTRÉE CANONIQUE bootstrap de session (orchestration R4 ; gains Task 105) ; §2ter +1 ; SHARED v1.7.40 ; ULTRA régénéré |")
rl("| v1.10.7 | 2026-11-28 |", "| v1.10.7 | 2026-11-28 | Task 12 — C1 garde AMORÇABLE §3.2-d (shim → repli) ; C2 sweep §0 ; C3 core.fileMode false ; C4 pin descendant-tolérant ; C5 SEEDS-FIRST ; socle += sweep-entetes-shared.py |")
rl("| v1.10.8 | 2026-11-28 |", "| v1.10.8 | 2026-11-28 | KO-L004 gen-plan v3.49.0 ; SHARED v1.7.47 ; frontière sweep-entetes ↔ sync-context-block (trace 1a21e38435b96641) ; alignement n°9 ↔ É1-INSTALL |")
rl("| v1.10.9 | 2026-11-29 |", "| v1.10.9 | 2026-11-29 | KO-L004 mécanique : clone-chat v2.0.2→v2.3.2 ; SHARED v1.7.48 (§6.1), §2ter, §A.3 |")
rl("| v1.6.0 | 2026-10-09 |", "| v1.6.0 | 2026-10-09 | Directive KO-L004 v1.1.0 — §2quater génération automatique du PM (generer-pm-skill.py, B1, garde R2, recalibrage inclus, idempotent ×2) |")
rl("| v1.3.1 | 2026-10-02 |", "| v1.3.1 | 2026-10-02 | Résorption cas correct-work (Task 16) : PMs v2.6.0/v2.7.0 matérialisés B1 ; CORPUS_ATTENDU 24→26 ; round-trip 26/26 |")
rl("| v1.3.0 | 2026-10-02 |", "| v1.3.0 | 2026-10-02 | Décision v2.2 — canal download/ supprimé ; étape 7 recalibrée ; garde anti-doublons task14-scan-doublons.py |")
rl("| v1.4.0 | 2026-10-03 |", "| v1.4.0 | 2026-10-03 | Task 23 — profil MINIMALE §2bis (task23-install-minimale.py) ; COMPLET défaut ; corpus/archive intacts |")
rl("| v1.2.0 | 2026-10-02 |", "| v1.2.0 | 2026-10-02 | Dérivation dynamique « PM le plus récent » (3 familles) + garde anti-rétrogradation R2 §3.2 |")
rl("| v1.1.0 | 2026-10-02 |", "| v1.1.0 | 2026-10-02 | Fusion INSTALL-ECOSYSTEME.md en §A (source unique) ; réparation CONTEXTE SYSTÈME (@1519bbe) ; étape 2 « Archive » ; invariants KO-L003 |")
rl("| v1.0.0 | 2026-09-06 |", "| v1.0.0 | 2026-09-06 | Création — pipeline 10 étapes (cartographie des interactions) ; critères §3 ; certification CIBLE PASS 31/31 |")

# En-tête : Complète resserrée une fois de plus
rl("Complète : ce fichier est l'UNIQUE source",
   "Complète : UNIQUE source d'installation de l'écosystème — périmètre (§A) + ordre optimal (§2) + étendue COMPLET/MINIMALE (§2bis) + références des PMs et socle indispensable (§2ter) + génération automatique du PM à toute montée de version (§2quater, KO-L004 v1.1.0) + critères de passage (§3) + MÉCANISME DUAL (v1.8.0, §3.2 : installation directe par défaut — exécutant `scripts/eco_install_pipeline.py` ; assemblage = voie bootstrap) + alias-eco au périmètre (v1.8.0) + ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap (v1.10.0, §3.2-c : `scripts/bootstrap-ecosysteme.py`, GO-1 Task 107) + 4e famille refactor-guard (v1.7.0, D009).")

# Fast-path : resserré
rl("> **FAST-PATH (P1 défense en profondeur",
   "> **FAST-PATH (P1 + P8 — validation propriétaire P2-P8, 2026-12-05)** : toute exécution de ce pipeline commence OBLIGATOIREMENT par `ensure-installed.py --check` — rc=0 → NO-OP immédiat : ne pas relire ce fichier au-delà de cet avertissement, répondre « écosystème prêt » (sortie courte `--quiet` ~30 tokens ; « à jour ? » en une lecture : `--marqueur`, P7) ; **P8** : pipeline JAMAIS exécuté en direct sans verdict de garde rc≠0 (SHARED §1.2/§3.2, gen-plan §1.16) — seuls un rc≠0 authentique ou une directive explicite (/R) ouvrent la voie complète (fermeture MINIMALE sinon — règle d'or n°9, trace 1a21e38435b96641).")

if abandons:
    print("ABANDON SANS ÉCRITURE :")
    for a in abandons:
        print("  -", a)
    sys.exit(2)

nouveau_texte = "\n".join(lignes)
PMI.write_text(nouveau_texte, encoding="utf-8")
taille_apres = len(nouveau_texte.encode("utf-8"))
print(f"PM-INSTALL : {taille_avant} → {taille_apres} octets (cible < 40 960)")
sys.exit(0 if taille_apres < 40960 else 3)
