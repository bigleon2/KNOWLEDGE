#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
P1 fast-path + P6 + P8 — édition B1 verrouillée de skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md
(validation propriétaire P2-P8, 2026-12-05 — protocoles : R6 fusion, R4 archive verbatim,
KO-L003 invariants dynamiques, ancres générateur préservées : « Version : 1.10.9 »,
« ## §0 — Objet et règle zéro », ligne §2ter gen-plan v3.49.0, instantané §A.3 — INTACTES).

§7 : toutes les lignes compactées (1 ligne/version) — la table ORIGINALE migre VERBATIM
vers skills/@historique/historiques-par-skill/install-ecosysteme.md (R4 byte-identité, SHA).
Codes retour : 0 OK · 2 ABANDON · 3 dépassement limite 40 960.
"""
import hashlib
import re
import sys
from pathlib import Path

RACINE = Path("/home/z/my-project")
PMI = RACINE / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"
ARCHIVE = RACINE / "skills/@historique/historiques-par-skill/install-ecosysteme.md"

texte = PMI.read_text(encoding="utf-8")
lignes = texte.split("\n")
abandons = []
taille_avant = len(texte.encode("utf-8"))


def remplacer_ligne(prefixe, nouveau, attendu=1):
    idx = [i for i, l in enumerate(lignes) if l.startswith(prefixe)]
    if len(idx) != attendu:
        abandons.append(f"ligne « {prefixe[:60]}… » : {len(idx)} occ., attendu {attendu}")
        return None
    lignes[idx[0]] = nouveau
    return idx[0]


def remplacer_bloc(prefixe_debut, prefixe_fin, nouveau):
    i_d = [i for i, l in enumerate(lignes) if l.startswith(prefixe_debut)]
    i_f = [i for i, l in enumerate(lignes) if l.startswith(prefixe_fin)]
    if len(i_d) != 1 or len(i_f) != 1 or i_d[0] > i_f[0]:
        abandons.append(f"bloc « {prefixe_debut[:50]}… » → « {prefixe_fin[:50]}… »")
        return
    lignes[i_d[0]:i_f[0] + 1] = nouveau.split("\n")


# ── 1. En-tête : Complète/Référence condensés ────────────────────────────────
remplacer_ligne(
    "Complète : ce fichier est l'UNIQUE source",
    "Complète : ce fichier est l'UNIQUE source d'installation de l'écosystème — périmètre (§A) + ordre optimal (§2) + étendue COMPLET/MINIMALE (§2bis) + références des dernières versions des PMs et du socle indispensable (§2ter) + génération automatique du PM à toute montée de version (§2quater, KO-L004 v1.1.0) + critères de passage (§3) + MÉCANISME DUAL d'installation (v1.8.0, §3.2 : installation directe des formes certifiées par défaut — exécutant `scripts/eco_install_pipeline.py` ; assemblage depuis les PMs = voie bootstrap corpus-seul) + alias-eco au périmètre (v1.8.0) + ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap de session (v1.10.0, §3.2-c : `scripts/bootstrap-ecosysteme.py`, GO-1 Task 107) + 4e famille refactor-guard (v1.7.0, décision D009).",
)
remplacer_ligne(
    "Référence : §2ter — instantané explicite",
    "Référence : §2ter (instantané explicite des PMs sources et du socle — rafraîchi à chaque révision) ; la dérivation dynamique « PM le plus récent » (KO-L003) demeure la mécanique de référence ; §2quater (v1.6.0) — génération mécanique du PM (`scripts/generer-pm-skill.py`).",
)

# ── 2. Fast-path P1 + P8 inséré après « Fonction héritée » ───────────────────
idx_fh = [i for i, l in enumerate(lignes) if l.startswith("Fonction héritée (SHARED §7)")]
if len(idx_fh) != 1:
    abandons.append(f"« Fonction héritée » : {len(idx_fh)} occ., attendu 1")
else:
    lignes.insert(
        idx_fh[0] + 1,
        "\n> **FAST-PATH (P1 défense en profondeur + P8 — validation propriétaire P2-P8, 2026-12-05)** : toute exécution de ce pipeline commence OBLIGATOIREMENT par `ensure-installed.py --check` — rc=0 → NO-OP immédiat : ne pas relire ce fichier au-delà du présent avertissement, répondre « écosystème prêt » (sortie courte `--quiet` ~30 tokens ; réponse « à jour ? » en une lecture : `--marqueur`, P7) ; **P8** : ce pipeline ne s'exécute JAMAIS en direct sans verdict de garde rc≠0 (SHARED §1.2/§3.2, gen-plan §1.16) — seuls un rc≠0 authentique ou une directive explicite de réinstallation (prompt /R) ouvrent la voie complète ci-dessous (fermeture MINIMALE adaptée au plan sinon — règle d'or n°9, précision trace 1a21e38435b96641).",
    )

# ── 3. §0 (Objet et règle zéro) : corps condensé (règle zéro/variables déjà dans l'extrait CTX au-dessus) ──
remplacer_bloc(
    "Ce fichier est la **source de vérité unique de l'installation**",
    "Variables (SHARED §1.1)",
    """Ce fichier est la **source de vérité unique de l'installation** — périmètre et ordre — pour installer l'écosystème Knowledge de façon optimale, reproductible et vérifiable. Il fusionne le contenu de `INSTALL-ECOSYSTEME.md` v1.0.0 (supprimé 2026-10-02 — fin de la double source, R4). Règle zéro et variables : portées par l'extrait CONTEXTE SYSTÈME ci-dessus (dérivé du SHARED vivant — v1.9.16) ; aucune étape ne produit d'effet public avant le passage des arbitres (§4).""",
)

# ── 4. §1 (Pourquoi cet ordre) : condensé ────────────────────────────────────
remplacer_bloc(
    "L'ordre dérive du graphe d'interactions cartographié",
    "8. **Rien ne se publie sans certification**",
    """L'ordre dérive du graphe d'interactions cartographié (README §8, SHARED §3.1) :

1. **Rien ne s'interprète sans le socle** — SHARED est l'étape 0-1.
2. **Rien ne s'installe depuis une source non authentifiée** — formes certifiées du DÉPÔT (garde R2 + arbitres) ou assemblage depuis les PMs du corpus authentifié (archive scellée) → intégrité étape 2.
3. **L'archive garantit la byte-identité** — round-trip `download/mon-ecosysteme_archive.zip` → étape 2.
4. **gen-plan avant les skills qu'il orchestre** — correct-work et clone-chat s'enregistrent auprès d'un gen-plan présent → étape 3.
5. **correct-work et clone-chat après gen-plan** — direction de dépendance dominante (gen-plan —invoque→ correct-work) → étapes 4-5.
6. **Le registre KB après les skills** — une entrée sans skill installé est une référence morte → étape 7.
7. **L'outillage avant la certification** — les arbitres vérifient l'état installé → étape 8.
8. **Rien ne se publie sans certification** — archives produites après verdicts PASS (canal download/ supprimé, décision v2.2) → étapes 9-10.""",
)

# ── 5. Notes de fin de §2 : condensées ───────────────────────────────────────
remplacer_bloc(
    "Note (règle d'or n°8, v1.9.0",
    "## §2bis — Étendue d'installation",
    """Note (règle d'or n°8, v1.9.0) : le pipeline installe EXCLUSIVEMENT les formes installées certifiées `skills/<skill>/` — JAMAIS les prompts maîtres (`@mon-ecosysteme/`, `@PM-SKILLS/` ni miroirs) ; garantie MÉCANIQUE (§3.5 + garde installateur — exit 1 à toute dérive).

Note (mécanisme dual, v1.8.0) : les étapes 3-6 s'exécutent par installation DIRECTE des formes certifiées du dépôt (voie par défaut, §3.2-a) ; la colonne « Source → Destination » décrit la voie bootstrap (§3.2-b) ; depuis KO-L004 v1.1.0 la génération est SKILL.md → PM et le dépôt porte les formes certifiées — l'installation directe est la voie judicieuse quand le dépôt est disponible.

Note (CIBLE, 2026-09-06 ; v1.7.0) : les skills sans PM propre (`skills-inventory`, `skill-creator`, `agent-creator`, `fullstack-dev`) existent comme entrées KB mobilisées à l'exécution ; les 8 disciplines + trio refactoring + `prompt-engineering` ont des formes installées matérielles — périmètre COMPLET (§2bis) via le registre KB.

Note (recalibrage v1.1.0) : comptes et versions d'époque remplacés par des invariants dynamiques (KO-L003) — `CORPUS_ATTENDU` du checker fait foi ; « PM le plus récent » dérivé du listing réel ; critères numériques = verdicts des arbitres courants.

## §2bis — Étendue d'installation : profils COMPLET (défaut) et MINIMALE (v1.4.0, Task 23)""",
)

# ── 6. §2bis : SEEDS-FIRST + propriétés condensés ────────────────────────────
remplacer_ligne(
    "**Objet (directive propriétaire « gagner de la place sur le disque dur »)**",
    "**Objet** : le profil MINIMALE n'installe que les éléments nécessaires à `gen-plan`, `correct-work`, `skills-inventory` (+ liés) et les agents ULTRA/SHARED/SYNC-CONTEXT. **Vérification SEEDS-FIRST (v1.10.7, C5)** : les 3 seeds (`gen-plan/`, `correct-work/`, `skills-inventory/`) sont vérifiés EN PREMIER — une absence de seed (wipe/réinjection plateforme, cas Task 12) déclenche la réinstallation canonique (§3.2) AVANT tout scan KB (§3.2-d).",
)
remplacer_ligne(
    "**Propriétés** : le profil COMPLET demeure le DÉFAUT",
    "**Propriétés** : COMPLET demeure le DÉFAUT et couvre les formes installées de TOUTES les entrées KB (8 disciplines + trio refactoring + 4e famille incluses) ; la fermeture MINIMALE est calculée par `scripts/task23-install-minimale.py` (manifeste `scripts/install-profile.json` : profil, fermeture, empreintes, gain mesuré) ; corpus `@mon-ecosysteme/` et archive d'intégrité restent TOUJOURS complets — l'élagage ne s'applique qu'à l'arbre installé.",
)

# ── 7. §2ter : ligne sweep-entetes + versions historiques condensées (gen-plan row INTACTE) ──
remplacer_ligne(
    "| `scripts/sweep-entetes-shared.py` |",
    "| `scripts/sweep-entetes-shared.py` | Balayage §0 — alignement mécanique des en-têtes §0 sur le SHARED vivant (v1.10.7 C2). **Frontière R4 (v1.10.8)** : RÉPARATION §0 au bootstrap — DISTINCT de `sync-context-block.py` (INJECTION §0 à la GÉNÉRATION, skill script-mon-ecosysteme-infrastructure) — rôles complémentaires, aucune fusion | Étape installation (bootstrap 3-bis) |",
)
remplacer_ligne(
    "**Versions historiques (jamais sources d'installation)**",
    "**Versions historiques (jamais sources d'installation)** : les PMs antérieurs sont archivés (Task 16, 2026-10-11 — directive « ne garder que la dernière version ») dans `skills/@historique/prompts-maitres/` (byte-identité SHA-256 scellée ; historique par skill : `skills/@historique/historiques-par-skill/`) — les étapes 3-6 ne les mobilisent jamais (garde R2 ; SYNC-CONTEXT v1.4.2 rétro-compatibilité R2).",
)

# ── 8. §2quater : condensé ────────────────────────────────────────────────────
remplacer_bloc(
    "**Directive KO-L004 v1.1.0 (gen-plan §1.15",
    "**Non-régression** : ce §2quater complète §2ter sans le remplacer",
    """**Directive KO-L004 v1.1.0 (gen-plan §1.15 — matérialisation M4)** : chaque montée de version d'un skill des 4 familles (D009) génère MÉCANIQUEMENT — avant toute certification — le PM `PROMPT-MAITRE-<famille>-v<version>.md` dans `@mon-ecosysteme/` ; aucun PM n'est rédigé à la main (le script génère, l'agent ne complète que les deltas sémantiques).

**Mécanique** (`scripts/generer-pm-skill.py`, stdlib — `--check` / `--generate <famille|all> [--delta FILE] [--dry-run]`) : source de vérité = frontmatter `version:` du SKILL.md ; base = PM le plus récent du corpus (KO-L003) ; substitutions verrouillées (ABANDON si motif ≠ n occurrences, B1) ; garde anti-rétrogradation R2 ; recalibrage croisé inclus (SHARED §6.1, PM-INSTALL §2ter/§A.3, historiques, CONTEXTE SYSTÈME dérivé — v1.9.16) ; rapport de couverture `scripts/generer-pm-report.json` ; codes retour 0 ok/no-op · 1 écart · 2 ABANDON · 3 usage.

**Non-régression** : ce §2quater complète §2ter sans le remplacer""",
)

# ── 9. §3.2 (a)-(d) + dérivation : condensés ─────────────────────────────────
remplacer_ligne(
    "**(a) Installation DIRECTE — voie PAR DÉFAUT (v1.8.0)**",
    "**(a) Installation DIRECTE — voie PAR DÉFAUT (v1.8.0)** : lorsque le dépôt est disponible (clone git local, règle d'or n°4), les étapes 3-6 copient telles quelles les **formes installées certifiées** du dépôt (SKILL.md, references/, evals/, scripts/), avec **garde R2 anti-rétrogradation** et **garde d'authenticité** (pin descendant-tolérant v1.10.7 — fetch anonyme systématique, divergence HEAD ↔ origin/main RAPPORTÉE, réalignement `git pull --rebase` si origin/main descend de la base (`git merge-base --is-ancestor`), STOP si historique réécrit). Exécutant canonique : `scripts/eco_install_pipeline.py` (sync union + garde R2 + rescellement archive).",
)
remplacer_ligne(
    "**(b) Assemblage depuis les PMs — voie BOOTSTRAP",
    "**(b) Assemblage depuis les PMs — voie BOOTSTRAP (corpus/archive seul)** : les SKILL.md sont ASSEMBLÉS depuis les PMs (jamais copiés à l'aveugle) — les §5 des 4 PMs familles demeurent la SPÉCIFICATION de la forme installée (les deux voies produisent des formes byte-identiques) ; références extraites des blocs ```` ```markdown ```` du §9 avec fences incluses (round-trip déterministe, balance des fences).",
)
remplacer_ligne(
    "**(c) Entrée consolidée canonique — bootstrap de session en 1 commande (v1.10.0",
    "**(c) Entrée consolidée canonique (v1.10.0, GO-1 Task 107)** : préflight git dépôt (`reset --hard` LOCAL + fetch anonyme) → dry-run lecture seule → installation canonique (a) avec rescellement v2.3 + manifeste → certification 6 arbitres → garde É1-INSTALL, par le POINT D'ENTRÉE UNIQUE `scripts/bootstrap-ecosysteme.py` (orchestration R4 — aucune logique de verdict dupliquée, R2). Gains mesurés (campagne Task 105) : −83,3 % tours, −97,6 % octets, sans perte de garantie. **v1.10.7** : préflight `core.fileMode false` (C3) + étape 3-bis sweep §0 (C2 — `scripts/sweep-entetes-shared.py`, extinction classe « §0 STALE » réinjectée plateforme) + seeds MINIMALE vérifiés en premier (C5). `scripts/auto-install-ecosysteme.py` (D727) demeure le self-healing à couverture partielle (redondance de voie, S2 Task 105).",
)
remplacer_ligne(
    "**(d) Garde AMORÇABLE — fin de l'œuf-et-la-poule (v1.10.7",
    "**(d) Garde AMORÇABLE — fin de l'œuf-et-la-poule (v1.10.7, C1 — Task 12)** : le point d'entrée de la garde É1-INSTALL est le SHIM `scripts/ensure-installed.py` (ou le bootstrap §3.2-c), JAMAIS le seul script du skill gen-plan. Si `skills/gen-plan/scripts/ensure-installed.py` est absent, le shim détecte l'**AMNÉSIE** et DÉLÈGUE au bootstrap canonique (§3.2-c) ; garde anti-récursion `ECO_REPLI_ACTIF=1` (rappel avec skill absent → AMNESIE-PERSISTANTE rc 2) ; `ECO_SIMULER=1` = mode test. **NOTE FLUX** : toute évolution des exécuteurs se fait DANS LE DÉPÔT (éditer → committer) PUIS le bootstrap sync l'hôte.",
)
remplacer_ligne(
    "**Dérivation « PM le plus récent » (v1.2.0, KO-L003)**",
    "**Dérivation « PM le plus récent » (v1.2.0, KO-L003)** : le PM source de chaque famille est le plus récent du corpus (tri semver des suffixes `-vX.Y.Z.md` — jamais un numéro figé). **Garde anti-rétrogradation (R2)** : si la version du PM dérivé est inférieure à celle du SKILL.md installé, la forme installée est conservée (l'assemblage ne rétrograde jamais, écart journalisé). Cas correct-work (corpus v2.5.1 < installé v2.7.0) RÉSORBÉ depuis v1.3.1 (Task 16 — PMs matérialisés méthode B1).",
)
remplacer_ligne(
    "Le contrôle vérifie MÉCANIQUEMENT que l'installation n'a déployé aucune forme",
    "Le contrôle vérifie MÉCANIQUEMENT (v1.9.0, Task 49) : (a) 0 fichier `PROMPT-MAITRE-*` sous `skills/<skill>/` hors corpus autorisés (`@mon-ecosysteme/`, `@PM-SKILLS/`, `@historique/`, `@photos/`) ; (b) toute forme installée sous `skills/` (hors `@`) porte un `SKILL.md` ; (c) sources de déploiement EXCLUSIVEMENT les formes certifiées du clone — `@PM-SKILLS/` jamais source ni déployé ; garde portée par l'installateur (`install-ecosysteme-local.sh` — exit 1 à toute dérive). Toute dérive = correction puis re-certification complète (§3.3) AVANT toute autre action — la source de vérité reste la forme installée `skills/<skill>/SKILL.md`.",
)

# ── 10. §3.4 condensé ────────────────────────────────────────────────────────
remplacer_ligne(
    "Tout blocage (fichier absent, wipe inter-sessions",
    "Tout blocage (fichier absent, wipe inter-sessions, outil perdu) = signal d'adaptation, jamais un arrêt (règle d'or n°1) : contournement conforme, journalisation worklog, reprise à l'étape en échec ; le wipe est documenté — ré-exécuter ce pipeline depuis l'étape 2.",
)

# ── 11. §5 + §6 : lignes condensées ──────────────────────────────────────────
remplacer_ligne(
    "| PROMPT-ULTRA-MAITRE-ORCHESTRATION.md | Route à l'usage (généré idempotent) |",
    "| PROMPT-ULTRA-MAITRE-ORCHESTRATION.md | Route à l'usage (généré idempotent) | Point d'entrée d'orchestration globale — route chaque demande sans dupliquer le contenu (v1.0.0) ; ce fichier reste la source d'INSTALLATION |",
)
remplacer_ligne(
    "- Ce fichier est l'UNIQUE source d'installation (documentaire et orchestration)",
    "- Ce fichier est l'UNIQUE source d'installation : il ne détient pas la méthode prompt-engineering (héritée, SHARED §7), ne remplace pas les §5 des PMs, et la recréation d'un installateur parallèle est interdite (R4 — leçon fusion v1.1.0).",
)

# ── 12. §7 : table compactée + archive verbatim R4 ───────────────────────────
i_h7 = [i for i, l in enumerate(lignes) if l.startswith("| Version | Date | Changements |")]
if len(i_h7) != 1:
    abandons.append(f"§7 en-tête table : {len(i_h7)} occ., attendu 1")
else:
    debut = i_h7[0] + 2  # après la ligne de séparation
    fin = [i for i, l in enumerate(lignes) if l.startswith("Révision documentaire 2026-10-11")][0]
    lignes_table = lignes[debut:fin]
    rows = [l for l in lignes_table if l.startswith("| v")]
    sha_table = hashlib.sha256("\n".join(lignes[debut:fin]).encode("utf-8")).hexdigest()

    mains = {
        "v1.0.0": "Création (directive utilisateur) — pipeline 10 étapes issu de la cartographie des interactions ; principes §1 ; critères §3 ; règle d'or n°1 + canal R-1 ; certification CIBLE PASS 31/31",
        "v1.1.0": "Fusion INSTALL-ECOSYSTEME.md v1.0.0 en §A (source unique) ; réparation CONTEXTE SYSTÈME (@1519bbe) ; étape 2 « Archive » (décision v2.0) ; invariants dynamiques KO-L003 ; correct-work étape 1 gen-plan obligatoire",
        "v1.1.1": "Cross-ref §5 : ULTRA v1.0.0 (route à l'usage, généré idempotent) — complément de cohérence",
        "v1.2.0": "Dérivation dynamique « PM le plus récent » généralisée (3 familles) + garde anti-rétrogradation R2 §3.2 (cas correct-work résorbé) ; SHARED §6.1, ULTRA, archive",
        "v1.3.0": "Décision d'architecture v2.2 — canal download/ supprimé (14 fichiers corpus effacés) ; étape 7 recalibrée (sync-download → certification-complete) ; étape 9 garde anti-doublons task14-scan-doublons.py",
        "v1.3.1": "Résorption cas correct-work (Task 16) : PMs v2.6.0/v2.7.0 matérialisés méthode B1 ; CORPUS_ATTENDU 24→26 ; round-trip 26/26",
        "v1.4.0": "Task 23 — profil MINIMALE (§2bis) dérivé par task23-install-minimale.py (manifeste install-profile.json) ; COMPLET demeure défaut ; corpus/archive intacts ; ECO_SKILLS recalibré",
        "v1.5.0": "Directive « dernière version des PMs » — §2ter instantané explicite des PMs sources + socle indispensable",
        "v1.5.1": "Règle d'or n°4 (clone git local, jamais lecture distante) — §2ter rafraîchi gen-plan v3.21.0 ; SHARED v1.6.6",
        "v1.6.0": "Directive KO-L004 v1.1.0 — §2quater génération automatique du PM à toute montée (generer-pm-skill.py : substitutions verrouillées B1, garde R2, recalibrage croisé inclus, idempotent ×2)",
        "v1.6.5": "D009 (Task 9) — 4e famille refactor-guard : PM v1.7.0 au corpus (bootstrap) ; generer-pm-skill.py 3→4 familles ; §2ter/§2quater recalibrés",
        "v1.7.0": "Directive Task 9 — étape 6 refactor-guard au pipeline (10→11) ; périmètre COMPLET explicite (toutes entrées KB) ; fermeture MINIMALE +6 ; §A.3 +6 ; cascade SHARED v1.7.6/ULTRA/propagate/README/SYNC-CONTEXT/archive",
        "v1.7.1": "KO-L004 mécanique : clone-chat v2.0.0→v2.0.1 ; SHARED v1.7.7 (§6.1), §2ter, §A.3",
        "v1.7.2": "KO-L004 mécanique : 4 familles (gen-plan v3.23.2 · correct-work v2.8.0 · clone-chat v2.0.2 · refactor-guard v1.7.1) ; SHARED v1.7.8 (§6.1), §2ter, §A.3",
        "v1.8.0": "Directive Task 18 — MÉCANISME DUAL (§3.2 : installation directe défaut `eco_install_pipeline.py` / assemblage bootstrap) ; alias-eco au périmètre (§2bis/§4/§A.3) ; 4 PMs régénérés avec note §5 dual",
        "v1.8.3": "Cascade alias-eco v1.1.0→v1.2.0 (grammaire B --trigger + OPT-TRIO) ; §A.3 instantané recalibré (Task 25bis/25ter, GO propriétaire)",
        "v1.8.7": "KO-L004 gen-plan v3.28.0→v3.28.1 ; §2ter/§A.3 recalibrés (drift hérité v3.26.0 résorbé) ; SHARED v1.7.13 (leçon : NO-OP générateur sur corpus cohérent — complétion agent requise) ; contingences #token",
        "v1.9.0": "Task 49 — règle d'or n°8 codifiée (note §2, contrôle §3.5, §A.1 hors-périmètre) ; renommage `skills/PM skills/` → `skills/@PM-SKILLS/` (git mv 107 dossiers) ; générateur miroirs adapté ; CASCADE PRÉALABLE v1.8.16",
        "v1.9.11": "Task 76 (faille F5) — étiquette date §2ter rafraîchie ; cause racine : générateur rafraîchit désormais l'étiquette à chaque recalibrage",
        "v1.9.16": "Task 95 S4-2 — bloc CONTEXTE SYSTÈME de PM-INSTALL DÉRIVÉ du SHARED vivant (--refresh-ctx + recalibrage étendu ; extinction classe « §0 figé ») ; étiquette §A.3 rafraîchie",
        "v1.10.0": "GO-1 Task 107 — §3.2(c) ENTRÉE CANONIQUE bootstrap de session `bootstrap-ecosysteme.py` (orchestration R4 ; gains Task 105 : −83,3 % tours, −97,6 % octets) ; §2ter +1 ligne ; SHARED v1.7.40 ; ULTRA régénéré",
        "v1.10.7": "Task 12 — 5 correctifs C1-C5 : garde AMORÇABLE §3.2-d (shim → repli bootstrap, ECO_REPLI_ACTIF, ECO_SIMULER) ; sweep §0 au bootstrap (C2) ; préflight core.fileMode false (C3) ; pin descendant-tolérant (C4) ; SEEDS-FIRST §2bis (C5) ; socle += sweep-entetes-shared.py ; NOTE FLUX dépôt→bootstrap",
        "v1.10.8": "KO-L004 gen-plan v3.49.0 ; SHARED v1.7.47 (§6.1), §2ter, §A.3 ; frontière §3.2-c sweep-entetes-shared.py ↔ sync-context-block.py (Task 12, trace 1a21e38435b96641) ; alignement règle d'or n°9 ↔ É1-INSTALL (rétablissement GRADUÉ)",
        "v1.10.9": "KO-L004 clone-chat v2.0.2→v2.3.2 ; SHARED v1.7.48 (§6.1), §2ter, §A.3",
    }
    compactes = []
    for row in rows:
        m = re.match(r"^\| (v[\d.]+) \| (\d{4}-\d{2}-\d{2}) \| (.+) \|$", row)
        if not m:
            abandons.append(f"§7 ligne non conforme : {row[:60]}…")
            continue
        ver, dt, txt = m.groups()
        if ver in mains:
            compactes.append(f"| {ver} | {dt} | {mains[ver]} |")
        elif "génération mécanique du PM à toute montée de version" in txt:
            montees = re.findall(r"([\w-]+) v([\d.]+)→v([\d.]+)", txt)
            sh = re.search(r"SHARED (v[\d.]+)", txt)
            mont = " · ".join(f"{a} v{b}→v{c}" for a, b, c in montees) or txt[:80]
            compactes.append(f"| {ver} | {dt} | KO-L004 mécanique : {mont} ; SHARED {sh.group(1) if sh else '—'} (§6.1), §2ter, §A.3 |")
        else:
            abandons.append(f"§7 ligne sans condensé : {ver}")
    if not abandons:
        # Archive verbatim R4 de la table originale
        if not ARCHIVE.exists():
            ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
            ARCHIVE.write_text(
                "# Historique par skill — PM-INSTALL (PROMPT-MAITRE-INSTALL-ECOSYSTEME)\n\n"
                "> **Provenance (R4 byte-identité — P6 v1.10.9/v1.10.10, validation propriétaire P2-P8, 2026-12-05)** : table §7 ORIGINALE du PM vivant déplacée VERBATIM lors de la compaction §7 (cible PM-INSTALL < 40 Kio, proposition P6) — jamais rééditées ; le tableau du PM vivant est le résumé opérationnel, la présente archive est la référence intégrale. SHA-256 de la table d'origine : `" + sha_table + "`.\n\n" + "\n".join(lignes[debut:fin]) + "\n",
                encoding="utf-8",
            )
        lignes[debut:fin] = compactes + [
            "",
            "> **Historique intégral verbatim (pré-compaction P6)** : `skills/@historique/historiques-par-skill/install-ecosysteme.md` (R4 byte-identité, SHA table d'origine `" + sha_table[:16] + "…`) — le tableau ci-dessus est le résumé opérationnel vivant (1 ligne/version) ; les détails complets (traces, sessions, cascades) demeurent dans l'archive et le worklog.",
        ]

# ── 13. Révision documentaire + §A : condensés ───────────────────────────────
remplacer_ligne(
    "Révision documentaire 2026-10-11 (Task 16",
    "Révision documentaire 2026-10-11 (Task 16) : §2ter — PMs historiques archivés en `skills/@historique/prompts-maitres/` (déduplication directive propriétaire ; byte-identité SHA-256 ; historique par skill : `historiques-par-skill/`) ; instantané §2ter inchangé — dérivation KO-L003 et garde R2 demeurent la mécanique de référence.",
)
remplacer_ligne(
    "26 fichiers répartis sur 4 zones",
    "26 fichiers répartis sur 4 zones (sommaire d'époque v1.0.0 conservé tel que documenté) — zones attestées par les référents : corpus `@mon-ecosysteme/`, formes `skills/<skill>/`, registre KB, outillage `scripts/`.",
)
remplacer_ligne(
    "Règle de version (recalibrage v1.1.0, anti-drift)",
    "Règle de version (v1.1.0, anti-drift) : la version de chaque entrée est celle du PM le plus récent du corpus au moment de l'installation (dérivation dynamique — KO-L003) ; les versions figées d'époque ci-dessous sont des instantanés historiques.",
)
remplacer_ligne(
    "Catégorie (attestée) : ecosystem",
    "Catégorie (attestée) : ecosystem — les 4 dernières matérialisations sont les skills des disciplines d'exécution (socle SHARED §7) : forme installée `<discipline>/` (SKILL.md + evals, déclenchement automatique) ; matérialisations agent `_disciplines/` retirées, SHA prouvés ; « Utilisé par » : gen-plan (couche disciplines), sessions d'ingénierie ; matérialisées 2026-09-07.",
)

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
