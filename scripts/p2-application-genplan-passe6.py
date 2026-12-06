#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P2 passe 6 — micro-condensations finales (B1 verrouillé). 0 OK · 2 ABANDON · 1 dépassement."""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import sys
from pathlib import Path

SKILL = Path("/home/z/my-project/skills/gen-plan/SKILL.md")
texte = SKILL.read_text(encoding="utf-8")
lignes = texte.split("\n")
abandons = []
taille_avant = len(texte.encode("utf-8"))


def remplacer_ligne(prefixe, nouveau, attendu=1):
    idx = [i for i, l in enumerate(lignes) if l.startswith(prefixe)]
    if len(idx) != attendu:
        abandons.append(f"ligne « {prefixe[:60]}… » : {len(idx)} occ., attendu {attendu}")
        return
    lignes[idx[0]] = nouveau


def remplacer_bloc(prefixe_debut, prefixe_fin, nouveau):
    i_d = [i for i, l in enumerate(lignes) if l.startswith(prefixe_debut)]
    i_f = [i for i, l in enumerate(lignes) if l.startswith(prefixe_fin)]
    if len(i_d) != 1 or len(i_f) != 1 or i_d[0] > i_f[0]:
        abandons.append(f"bloc « {prefixe_debut[:50]}… » → « {prefixe_fin[:50]}… »")
        return
    lignes[i_d[0]:i_f[0] + 1] = nouveau.split("\n")


# §A glossaire : définitions verbatim, provenance resserrée
remplacer_ligne(
    "> **Glossaire alias-eco inline (v3.37.0",
    "> **Glossaire alias-eco inline (v3.37.0 — directive propriétaire 2026-11-07 : lecture auto-contenue)** : **`$FACON` = « de façon cohérente, optimisée et fonctionnelle »** (adverbe modal : la manière d'exécuter) · **`$FACON2` = « (cohérent, optimisé et fonctionnel) »** (qualificatif : la propriété du livrable). Source : registre `@historique/@Alias/aliases.json` — le glossaire fait foi pour la lecture du skill, le registre pour l'expansion des messages ; recalibrage KO-L004 à chaque montée de version.",
)
# frontmatter : clause P2-P8 resserrée
remplacer_ligne(
    "  É5-DISCIPLINES (v3.49.0), P2-P8 économie tokens (v3.50.0) — lignage",
    "  É5-DISCIPLINES (v3.49.0), P2-P8 (v3.50.0) — lignage : references/journal-versions.md.",
)
# §1.2bis : fusion des 2 paragraphes hooks
remplacer_bloc(
    "**Hook E1-RES** : 4 vérifications",
    "**Hook E7-DISP** : plan écrit + answer key",
    """**Hook E1-RES** : 4 vérifications AVANT analyse (lecture B-11 · collecte G-RES · fraîcheur du plan · garde post-coupure n°9) ; reprise v3.27.0 : worklog + fraîcheur + E13 + E8 + R5 + affichage — état « en vol » dérivé du DISQUE (RC3).
**Hook E7-DISP** : plan écrit + answer key + verdict E8 (horodatages couplés) + worklog R5 `PLAN-AFFICHE` + bloc au chat — garde bloquante, REJOUABLE ; fenêtre native (v3.39.0) mise à jour à chaque fin d'étape ; intégral : `references/protocoles-detailles.md` (point 6).""",
)
# KO-L011 resserré
remplacer_ligne(
    "- **KO-L011 — Assainissement SSE",
    "- **KO-L011 — Assainissement SSE avant JSON.parse** (v3.43.0) : `SyntaxError` + `data:` (trame SSE soumise à JSON.parse) → jamais de re-jeu à l'identique (erreur déterministe) ; assainir AVANT parse — `scripts/adaptation-json-sse.py` (strip préfixes `data:`/`event:`/`id:`/`retry:`, filtre `[DONE]`, parse par payload, rc 0/2) ; échec persistant → voie non-streaming (max 2 rounds — SHARED §4.4) ; journalisée worklog.",
)
# §1.6 mobilisation resserrée
remplacer_ligne(
    "- **Mobilisation** : tables intégrales",
    "- **Mobilisation** : tables intégrales `references/disciplines-mobilisation.md` ; socle commun à tout déclencheur §A ; hook continu E9-E14 : G-RES aux checkpoints E11 (PRESSION → ECO, CRITIQUE → série/PAUSE) ; **Orchestration (v3.49.0)** : décision + protocole d'évolution (E13 règle d'or n°3 + re-injection MÉCANIQUE des résultats vérifiés aux checkpoints E11/frontières — scan disque KO-L003) portées par `orchestration-disciplines` — tables = source unique R4.",
)
# §1.18 en-tête resserré
remplacer_ligne(
    "### §1.18 Règle FAIL-CLOSE",
    "### §1.18 Règle FAIL-CLOSE — correction obligatoire des FAILS à la fermeture d'étape (v3.48.0 — créée v3.41.0, directive propriétaire trace 1a1bb8a4a78f2bfd, citation verbatim archivée @historique/worklog)",
)
# §1.18 portée resserrée
remplacer_ligne(
    "- **Portée** : tous verdicts FAIL",
    "- **Portée** : tous verdicts FAIL d'arbitres mécaniques et contrôles manuels équivalents ; sous-tâches incluses (FAIL remonté sous le Task ID parent).",
)
# §2.2 scripts tree : 2 lignes
remplacer_bloc(
    "├── scripts/",
    "├── references/",
    """├── scripts/
│   ├── ensure-installed.py           # É1-INSTALL — garde/préemption + réinjection plateforme
│   ├── routage-skills-agents.py      # É5-ROUTAGE — décision skills + agents
│   └── check_plan_protocol.py        # Arbitre E7-DISP — P1-P5
├── references/""",
)
# §4 plages resserrées
remplacer_ligne(
    "- **Plages** : planification E1-E2",
    "- **Plages** : planification 800-1500 · exécution simple 2000-5000 · complexe 10000-20000 #token ; coefficients 0.8x → 1.5x (ECO 0.7x, VIEUX PC 0.5x).",
)
# §5.2+§5.3 fusionnés
remplacer_bloc(
    "### §5.2 Python uniquement (N3)",
    "### §5.4 Hook correct-work par phase ET par étape",
    """### §5.2 Python uniquement (N3) · §5.3 Tagging #token (N1)

Tous les scripts générés en Python — aucun script shell, portabilité cross-platform ; chaque étape et chaque skill reçoit un tag `#token` (grille auto-calibrée à E15).

### §5.4 Hook correct-work par phase ET par étape""",
)
# §5.4 resserré
remplacer_ligne(
    "**Hook phase + étape (mode NULL, granularité étape v3.44.0)**",
    "**Hook phase + étape (mode NULL, granularité étape v3.44.0)** : PHASE terminée → `correct-work(livrables, mode=CIBLE)` avant la suivante (PASS → suivante ; RÉSERVES → worklog, exécution continue ; FAIL → pause, correction, re-vérification) ; ÉTAPE terminée → même contrôle avant la suivante — statut `verified` de l'answer key subordonné au verdict CIBLE (KO-L003). Le hook E8 reste la vérification finale.",
)
# §2.4 signaux resserrés
remplacer_ligne(
    "**Signaux de pression** (E2)",
    "**Signaux de pression** (E2) : disque < 5 Go (critique < 3) · 2+ timeouts (critique 4+) · budget > 80 % (critique > 95) — 1 signal → ECO, 2+ ou 1 critique → VIEUX PC. **Filtrage** : NORMAL aucun · ECO > 8000 · VIEUX PC > 5000.",
)
# É1-INSTALL : resserrage léger
remplacer_ligne(
    "- **É1-INSTALL — garde avec PRÉEMPTION**",
    "- **É1-INSTALL — garde avec PRÉEMPTION** : AVANT E1 : `ensure-installed.py --check` (shim racine → repli bootstrap si `skills/gen-plan/` absent, PM-INSTALL §3.2-d). rc=0 → no-op ; rc≠0 → suspension + réinstallation INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE + skills routés É5-ROUTAGE, verdict INSTALLE-POUR-PLAN ; SEEDS-FIRST §2bis) ; **v3.49.0** : garde à TOUTE invocation ; **v3.50.0** : `--quiet` (rc + verdict, ~30 tokens) et `--marqueur` (« à jour ? » en une lecture quand les SHAs concordent — raccourci, preuve = certification ×2). **P8 (v3.50.0)** : toute demande d'installation passe par la garde — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0. Idempotente ; SKILL.md d'entrées KB manquants → AUTO-RÉPARÉS depuis le miroir (INSTALLE-REPARÉ) ; voie COMPLÈTE n°9 réservée à l'écosystème ABSENT/ENDOMMAGÉ (R4 — intégral : `references/protocoles-detailles.md`).",
)
# §5.6 entrée v3.50.0 : clause P2 resserrée
remplacer_ligne(
    "- **v3.50.0 (2026-12-05, web-543e5547",
    "- **v3.50.0 (2026-12-05, web-543e5547 — validation propriétaire P2-P8 : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) »)** : **P2** SKILL.md < 30 Kio (entrée v3.49.0 migrée R4 `references/journal-versions.md` ; §1.16/§1.18/frontmatter condensés ; fusions R6 §1.2-§5 — 0 section supprimée ; table §1.2bis déplacée R1/R4 `references/protocoles-detailles.md` §hooks-patterns ; `used_at` retiré — usage §3 + KB) ; **P3** `--check --quiet` (rc + verdict ~30 tokens) ; **P4** by-pass « déjà-normalisé » (grammaire §A → C-D by-passées) ; **P5** contingences grille-token (reprise 300-800 / réinstallation ≈ 50 000) ; **P6** PM-INSTALL v1.11.0 < 40 Kio (doublons §0/§1 fusionnés, fast-path P1, lignage → §7, CORPUS_ATTENDU recalibré KO-L003) ; **P7** marqueur `verdict-installation.json` (certification écrit, garde `--marqueur` lit — preuve = certification ×2) ; **P8** normative SHARED §1.2/§3.2 + PM-INSTALL + §1.16 (installation via garde, jamais de pipeline direct sans rc≠0). MINOR (additions + R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement + KB + PM v3.49.0 archivé @historique + ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2.",
)

if abandons:
    print("ABANDON SANS ÉCRITURE — substitutions verrouillées violées :")
    for a in abandons:
        print("  -", a)
    sys.exit(2)

nouveau_texte = "\n".join(lignes)
SKILL.write_text(nouveau_texte, encoding="utf-8")
taille_apres = len(nouveau_texte.encode("utf-8"))
titres = [l for l in nouveau_texte.split("\n") if l.startswith("## ")]
print(f"SKILL.md : {taille_avant} → {taille_apres} octets (limite 30 720)")
print(f"sections ## conservées : {len(titres)}")
sys.exit(0 if taille_apres <= 30720 else 1)
