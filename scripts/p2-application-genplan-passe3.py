#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
P2 passe 3 — condensations finales SKILL.md gen-plan (méthode B1 verrouillée).
R4 : suppression du champ `used_at` des dépendances (usage déjà porté par §3 + KB —
une information une source). Codes retour : 0 OK · 2 ABANDON · 1 dépassement.
"""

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


# ── A. Dependencies : suppression des used_at (usage porté par §3 + KB — R4) ──
n_used = sum(1 for l in lignes if l.startswith("    used_at:"))
if n_used != 7:
    abandons.append(f"used_at : {n_used} occ., attendu 7")
else:
    lignes = [l for l in lignes if not l.startswith("    used_at:")]

# ── B. Description frontmatter : condensé final ───────────────────────────────
remplacer_ligne(
    "description: >",
    """description: >
  Skill de planification de tâches pour assistant IA — 4 modes (M1-M4), 15 étapes (E1-E15),
  classification Type 1-4, tagging #token, scripts Python uniquement (N3), progressive
  disclosure R1, glossaire alias-eco inline $FACON/$FACON2 (§A), déclencheurs verbatim
  « intègre dans le plan d'actions » (E13) et « met à jour » (re-génération), mode step
  SANS AUCUNE validation du propriétaire (seul step-ok en demande), correct-work(CIBLE)
  par étape terminée (v3.44.0), règle FAIL-CLOSE §1.18 (v3.48.0), garde É1-INSTALL à
  TOUTE invocation (v3.49.0 — fermeture MINIMALE, INSTALLE-POUR-PLAN), É1-PROMPT-GATEWAY
  by-pass « déjà-normalisé » (v3.50.0), É5-ROUTAGE + porte agents COMPLEXE >= 2/5 (§1.17),
  É5-DISCIPLINES (v3.49.0), P2-P8 économie tokens (v3.50.0) — lignage : references/journal-versions.md.""",
)

# ── C. §1.2bis résumé : resserré ──────────────────────────────────────────────
remplacer_ligne(
    "**9 hooks normatifs** (mécanique détaillée + arbitres :",
    "**9 hooks normatifs** (intégral : `references/protocoles-detailles.md` §hooks-patterns) : **Answer key obligatoire** (E1 — décisions `D0NN` criterion/verification) · **Arbitre answer-key-checker** (E7/E8 — PASS requis pour S1/S2) · **E7-DISP** (affichage obligatoire — garde P1-P5) · **Graph Diamond** (E9-E14 — parallélisation par défaut sur preuve d'indépendance) · **Sondage borné** (inspection transverse bornée) · **Observer** (E15 — knowledge-observer M1-M2) · **E5-POIDS** (poids-chargement — lecture ciblée dès 30 Kio) · **R2-CACHE** (un verdict figé n'est JAMAIS une preuve) · **É5-DISCIPLINES** (orchestration des disciplines, v3.49.0).",
)
remplacer_ligne(
    "**Hook E1-RES — ouverture de session** : 4 vérifications",
    "**Hook E1-RES** : 4 vérifications AVANT analyse (lecture B-11 · collecte G-RES · fraîcheur du plan · garde post-coupure n°9) ; reprise v3.27.0 : worklog + fraîcheur + E13 + E8 + R5 + affichage — état « en vol » dérivé du DISQUE (RC3).",
)

# ── D. É1-INSTALL : clause n°9 raccourcie (détail regles-or.md) ───────────────
remplacer_ligne(
    "- **É1-INSTALL — garde avec PRÉEMPTION**",
    "- **É1-INSTALL — garde avec PRÉEMPTION** : à l'ouverture de session, AVANT E1 : `ensure-installed.py --check` (shim racine → repli bootstrap si `skills/gen-plan/` absent, PM-INSTALL §3.2-d). rc=0 → no-op ; rc≠0 → suspension + réinstallation des éléments INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE + skills routés É5-ROUTAGE, verdict INSTALLE-POUR-PLAN ; SEEDS-FIRST §2bis) ; **v3.49.0** : garde à TOUTE invocation ; **v3.50.0** : `--quiet` (rc + verdict, ~30 tokens) et `--marqueur` (réponse « à jour ? » en une lecture quand les SHAs concordent — raccourci, preuve = certification ×2, frontière R2-CACHE). **P8 (v3.50.0)** : toute demande d'installation passe par la garde É1-INSTALL — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0. Idempotente ; SKILL.md d'entrées KB manquants → AUTO-RÉPARÉS depuis le miroir (INSTALLE-REPARÉ) ; voie COMPLÈTE règle d'or n°9 réservée à l'écosystème ABSENT/ENDOMMAGÉ (n°9 = règle SOURCE, É1-INSTALL = implémentation — R4, intégral : `references/protocoles-detailles.md` + `references/regles-or.md`).",
)

# ── E. É1-PROMPT-GATEWAY / É5-ROUTAGE / Routage (E5) : léger ──────────────────
remplacer_ligne(
    "- **É1-PROMPT-GATEWAY — pré-traitement de la demande",
    "- **É1-PROMPT-GATEWAY — pré-traitement de la demande (v3.46.0)** : après É1-INSTALL et AVANT E1 : si le prompt n'a pas déjà été normalisé par le PROMPT-GATEWAY de agent-prompt-engineering (v1.2.0 — phases A-B systématiques, C-D conditionnelles au verdict COMPLEXE >= 2/5), l'agent l'invoque pour réécrire la demande ; la version normalisée alimente E1 et l'answer key. **By-pass « déjà-normalisé » (v3.50.0)** : un prompt conforme à la grammaire §A (`gen-plan (<mode>) : \"{…}\"`) passe direct, journalisé « déjà-normalisé » (phases C-D by-passées — même mécanisme que le passage court/simple).",
)
remplacer_ligne(
    "- **Routage (E5)** : skills-inventory en PRIORITÉ",
    "- **Routage (E5)** : skills-inventory en PRIORITÉ (`generate_skills_md.py --json`/`--search`, comparaison KB) ; skill-finder-cn en FALLBACK — contrôle `audit-provenance` AVANT adoption ; bascule unidirectionnelle.",
)

# ── F. §1.18 : boucle condensée ───────────────────────────────────────────────
remplacer_ligne(
    "- **Boucle de correction**",
    "- **Boucle de correction** : FAIL → JOURNALISER → corriger → RE-VÉRIFIER par l'arbitre producteur (KO-L003 — jamais ajuster la réalité) → JOURNALISER la correction → fermer ; 2 échecs consécutifs → `[BLOQUÉ]` + diagnostic worklog.",
)

# ── G. §1.6 : mobilisation resserrée ─────────────────────────────────────────
remplacer_ligne(
    "- **Mobilisation** : tables intégrales",
    "- **Mobilisation** : tables intégrales `references/disciplines-mobilisation.md` ; socle commun à tout déclencheur §A ; hook continu E9-E14 : G-RES aux checkpoints E11 (PRESSION → ECO, CRITIQUE → série/PAUSE) ; **Orchestration (v3.49.0)** : décision + protocole d'évolution (E13 règle d'or n°3 + re-injection MÉCANIQUE des résultats vérifiés aux checkpoints E11/frontières de groupes — scan disque KO-L003) portées par `orchestration-disciplines` — tables = source unique R4.",
)

# ── H. §2.2 commentaires references : 4 lignes ────────────────────────────────
remplacer_bloc(
    "├── references/",
    "└── evals/",
    """├── references/                       # 15 fichiers — intégraux à la demande (R1) :
│   # etapes-detaillees · grille-token · classification-types · profils-ressource ·
│   # guide-selection-agent-skill · prompt-engineering-kit · patterns-avances-qwen ·
│   # answer-key-b12/template · graph-diamond-pattern · observation-patterns · regles-or ·
│   # disciplines-mobilisation · protocoles-detailles · journal-versions (§5.6)
└── evals/""",
)

# ── I. §2.4 : signaux + filtrage fusionnés ────────────────────────────────────
remplacer_bloc(
    "**Signaux de pression** (détectés à E2)",
    "> Détail complet : `references/profils-ressource.md`",
    """**Signaux de pression** (E2) : disque < 5 Go (critique < 3 Go) · 2+ timeouts (critique 4+) · budget > 80 % (critique > 95 %) — 1 signal → ECO, 2+ ou 1 critique → VIEUX PC. **Filtrage #token** : NORMAL aucun · ECO exclut > 8000 · VIEUX PC exclut > 5000.

> Détail complet : `references/profils-ressource.md`""",
)

# ── J. §3 : table ultra-compacte (source unique = dependencies + KB) ──────────
remplacer_bloc(
    "| Avec | Nature (détails : frontmatter `dependencies` + registre KB — source unique R4) |",
    "| orchestration-disciplines | Hook É5-DISCIPLINES (v3.49.0) + protocole d'évolution — >= v1.0.0 |",
    """| Avec | Nature (source unique : frontmatter `dependencies` + registre KB — R4) |
|------|--------|
| correct-work | E1 + hook E8 + contrôle par phase + CIBLE par étape (v3.44.0) |
| clone-chat | E4/E15, optionnel |
| skills-inventory | Routage prioritaire découverte (§1.16) + E5 |
| skill-finder-cn | Fallback découverte (§1.16) — audit-provenance obligatoire |
| prompt-engineering | Délégation (§1.6) |
| agent-prompt-engineering | É1-PROMPT-GATEWAY (§1.16) + délégation |
| agents écosystème (.agent) | Délégation porte-gardée (§1.17) — matrice dynamique R4 |
| context/loop/graph/harness-engineering | Mobilisation (§1.6) — automatique (SHARED §7) |
| spec-driven/memory/fleet-engineering | Détention orchestrée (SHARED §7, registre §8) |
| refactoring-engineering · refactoring-test · refactor-guard | n°55 exécutant/outil/garde-fous (SHARED §7) |
| agent-engineering | Mobilisation n°56 (SHARED §7) |
| knowledge-observer | E15 (M1-M2) — M3-M4 exigent verdict correct-work |
| resource-monitor | E1-RES + E6 + continu E9-E14 |
| answer-key | Arbitrage E7/E8 — answer-key-checker.py (16 checks) |
| knowledge.md | Enrichissement E15 |
| orchestration-disciplines | É5-DISCIPLINES + protocole d'évolution (v3.49.0) |""",
)

# ── K. §5.5 : resserré ────────────────────────────────────────────────────────
remplacer_ligne(
    "**Couche d'organisation transverse (v3.25.0",
    "**Couche d'organisation transverse (v3.25.0, tous modes — portes de confirmation EXCLUSIVES au mode step-ok, v3.45.0 : step et NULL n'en demandent JAMAIS)** : **groupe `G<k>`** (correct-work(groupe)) → **sous-groupes `SG<k>.<j>`** (lot 2-5 tâches) → **tâches `T<k>.<j>.<i>`** (tag #token) ; statuts dérivés du disque (KO-L003) : `[À FAIRE]`/`[EN COURS]`/`[TERMINÉ]`/`[BLOQUÉ]`/`[REPORTÉ]`, compteurs n/m ; cadence : fenêtre native au début, PLAN-AFFICHE d'évolution + tableau à l'ouverture de groupe, fenêtre mise à jour à chaque fin de groupe, tableau final + verdict à la clôture ; couche de LECTURE orthogonale, Graph Diamond dès preuve d'indépendance, groupes plats normalisés à l'ouverture (R6/R2). Intégral : `references/protocoles-detailles.md` §5.5.",
)

# ── L. §5.6 : entrée v3.50.0 resserrée ────────────────────────────────────────
remplacer_bloc(
    "- **v3.50.0 (2026-12-05, web-543e5547",
    "- **v3.49.0 (résumé — entrée intégrale migrée R4",
    """- **v3.50.0 (2026-12-05, web-543e5547 — validation propriétaire P2-P8 : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) »)** : **P2** SKILL.md < 30 Kio (§2.2 respectée — entrée v3.49.0 migrée R4 byte-identité `references/journal-versions.md` ; §1.16/§1.18/frontmatter condensés ; fusions R6 complémentaires §1.2-§5 — 0 section supprimée ; table §1.2bis déplacée R1/R4 byte-identité `references/protocoles-detailles.md` §hooks-patterns ; champ `used_at` des dépendances retiré — usage porté par §3 + KB, R4) ; **P3** `--check --quiet` (rc + verdict ~30 tokens) ; **P4** É1-PROMPT-GATEWAY by-pass « déjà-normalisé » (grammaire §A → phases C-D by-passées) ; **P5** contingences grille-token explicites (reprise garde rc=0 : 300-800 / réinstallation dirigée : ≈ 50 000) ; **P6** PM-INSTALL v1.11.0 < 40 Kio (doublons §0/§1 fusionnés, fast-path P1 en tête, lignage → §7, CORPUS_ATTENDU recalibré KO-L003) ; **P7** marqueur `scripts/verdict-installation.json` (écrit par la certification, lu par la garde `--marqueur` — raccourci, preuve = certification ×2) ; **P8** normative SHARED §1.2/§3.2 + PM-INSTALL + §1.16 (toute installation via la garde, jamais de pipeline direct sans rc≠0). MINOR (additions + refactoring documentaire R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement + KB + PM v3.49.0 archivé @historique + pin ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2.
- **v3.49.0 (résumé — entrée intégrale migrée R4""",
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
