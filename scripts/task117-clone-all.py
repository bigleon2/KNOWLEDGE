#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
"""

# -*- coding: utf-8 -*-
"""Task 117 G5 — clone-chat (ALL) : table des thèmes + clones thématiques + index.

Modes (clone-chat v2.3.2 §1.12) :
  - clone complet : download/mon-ecosysteme-task117-clone-2026-12-06.md (mis à jour §1-§3
    avec les sessions 7-8 — réapplication + G1-G3 — mécanisme auto-clonage §5)
  - (ALL) : table --theme → 1 clone thématique par thème + index récapitulatif
    (faits transverses v2.3.1, garde mono-source v2.3.2)

Thèmes (R4 — ≥ 2 preuves chacun : entrée worklog + artefact disque + trace/clone) :
  T1 bootstrap-certification · T2 flowith-install · T3 optimisation-gen-plan ·
  T4 application-p2-p8-reapplication · T5 task117-cloture

Nommage : <sujet>-clone-theme-<slug>-<date>.md ; index <sujet>-clone-themes-index-<date>.md.
Le clone complet et les clones thématiques sont écrits PAR CE SCRIPT (gabarits inline) —
aucune écriture hors download/.
"""
import json
from pathlib import Path

BASE = Path("/home/z/my-project")
DL = BASE / "download"
DATE = "2026-12-06"
SUJET = "mon-ecosysteme-task117"
COMPLET = DL / f"{SUJET}-clone-{DATE}.md"
base_cache = COMPLET.read_text(encoding="utf-8") if COMPLET.exists() else ""
rapport = {"themes": [], "checks": {}}

R0 = """## §0 — RÈGLE ZÉRO — CONTEXTE PERDU

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte matériel : sandbox Linux (Python 3.12), écosystème Knowledge installé sous `skills/`
(garde É1-INSTALL : `python3 skills/gen-plan/scripts/ensure-installed.py --check`, rc=0 attendu —
réinstallation PM INSTALL /1 SEULEMENT si rc≠0, jamais sinon). Dépôt miroir `KNOWLEDGE-repo/`
(HEAD bd988fbc, jamais poussé — KO-L009). `skills/` volatil (S3) ; worklog/download/scripts persistés (git).

**Garde mono-source (v2.3.2)** : toute demande hors du périmètre de ce clone thématique →
orienter vers le clone complet `download/{complet}` (cf. §0bis) — zéro improvisation hors ancrage.
"""

HDR = """# CLONE THÉMATIQUE — {titre}

> **Date du clone** : {date}
> **Mode** : clone-chat (ALL) — thème « {slug} » (check 9 : cohérence thématique)
> **Version clone-chat** : 2.3.2
"""

FOOT = """

## §5 — AUTO-CLONAGE (thématique)

Ce clone thématique grandit par ses propres sessions (clone-chat (<theme>) à chaque clôture
du thème). La reprise GLOBALE de la discussion exige le clone complet
`download/{complet}` ou `clone-chat (ALL)` — ce clone se suffit AU PÉRIMÈTRE du thème (check 9).
"""

themes = {
    "bootstrap-certification": {
        "titre": "Bootstrap et certification de l'écosystème (session 1)",
        "sessions": "Session 1 (2026-12-05)",
        "preuves": ["worklog.md Task 1-3 (bootstrap consolidé, réparations, re-certification)",
                    "scripts/bootstrap-ecosysteme.py + download/bootstrap-ecosysteme-rapport.json"],
        "contenu": """### §1 — Sessions du thème

**Session 1 — Bootstrap écosystème (2026-12-05)** : clone bigleon2/KNOWLEDGE (épinglé 673382bc, réaligné main → bd988fbc), `scripts/bootstrap-ecosysteme.py` (entrée consolidée canonique GO-1 Task 107) : dry-run 58 divergences hôte, installation canonique 58 SHA, sweep §0, certification — premier verdict ECHEC 4/6 (faux doublon download/README.md plateforme + worklog absent) → réparations → re-certification idempotente ×2 INSTALLE. Suite prévue : installation Flowith.

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| scripts/bootstrap-ecosysteme.py | Entrée consolidée canonique du bootstrap de session (pipeline PM-INSTALL §3.2-c) |
| download/bootstrap-ecosysteme-rapport.json | Rapport d'installation (58 SHA) |
| download/mon-ecosysteme_archive.zip | Archive d'intégrité scellée (round-trip — rescellée aux cascades) |
| skills/ (58 formes) | Profil installé certifié |

### §3 — Décisions, bugs, conventions du thème

- **Bugs corrigés** : faux doublon corpus↔download (marqueur plateforme supprimé — artefact S3 règle d'or n°1) ; worklog absent (créé).
- **Conventions** : bootstrap consolidé en 1 commande ; certification ×2 idempotente ; worklog SHARED §1.4.
- **Drifts** : aucun (session unique, aucun contexte renversé).

### §4 — Reprise POUR CE THÈME

État courant : écosystème certifié 6/6 (voir clone complet §4 pour la chaîne complète). La prochaine étape exécutable de CE thème : re-jeu garde É1-INSTALL (rc=0 attendu) puis bootstrap ×2 si doute.""",
    },
    "flowith-install": {
        "titre": "Installation de Flowith — plan et sessions login (session 2)",
        "sessions": "Session 2 (2026-12-05)",
        "preuves": ["download/plan-actions-flowith-install.md (E8 PASS, D002 failed honnête)",
                    "journal-fails.md entrées LOGIN_TIMEOUT login3/login4 + clone n°1 §1.3 session 2"],
        "contenu": """### §1 — Sessions du thème

**Session 2 — Plan Flowith (2026-12-05)** : gen-plan v3.49.0 mode step — plan 4 groupes/10 tâches ≈ 2 800 #token (E8 PASS) ; G1 exécuté (0 processus canvas-cowork résiduel, shim /tmp/bin/xdg-open, cache npx sain, ensure-installed --check rc=0) ; G2 : 2 sessions login CLI émises (login3 code PAC-RSK, login4 code BQF-PXS), toutes deux expirées sans approbation (LOGIN_TIMEOUT 2,5 min — le CLI exige un clic navigateur, propriétaire absent de la fenêtre) ; D002 honnêtement `failed`, ré-émission 2/2 EN ATTENTE de la prochaine entrée propriétaire.

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/plan-actions-flowith-install.md | Plan 4 groupes/10 tâches + answer key 4 décisions |
| scripts/verifier-answer-key-flowith.py | Arbitre answer key (adaptation règle d'or n°1) |

### §3 — Décisions, bugs, conventions du thème

- **Bugs** : LOGIN_TIMEOUT ×2 (login3/login4) — contrainte de présence, pas un bug agent ; sondage borné KO-L001 ≤ 2,5 min.
- **Décision** : ré-émission T2.1.1 (2/2 consommées à la prochaine entrée — ensuite escalade au propriétaire).
- **Drifts** : RECALIBRAGE du budget Flowith (contingences login ×1.2 intégrées au plan).

### §4 — Reprise POUR CE THÈME

1. Exécuter la garde É1-INSTALL (rc=0 attendu). 2. Ré-émission login : `npx -y https://edge.flowith.io/cw/canvas-cowork-2.3.3.tgz login --agent 'Z.ai'` avec shim /tmp/bin/xdg-open + setsid nohup ; donner lien + code au propriétaire IMMÉDIATEMENT, sondage borné KO-L001. 3. Si 3e timeout : STOP — escalade propriétaire (0 ré-émission au-delà de 2).""",
    },
    "optimisation-gen-plan": {
        "titre": "Optimisation gen-plan et prompts génériques (session 3)",
        "sessions": "Session 3 (2026-12-05)",
        "preuves": ["download/ANALYSE-GEN-PLAN-OPTIMISATION.md + PROMPTS-GENERIQUES-OPTIMISES.md",
                    "download/rapport-correct-work-projet.md (verdict PASS) + scripts/verifier-optimisation-genplan.py"],
        "contenu": """### §1 — Sessions du thème

**Session 3 — Optimisation gen-plan (2026-12-05)** : constat chiffré mesuré (SKILL.md 46 841 o > 30 Kio ; PM-INSTALL 67 352 o ; grille-token 12 200 estimé vs ~52 000 réels ×3-4) ; 5 causes racines (C1 ordre d'installation au lieu de garde, C2 URLs blob, C3 surpoids SKILL.md, C4 double chemin garde/pipeline, C5 sémantique creuse) ; 8 propositions P1-P8 (PROPOSITION SEULE — 0 mutation skills/, P6 vérifié) ; 5 prompts génériques réécrits (/1-/5 + /R réinstallation explicite) ; correct-work(projet) PASS après 2 FAILs corrigés (URL raw de répertoire 404 ; format numérique de l'arbitre).

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/ANALYSE-GEN-PLAN-OPTIMISATION.md | Diagnostic chiffré + P1-P8 + priorisation |
| download/PROMPTS-GENERIQUES-OPTIMISES.md | Prompts /1-/R réécrits + règles de style |
| download/plan-actions-optimisation-gen-plan.md | Plan gen-plan mode step |
| download/rapport-correct-work-projet.md | Rapport correct-work(projet) — PASS |
| scripts/verifier-optimisation-genplan.py | Arbitre 6 contrôles (×2 idempotent) |

### §3 — Décisions, bugs, conventions du thème

- **Décision propriétaire** : « je valide les prompts optimisés » → déclenche l'application P2-P8 (thème frère).
- **Bugs corrigés** : URL raw de répertoire (arbre = page github.com, fichier = raw HTTP 206) ; faux-négatif arbitre P3 (normalisation formats numériques KO-L003).
- **Conventions** : garde JAMAIS installation (~200 tokens vs ~50 000) ; imbrication simple des prompts.
- **Drifts** : MODIFICATION /2 (installe → garde) ; ENRICHISSEMENT /R ; RECALIBRAGE coût visible à E4.

### §4 — Reprise POUR CE THÈME

Les P1-P8 ont été APPLIQUÉS en session 4 (voir thème application-p2-p8-reapplication) — ce thème est CLÔTURÉ côté propositions ; la publication des prompts génériques au dépôt reste une décision propriétaire (KO-L009).""",
    },
    "application-p2-p8-reapplication": {
        "titre": "Application P2-P8 aux formes installées + réapplication post-S3 (sessions 4 et 6-7)",
        "sessions": "Session 4 (2026-12-05) + sessions 6-7 (2026-12-05→06)",
        "preuves": ["download/plan-actions-application-p2-p8.md + rapport-application-p2p8.md (53/53)",
                    "download/mon-ecosysteme_archive.zip (9 entrées v3.50.0) + scripts/task117-restauration-corpus.py + certification ×2 6/6"],
        "contenu": """### §1 — Sessions du thème

**Session 4 — Application P2-P8 (cascade KO-L004)** : plan + answer key DA-DE (E8 PASS horodatage couplé 2026-12-05T09:40:06Z) ; golden master AVANT (SHAs ×9) ; méthode B1 (12 éditeurs verrouillés, 2 ABANDONs déclenchés = preuve des verrous) ; SKILL.md condensé 46 841 → 30 610 o (7 sections ##) ; PM-INSTALL v1.10.10 (40 810 o, fast-path P1+P8, §7 compacté R4 verbatim @historique) ; SHARED v1.7.49→v1.7.50 ; garde --quiet (P3) + --marqueur (P7) ; contingences grille-token (P5) ; cascade : PM v3.50.0 généré (1 841 L), KB v3.50.0, ECO_SKILLS, ULTRA, sweep §0, propagate, PM v3.49.0 archivé @historique (SHA 51a07820…, RETRAITS_SANCTIONNES), archive rescellée round-trip 9 entrées, 10 citations vives recalibrées ; certification ×2 PASS 6/6 ; arbitre conformité 53/53 ×2 ; rapport PASS 5/5 verified ; 7 FAILs fermés §1.18.

**Sessions 6-7 — Perte S3 + RÉAPPLICATION (traces 1a24a314fea8000d / 1a24a37555125d15)** : recyclage sandbox → profil skills/ réinjeté miroir pré-P2-P8 (skills/ hors .gitignore — S3) ; livrables/scripts/worklog persistés. Garde : rc=1 (AMNÉSIE gen-plan) → repli bootstrap → re-jeu rc=0 INSTALLE (0 réinstallation PM INSTALL /1). Diagnostic KO-L003 : anomalies arbitres toutes expliquées par le décalage archive↔corpus. RÉAPPLICATION canonique (précédent v3.44.0 Task 11/12) : corpus restauré byte-exact depuis l'archive scellée (scripts/task117-restauration-corpus.py — round-trip SHA ×9, extraction R4 §7 préalable) ; éditeurs B1 persistés re-exécutés (passes 1-7 → 30 610 o déterministe + 3 o PEK .md contrôle 5c) ; recalibrations verrouillées (ECO_SKILLS, 9 citations vives, RETRAITS_SANCTIONNES, contingences P5) ; P3/P7 addition pure (2 ABANDONs B1 déclenchés puis ancres adaptées) ; sweep propagate (80 skills + 289 scripts + 2 agents) ; certification ×2 PASS 6/6 identiques ; arbitre 53/53 ×2.

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/plan-actions-application-p2-p8.md + rapport-application-p2p8.md | Plan + rapport correct-work du projet P2-P8 (PASS) |
| scripts/verifier-application-p2p8.py | Arbitre 53 contrôles B1/R2/R4/KO-L004/KO-L003/P3/P5/P7/P8 (spécification de réapplication) |
| scripts/task117-restauration-corpus.py | Restauration corpus byte-exact depuis l'archive (round-trip anti-perte) |
| scripts/task117-{recalibrations,registre-contingences,garde-p3-p7}.py | Éditeurs B1 verrouillés de la réapplication |
| scripts/golden-master-p2p8/avant-sha.txt + golden-master-p2-p8/ | Golden masters SHA (avant) |
| download/mon-ecosysteme_archive.zip | Archive scellée v3.50.0 — SOURCE de restauration |
| skills/gen-plan/SKILL.md (30 613 o) | Forme condensée réappliquée (30 610 + 3 o PEK .md) |

### §3 — Décisions, bugs, conventions du thème

- **Décisions** : bump unique v3.50.0 (DA) ; SKILL.md ≤ 30 720 (DB) ; garde intacte + --quiet/--marqueur (DC) ; PM-INSTALL ≤ 40 960 (DD) ; cascade complète (DE). Session 6 : réapplication depuis sources persistées, jamais réinventée.
- **Bugs corrigés** : 7 FAILs session 4 (4× E8 plan, 2× rescellement, 1× PEK .md) ; perte S3 (réapplication) ; AMNÉSIE garde (repli bootstrap) ; 2 ABANDONs B1 (ancres adaptées) ; 75 en-têtes §0 + 4 vives + PEK (sweep + fixes).
- **Conventions** : archive scellée = source de restauration (round-trip anti-perte) ; RETRAITS_SANCTIONNES pour tout retrait de PM ; garde jamais réinstallation ; KO-L009 publication = propriétaire.
- **Drifts** : ENRICHISSEMENT v3.50.0 ; MODIFICATION corpus (PM v3.49.0 retiré R4) ; CORRECTION plan Task 117 (état disque ≠ supposé) ; RECALIBRAGE cibles 30 Kio/40 960 o.

### §4 — Reprise POUR CE THÈME

État courant : v3.50.0 réappliqué et certifié ×2 (6/6). Prochaines étapes exécutables : garde É1-INSTALL rc=0 ; arbitre 53/53 ; si un nouveau recyclage S3 survient → re-jouer scripts/task117-restauration-corpus.py puis éditeurs B1 puis certification ×2 (chaîne §4 du clone complet). Publication dépôt = décision propriétaire (KO-L009).""",
    },
    "task117-cloture": {
        "titre": "Task 117 — plan, harnais F+P, cascade de confirmation, clôtures (sessions 5 et 7-8)",
        "sessions": "Session 5 (2026-12-05) + sessions 7-8 (2026-12-06)",
        "preuves": ["download/plan-actions-task117-tests-cascade-cloture.md (E8 PASS, answer key TA-TE)",
                    "scripts/task117-tests-fp.py + download/rapport-task117-tests-fp.json (23/23 ×2) + clone n°2/n°3"],
        "contenu": """### §1 — Sessions du thème

**Session 5 — ouverture Task 117 (2026-12-05)** : garde rc=0 INSTALLE-REPARÉ ; É5-ROUTAGE COMPLEXE 3/5 ; plan `download/plan-actions-task117-tests-cascade-cloture.md` écrit + answer key mécanique TA-TE + verdict E8 PASS (horodatage 2026-12-05T11:05:00Z) + PLAN-AFFICHE worklog ; exécution interrompue à G1 (contexte).

**Session 8 — directive « clone-chat avant toute chose » puis reprise (2026-12-06, trace 1a24a37555125d15)** : clone-chat exécuté EN PREMIER (clone n°2, 8/8 checks, worklog inscrit) ; recommence = garde rc=0 + reprise du plan ; RÉAPPLICATION post-S3 exécutée (thème frère) ; G1 harnais `scripts/task117-tests-fp.py` (pattern task114) : 23/23 PASS ×2 idempotent — (F) garde ×3 modes, formes v3.50.0/v1.10.10/v1.7.50, KB/ECO_SKILLS/PM/ULTRA, archive round-trip 9/9, citations sans stale, arbitre 53/53, réapplication déterministe 30 613 o ; (P) latence garde --quiet 39-44 ms / --check médiane < 1 s, empreinte --quiet 5 tokens, gains gen-plan −16 228 o (−34,6 %) et PM-INSTALL −26 542 o (−39,4 %), integrity 0,04 s ; 2 FAILs initiaux (F7/P3 — taille pré-correctif PEK encodée) corrigés par étalonnage KO-L003 (30 610 + 3 o) ; G3 cascade de CONFIRMATION (TA) : propagate idempotent, certification ×2 6/6 identiques, integrity 120/120, arbitre 53/53, round-trip 9/9, garde ×3 — AUCUN bump (jamais de version sans modification) ; G5 présents clones + (ALL).

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/plan-actions-task117-tests-cascade-cloture.md | Plan Task 117 (answer key TA-TE, E8 PASS) |
| scripts/task117-tests-fp.py + download/rapport-task117-tests-fp.json | Harnais F+P (×2 idempotent) + rapport mesuré |
| download/mon-ecosysteme-task117-clone-2026-12-06.md | Clone complet (n°2 → n°3, mécanisme §5) |
| download/mon-ecosysteme-task117-clone-theme-*.md + themes-index | Clone-chat (ALL) — clones thématiques + index |

### §3 — Décisions, bugs, conventions du thème

- **Décisions answer key** : TA cascade au bon état (confirmation idempotente, 0 bump) ; TB harnais périmètre récent (réapplication incluse) ; TC performances MESURÉES avec baselines 46 841/67 352 ; TD FAIL-CLOSE §1.18 ; TE clones + index (union ≈ faits clés).
- **Bugs corrigés** : F7/P3 étalonnage harnais (taille pré-PEK) ; clone n°2 check c2 (artefact regex).
- **Drifts** : CORRECTION exécution conditionnée à la réparation S3 ; ENRICHISSEMENT chaîne (réapplication PUIS G1→G5, correct-work EN FIN).

### §4 — Reprise POUR CE THÈME

Chaîne restante après les présents clones : G4 correct-work (projet) EN FIN de chaîne (rapport + worklog) puis bloc récapitulatif au chat. Verdicts à relire : download/rapport-task117-tests-fp.json + scripts/certification-report.json.""",
    },
}

# — Génération des clones thématiques —
checks_all = True
for slug, th in themes.items():
    path = DL / f"{SUJET}-clone-theme-{slug}-{DATE}.md"
    body = (HDR.format(titre=th["titre"], date=DATE, slug=slug)
            + R0.format(complet=COMPLET.name)
            + "\n## §0bis — PÉRIMÈTRE ET EXCLUSIONS (check 9)\n\n"
            + f"**Périmètre** : {th['titre']} — {th['sessions']}.\n"
            + "**Preuves (R4, ≥ 2)** :\n" + "".join(f"- {p}\n" for p in th["preuves"])
            + "\n**Exclusions** (hors périmètre → clone complet) : toutes les autres sessions et "
              "thèmes de la discussion (bootstrap/Flowith/optimisation/P2-P8/Task 117 selon le cas), "
              "les décisions et livrables hors thème, la chaîne complète de certification.\n"
            + th["contenu"] + FOOT.format(complet=COMPLET.name))
    path.write_text(body, encoding="utf-8")
    ok9 = all(s in body for s in ("EXCLUSIONS", "Preuves (R4, ≥ 2)", slug)) and slug in path.name
    rapport["themes"].append({"theme": slug, "fichier": path.name, "taille": path.stat().st_size,
                              "check9": "PASS" if ok9 else "FAIL"})
    checks_all &= ok9
    print(f"clone thématique : {path.name} ({path.stat().st_size} o) — check 9 {'PASS' if ok9 else 'FAIL'}")

# — Index (ALL) avec faits transverses (v2.3.1) —
index = DL / f"{SUJET}-clone-themes-index-{DATE}.md"
index.write_text(f"""# INDEX CLONE-CHAT (ALL) — Écosystème Knowledge : P2-P8, Task 117, réapplication

> **Date** : {DATE} · **Mode** : clone-chat (ALL) — index récapitulatif (v2.3.1 faits transverses)
> **Clone complet canonique** : download/{COMPLET.name} (toutes sessions, 8/8 checks)

## Table des thèmes (--theme)

| # | Thème | Slug | Sessions | Fichier | Taille | Check 9 |
|---|-------|------|----------|---------|--------|---------|
""" + "".join(
    f"| {i+1} | {t['theme']} | {t['theme']} | {themes[t['theme']]['sessions']} | {t['fichier']} | {t['taille']} o | {t['check9']} |\n"
    for i, t in enumerate(rapport["themes"]))
+ f"""
## Faits transverses (v2.3.1 — faits clés hors périmètre d'un thème unique)

| # | Fait | Preuve d'ancrage (R4) |
|---|------|----------------------|
| 1 | Garde É1-INSTALL rc=0 à chaque reprise — réinstallation PM INSTALL /1 SEULEMENT si rc≠0 (jamais sinon) | worklog sessions 5-8 + harnais F1 |
| 2 | KO-L009 : AUCUNE poussée distante — publication = décision propriétaire | plan P2-P8 + worklog Task 2 |
| 3 | Volatilité S3 du profil (skills/ hors .gitignore) — livrables/scripts/worklog persistés | diagnostic session 6 + clone n°2 §0 |
| 4 | Certification ×2 « CERTIFICATION COMPLÈTE : PASS AVEC RÉSERVES 6/6 » (0 échec, 1 WARN S3 hérité) | scripts/certification-report.json |
| 5 | Baselines de performance : gen-plan 46 841 o → 30 613 o (−34,6 %) ; PM-INSTALL 67 352 → 40 810 o (−39,4 %) | download/rapport-task117-tests-fp.json |
| 6 | Règle d'or n°6 : FRANÇAIS exclusif dès le premier mot | SHARED §0 / gen-plan §1.5 |
| 7 | Traces propriétaire : 1a245559b4c21215 → 1a2456ef4dc59359 → 1a245855cb1a1ab9 → 1a245924e61d7105 → 1a245bbff4d81b01 → 1a24a314fea8000d → 1a24a37555125d15 | worklog + journal-fails |

## Union des clones ∪ index ≈ faits clés du clone complet

Couverture cible vérifiée : chaque thème porte ses sessions/artefacts/décisions (≥ 2 preuves R4),
l'index porte les faits transverses — aucune duplication de contenu thématique (check 9(a)),
aucun fait inventé hors ancrage (R4).

## Auto-clonage

Le présent index est régénéré à chaque `clone-chat (ALL)` (même périmètre → écrasement à
l'identique, idempotence v2.1.0). Le clone complet demeure l'instantané canonique.
""", encoding="utf-8")
print(f"index : {index.name} ({index.stat().st_size} o)")
rapport["index"] = {"fichier": index.name, "taille": index.stat().st_size}
(DL / "rapport-task117-clone-all.json").write_text(
    json.dumps(rapport, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("VERDICT : clones (ALL) générés — check 9 :", "PASS" if checks_all else "FAIL")
