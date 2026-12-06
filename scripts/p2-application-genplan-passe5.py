#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P2 passe 5 — resserrage final (B1 verrouillé). 0 OK · 2 ABANDON · 1 dépassement."""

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


remplacer_ligne(
    "- **v3.50.0 (2026-12-05, web-543e5547",
    """- **v3.50.0 (2026-12-05, web-543e5547 — validation propriétaire P2-P8 : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) »)** : **P2** SKILL.md < 30 Kio (entrée v3.49.0 migrée R4 `references/journal-versions.md` ; §1.16/§1.18/frontmatter condensés ; fusions R6 §1.2-§5 — 0 section supprimée ; table §1.2bis déplacée R1/R4 `references/protocoles-detailles.md` §hooks-patterns ; `used_at` retiré des dépendances — usage §3 + KB) ; **P3** `--check --quiet` (rc + verdict ~30 tokens) ; **P4** by-pass « déjà-normalisé » (grammaire §A → phases C-D by-passées) ; **P5** contingences grille-token (reprise garde rc=0 : 300-800 / réinstallation dirigée : ≈ 50 000) ; **P6** PM-INSTALL v1.11.0 < 40 Kio (doublons §0/§1 fusionnés, fast-path P1, lignage → §7, CORPUS_ATTENDU recalibré KO-L003) ; **P7** marqueur `verdict-installation.json` (certification écrit, garde `--marqueur` lit — preuve = certification ×2) ; **P8** normative SHARED §1.2/§3.2 + PM-INSTALL + §1.16 (installation via garde, jamais de pipeline direct sans rc≠0). MINOR (additions + R6 — déclencheurs §A inchangés). Cascade KO-L004 : PM v3.50.0 généré mécaniquement + KB + PM v3.49.0 archivé @historique + ECO_SKILLS recalibré + ULTRA régénéré + sweep §0 + archive rescellée + certification ×2.""",
)
remplacer_ligne(
    "- **v3.49.0 (résumé — entrée intégrale migrée R4",
    "- **v3.49.0 (résumé — intégrale migrée R4 : `references/journal-versions.md`)** : É1-INSTALL garde à TOUTE invocation + point d'entrée AMORÇABLE + réinstallation INDISPENSABLES ADAPTÉS (fermeture MINIMALE, INSTALLE-POUR-PLAN) + SEEDS-FIRST ; hook É5-DISCIPLINES (orchestration-disciplines v1.0.0) ; MINOR additions pures.",
)
remplacer_ligne(
    "- **É1-INSTALL — garde avec PRÉEMPTION**",
    """- **É1-INSTALL — garde avec PRÉEMPTION** : AVANT E1 : `ensure-installed.py --check` (shim racine → repli bootstrap si `skills/gen-plan/` absent, PM-INSTALL §3.2-d). rc=0 → no-op ; rc≠0 → suspension + réinstallation des éléments INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE + skills routés É5-ROUTAGE, verdict INSTALLE-POUR-PLAN ; SEEDS-FIRST §2bis) ; **v3.49.0** : garde à TOUTE invocation ; **v3.50.0** : `--quiet` (rc + verdict, ~30 tokens) et `--marqueur` (« à jour ? » en une lecture quand les SHAs concordent — raccourci, preuve = certification ×2). **P8 (v3.50.0)** : toute demande d'installation passe par la garde — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0. Idempotente ; SKILL.md d'entrées KB manquants → AUTO-RÉPARÉS depuis le miroir (INSTALLE-REPARÉ) ; voie COMPLÈTE n°9 réservée à l'écosystème ABSENT/ENDOMMAGÉ (R4 — intégral : `references/protocoles-detailles.md`).""",
)
remplacer_ligne(
    "**Couche d'organisation transverse (v3.25.0",
    """**Couche d'organisation transverse (v3.25.0, tous modes — portes de confirmation EXCLUSIVES au mode step-ok, v3.45.0 : step et NULL n'en demandent JAMAIS)** : **groupe `G<k>`** (correct-work(groupe)) → **sous-groupes `SG<k>.<j>`** (lot 2-5 tâches) → **tâches `T<k>.<j>.<i>`** (tag #token) ; statuts dérivés du disque (KO-L003) : `[À FAIRE]`/`[EN COURS]`/`[TERMINÉ]`/`[BLOQUÉ]`/`[REPORTÉ]`, compteurs n/m ; cadence : fenêtre native au début, PLAN-AFFICHE + tableau à l'ouverture de groupe, mise à jour à chaque fin de groupe, tableau final + verdict à la clôture ; couche de LECTURE orthogonale, Graph Diamond dès preuve d'indépendance, groupes plats normalisés à l'ouverture (R6/R2).""",
)
remplacer_ligne(
    "- **É1-PROMPT-GATEWAY — pré-traitement de la demande",
    """- **É1-PROMPT-GATEWAY — pré-traitement de la demande (v3.46.0)** : après É1-INSTALL et AVANT E1 : si le prompt n'a pas déjà été normalisé par le PROMPT-GATEWAY de agent-prompt-engineering (v1.2.0), l'agent l'invoque pour réécrire la demande ; la version normalisée alimente E1 et l'answer key. **By-pass « déjà-normalisé » (v3.50.0)** : un prompt conforme à la grammaire §A (`gen-plan (<mode>) : "{…}"`) passe direct, journalisé « déjà-normalisé » (phases C-D by-passées) ; les demandes courtes/simples passent également direct (passage journalisé).""",
)
remplacer_ligne(
    "- **É5-ROUTAGE — décision mécanique de routage",
    """- **É5-ROUTAGE — décision mécanique de routage (v3.47.0, Task 114)** : à E5 et E7, exécuter `routage-skills-agents.py --tache "<demande normalisée>" --format json` : lecture des frontmatters INSTALLÉS (source unique R4, zéro lag KO-L004) → recommandation (skills scorés + verdict complexité 5 critères) ; skills → E5 (croisement KB + poids-chargement) ; AGENTS seulement si COMPLEXE (>= 2/5 — porte §1.17) ; sortie download/routage-dernier.json ; idempotent, < 1 s.""",
)
remplacer_ligne(
    "**9 hooks normatifs** (intégral :",
    """**9 hooks normatifs** (intégral : `references/protocoles-detailles.md` §hooks-patterns) : **Answer key obligatoire** (E1 — décisions `D0NN`) · **Arbitre answer-key-checker** (E7/E8 — PASS requis S1/S2) · **E7-DISP** (affichage obligatoire — garde P1-P5) · **Graph Diamond** (E9-E14 — parallélisation par défaut) · **Sondage borné** (inspection bornée) · **Observer** (E15) · **E5-POIDS** (lecture ciblée dès 30 Kio) · **R2-CACHE** (verdict figé jamais une preuve) · **É5-DISCIPLINES** (v3.49.0).""",
)
remplacer_ligne(
    "- **Contingences (preuves : `references/grille-token.md`)**",
    """- **Contingences (preuves : `references/grille-token.md`)** : **profil frais local ×3-4** (v3.28.1) ; **appels API en masse ×2-3** (429/backoff, v3.28.1) ; **récupération externe bloquée ×3-4** (WAF/SPA, v3.28.2) ; **reprise de session (garde rc=0) : 300-800 #token** et **réinstallation dirigée : ≈ 50 000 #token** (v3.50.0 — jamais de réinstallation planifiée sans verdict rc≠0, P8) ; **É5-ROUTAGE** : ~300 #token par plan (R4 + poids sous le seuil CRITIQUE).""",
)
remplacer_ligne(
    "**M1 Planification** : E1 analyse de la demande",
    """**M1 Planification** : E1 analyse de la demande · E2 inventaire des ressources · E3 classification Type 1-4 · E4 estimation #token · E5 sélection des skills · E6 profilage ressource · E7 création du plan · E8 validation du plan. **M2 Exécution** : E9 lancement · E14 finalisation. **M2/M3** : E10 suivi d'étape. **M3 Surveillance** : E11 checkpoint · E12 détection d'écart. **M4 Adaptation** : E13 ajustement. **M1/M4** : E15 bilan et auto-calibration.""",
)
remplacer_ligne(
    "La délégation à un agent (contexte plein",
    """La délégation à un agent (contexte plein — coût élevé) est JUSTIFIÉE uniquement en cas COMPLEXE : verdict >= 2/5 critères du script de routage (multi_livrables, multi_domaines >= 3 skills, horizon_long, parallele, integration_externe). En dessous : skills directs, aucun agent (motif journalisé — portegardes_agents). **Matrice DYNAMIQUE** (objectifs .agent lus à l'exécution — R4) : verdict COMPLEXE = PORTE, score = MOTEUR, décision finale E5/E7 avec poids-chargement ; recommandation par `routage-skills-agents.py` (sous-tâches multi-phases d'un cas complexe).""",
)
remplacer_ligne(
    "- **Journal obligatoire**",
    "- **Journal obligatoire** : chaque FAIL journalisé append-only dans `journal-fails.md` (8 champs : découverte → correctif → horodatage de correction) ; entrée FERMÉE à la correction ; une étape ne se ferme que si TOUTES ses entrées sont fermées ; jamais écrasé ni élagué (R4/R5).",
)
remplacer_bloc(
    "├── references/",
    "└── evals/",
    """├── references/                       # 15 fichiers — intégraux à la demande (R1) :
│   # etapes-detaillees · grille-token · classification-types · profils-ressource · guide-selection-agent-skill ·
│   # prompt-engineering-kit · patterns-avances-qwen · answer-key-b12/template · graph-diamond-pattern ·
│   # observation-patterns · regles-or · disciplines-mobilisation · protocoles-detailles · journal-versions
└── evals/""",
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
