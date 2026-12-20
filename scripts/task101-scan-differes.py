#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 101 — Scanner mécanique des différés consignés à corriger ($FACON).

Zones (dynamiques — Task 115, KO-L003 : jamais de listes figées) :
  VIVANTE    : worklog hôte (3 dernières suites ; repli dépôt) · dernier plan
               download/plan-*.md · dernier rapport CW download/rapport-cw-*.md
               (hôte d'abord — dossier vivant persistant inter-recyclages ;
               repli miroir dépôt KNOWLEDGE-repo/download/).
  HISTORIQUE : 5 derniers clones scellés download/clone-*.md (R6 — non éditables,
               mentions = enregistrements datés).
  CODE       : scripts/*.py + skills/*/SKILL.md du dépôt (marqueurs TODO/FIXME =
               candidats OPEN ; auto-exclusion du présent scanner — ses docstrings,
               regex et cas de selftest décrivent la méthode, jamais des différés).

Classification par mots-clés de contexte :
  OPEN         : candidat réel à corriger (aucun marqueur de résolution/acteur)
  RESORBE      : résolution attestée dans la ligne (éteint/résorbé/fermé/done/branché)
                 + liquidé (correctif Task 52 — consignations d'atterrissage)
  PROPRIETAIRE : rotation PAT / propriétaire
  AUTO         : automatique / cron / aux prochaines montées
  PROPOSITION  : proposition hors cadence (non une correction différée)
  HISTORIQUE   : zone scellée (mention datée, non item vivant)

Rapport JSON déterministe (aucune horloge) — selftest embarqué (--selftest).
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HOST = Path("/home/z/my-project")
REPO = HOST / "KNOWLEDGE-repo"

# « différé » avec é aigu uniquement — exclut les verbes « diffèrent/diffère » (è grave) ;
# « pendance » avec frontières de mots (Task 115) — exclut « indépendance/dépendance » (sous-chaîne)
MARKERS = re.compile(
    r"\b[Pp]endances?\b|\bPENDANCES?\b|différé|\[FUTURE\]|à corriger|reste à faire"
    r"|EN ATTENTE|TODO|FIXME|mission dédiée|reporté|PROCHAINE mission",
    re.IGNORECASE,
)

# Zone CODE : TODO/FIXME en MAJUSCULES uniquement (exclut « todo » = « tout » en pt-BR)
CODE_TODO_RX = re.compile(r"\bTODO\b|\bFIXME\b")
CODE_CORR_RX = re.compile(r"à corriger", re.IGNORECASE)

RESORBE_RX = re.compile(
    r"ÉTEINT|ÉTEINTE|RÉSORBÉ|résorbé|fermé|FERMÉE|done|DONE|branché|éteinte|éteints"
    r"|retiré|réparé|corrigé|régularisé|liquidé|clôturé|clôturés|clôturée|clôturées|FERMÉS|fermées"
    r"|supplanté|supplantée|supplantation|ferme la pendance|FERMÉES",
    re.IGNORECASE,
)

# Zone CODE (Task 32) : marqueur TODO/XXX/FIXME cité en LITTÉRAL — liste de chaînes
# ou alternance de regex d'un arbitre qui DÉTECTE le marqueur (ex. : ["TODO", "XXX"],
# r"\{\{[A-Z_]+\}\}|TODO|XXX", "(TODO/XXX/undefined)"). Un vrai différé en code est un
# commentaire ou une affectation (ex. "# TODO: corriger X") — jamais enserré dans
# des délimiteurs de littéral.
QUOTED_MARKER_RX = re.compile(
    r"[\"'\[(]\s*(TODO|XXX|FIXME)|\|\s*(?:TODO|XXX|FIXME)\s*\|",
    re.IGNORECASE,
)
OWNER_RX = re.compile(r"propriétaire|PROPRIÉTAIRE|rotation PAT|PAT frais|révocation", re.IGNORECASE)
# Correctif Task 52 : identifiant de cron NON codé en dur — l'ancien motif
# ancré « cron 531684 » classait OPEN toute ligne citant le cron courant (553419).
AUTO_RX = re.compile(r"\[AUTO|\[AUTOMATIQUE|automatique|cron \d+|prochaines montées|prochain tick", re.IGNORECASE)
PROPO_RX = re.compile(r"proposition (future|hors cadence)|HORS cadence", re.IGNORECASE)

ZONES_LIVE_WORKLOG = [HOST / "worklog.md", REPO / "worklog.md"]
ZONE_DL_HOTE = HOST / "download"
ZONE_DL_DEPOT = REPO / "download"
ZONE_SCRIPTS = REPO / "scripts"
ZONE_SKILLS = REPO / "skills"


def _latest(pattern: str, n: int = 1) -> list:
    """Plus récents fichiers download/ (hôte d'abord — dossier vivant ; repli
    miroir dépôt), tri mtime décroissant. Une base non vide ÉPUISE la sélection
    (les archives profondes du dépôt ne polluent jamais la zone vivante)."""
    for base in (ZONE_DL_HOTE, ZONE_DL_DEPOT):
        if base.is_dir():
            fichiers = sorted(
                base.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True
            )
            if fichiers:
                return fichiers[:n]
    return []


def zones_vivantes() -> list:
    """Journal vivant + dernier plan + dernier rapport CW (dynamique — Task 115)."""
    zones = []
    for wl in ZONES_LIVE_WORKLOG:
        if wl.exists():
            zones.append((wl, "VIVANTE"))
            break
    zones.extend((p, "VIVANTE") for p in _latest("plan-*.md", 1))
    zones.extend((p, "VIVANTE") for p in _latest("rapport-cw-*.md", 1))
    return zones


def zones_historiques() -> list:
    """5 derniers clones scellés (dynamique — Task 115)."""
    return [(p, "HISTORIQUE") for p in _latest("clone-*.md", 5)]


def last_suites(worklog_text: str, n: int = 3) -> str:
    """Extrait les n dernières suites du worklog (sections '## 2026-').

    Deux formats d'en-tête coexistent (correctifs Task 50 + Task 52) :
      ancien  : '## 2026-11-28 (Task 12, session ...)'        (suites ~167-199)
      nouveau : '## [2026-12-12] Task 49 / suite 212 — ...'   (suites 200+)
    Le motif reconnaît les DEUX formats, TOUTES ANNÉES (correctif Task 52 :
    l'ancienne ancre '\\[?2026-' codait l'année en dur — au 2027-01-01 les
    en-têtes 2027 n'auraient plus été des frontières et la coupe « 3
    dernières suites » aurait EXCLU les suites les plus récentes du scan).
    Fonctionne avec '\\[?\\d{4}-' quel que soit le millésime."""
    idx = [m.start() for m in re.finditer(r"^## \[?\d{4}-", worklog_text, re.MULTILINE)]
    if not idx:
        return worklog_text
    return worklog_text[idx[-n]:] if len(idx) >= n else worklog_text[idx[0]:]


def classify(line: str, zone: str) -> str:
    if zone == "HISTORIQUE":
        return "HISTORIQUE"
    if PROPO_RX.search(line):
        return "PROPOSITION"
    if OWNER_RX.search(line):
        return "PROPRIETAIRE"
    if AUTO_RX.search(line):
        return "AUTO"
    if RESORBE_RX.search(line):
        return "RESORBE"
    return "OPEN"


def scan_zone(path: Path, zone: str, only_tail: bool = False) -> list[dict]:
    hits: list[dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        hits.append({"zone": zone, "fichier": str(path), "erreur": str(exc), "classe": "OPEN"})
        return hits
    if only_tail:
        text = last_suites(text, 3)
    lines = text.splitlines()
    for lineno, line in enumerate(lines, 1):
        if MARKERS.search(line):
            item = {
                "zone": zone,
                "fichier": path.name,
                "ligne": lineno,
                "extrait": line.strip()[:400],
                "classe": classify(line, zone),
            }
            if item["classe"] == "OPEN" and zone == "VIVANTE" and path.name == "worklog.md":
                # Re-croisement de clôture (suite 236) : une pendance consignée dans
                # une entrée ANTÉRIEURE du worklog dont la clôture est attestée par
                # une entrée ULTÉRIEURE (même clé + vocabulaire de clôture sur la
                # même ligne) n'est pas un différé ouvert — classe RESORBE.
                rest = "\n".join(lines[lineno:])
                cles = re.findall(r"FL-\d+|PM v\d+\.\d+\.\d+|seeds-first|v\d+\.\d+\.\d+", line)
                for cle in cles:
                    later = [l for l in rest.splitlines() if cle in l and RESORBE_RX.search(l)]
                    if later:
                        item["cloture_later"] = True
                        item["preuve_cloture"] = later[0].strip()[:200]
                        break
            hits.append(item)
    return hits


def adjudiquer(item: dict) -> str:
    """Adjudication mécanique des candidats OPEN (règles ordonnées explicites)."""
    fichier = item.get("fichier", "")
    extrait = item.get("extrait", "")
    if fichier.startswith("skills/"):
        fichier = fichier[len("skills/"):]
    parent = fichier.split("/")[0]
    if item.get("cloture_later"):
        return "RESORBE"             # clôture attestée par une entrée ultérieure du
                                     # même worklog (re-croisement mécanique — suite 236 ;
                                     # ex. « seeds-first proposé en pendance » [suite 232]
                                     # fermé par « FL-1/FL-2 corrigées, journalisées
                                     # fermées » [suite 233])
    if "PROMPT-MAITRE" in fichier:
        return "ARCHIVE_R4"          # corpus prompts-maîtres versionné — R4, jamais édité
    if "references" in fichier.split("/"):
        return "DOC_METHODE"         # documentation de méthode (exemples littéraux)
    if parent in {"guizang-ppt", "team-okrs", "horizontal-craft", "design",
                  "dream-interpreter"}:
        return "PLATEFORME_NON_KB"   # règle d'or n°8 — copies informationnelles
    if re.match(r"^-?\s*(decision|criterion|verification|source|priority|status)\s*:", extrait):
        return "METHODE_ARBITRE"     # lignes answer key = contrat de méthode du plan (Task 115 ;
                                     # champ decision + préfixe liste — Task 38)
    if "corriger manuellement en cas d'écart" in extrait or "drift à corriger" in extrait or "aucune erreur non-bloquante à corriger" in extrait:
        return "METHODE"             # instruction utilisateur / description du comportement /
                                     # constat négatif (rien à fixer — Task 38)
    if "TODO(M7)" in extrait or "squelette" in extrait:
        return "TEMPLATE_CONCU"      # squelette généré par conception (mode M7)
    if "TODO list" in extrait or "TODO/fenêtre" in extrait or "fenêtre de tâches" in extrait or "fenêtre native TodoWrite" in extrait:
        return "METHODE"             # description de fonctionnalité gen-plan / concept fenêtre de tâches (TodoWrite)
    if "différées au worklog" in extrait or "explicitement différées" in extrait or "différés consignés — traitement" in extrait.lower():
        return "METHODE"             # politique de report documenté — canal worklog (D005, Task 115)
    if fichier == "worklog.md" and "VERDICT GLOBAL PASS" in extrait:
        return "METHODE"             # ligne de verdict d'un harnais citée en consignation — écho
                                     # mécanique du bilan (Task 52 ; même classe que
                                     # DOC_VERDICT_CW Task 116 pour les rapports)
    if fichier == "worklog.md" and extrait.startswith("## "):
        return "METHODE"             # en-tête d'entrée de consignation — titre de tâche, la
                                     # résolution et le statut sont portés par le corps (Task 38)
    if fichier == "worklog.md" and extrait.startswith("> É1-INSTALL"):
        return "METHODE"             # ligne de garde É1-INSTALL (correctif D007) — constat
                                     # mécanique de la garde : réparations DÉJÀ appliquées au
                                     # passage courant, reportés plateforme consignés au verdict
                                     # honnête — jamais un item ouvert (Task 40, suite 203)
    if fichier.startswith("rapport-cw-") and (
        extrait.startswith("|") or "Périmètre vérifié" in extrait
    ):
        return "DOC_VERDICT_CW"      # table de verdicts / périmètre d'un rapport CW = constats
                                     # mécaniques auto-référentiels (écho du mot « différé »)
                                     # — un différé RÉEL consigné en prose reste OPEN (Task 116)
    if "pendances héritées" in extrait or "vérification croisée pendances" in extrait:
        return "METHODE"             # langage d'analyse (sujets d'examen, non items ouverts — Task 115)
    if "E13" in extrait or "pendance consignée" in extrait:
        return "METHODE_ARBITRE"     # chaîne descriptive du propre arbitre
    if item.get("zone") == "CODE" and QUOTED_MARKER_RX.search(extrait):
        return "METHODE_ARBITRE"     # marqueur cité en littéral (liste/regex d'un arbitre
                                     # qui le détecte — Task 32, faux positifs réels :
                                     # verifier-task18/19, verifier_cw_task10 ×3)
    # Règle Task 32 (plan courant — auto-référence, même classe que DOC_VERDICT_CW
    # Task 116) : le plan qui TRAITE les différés les cite dans son inventaire
    # item→action (titre, citation de directive, ligne de groupe G*, ligne de table
    # AVEC action G* ou constat « rien à corriger »/« non exécutables »).
    # Garde : une ligne de table SANS action (ex. « EN ATTENTE ») reste OPEN.
    if fichier.startswith("plan-") and (
        extrait.startswith("#")
        or re.match(r"^-\s*\*\*(Directive|G[0-9])\*\*", extrait)
        or (extrait.startswith("|") and re.search(r"\bG[0-9]\b|rien à corriger|non exécutables", extrait))
    ):
        return "DOC_METHODE"         # plan = contrat d'exécution (citation ≠ item ouvert)
    return "OPEN"


def scan_code() -> list[dict]:
    """Marqueurs de défaut dans scripts/ et skills/ — TODO/FIXME seulement."""
    hits: list[dict] = []
    for base, zone in ((ZONE_SCRIPTS, "CODE"), (ZONE_SKILLS, "CODE")):
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if path.suffix not in (".py", ".md", ".yaml", ".yml"):
                continue
            if path.name == "task101-scan-differes.py":
                continue  # auto-exclusion (Task 115) : docstrings/regex/selftest = méthode
            rel = str(path.relative_to(REPO))
            try:
                for lineno, line in enumerate(
                    path.read_text(encoding="utf-8", errors="replace").splitlines(), 1
                ):
                    if CODE_TODO_RX.search(line) or CODE_CORR_RX.search(line):
                        hits.append({
                            "zone": zone,
                            "fichier": rel,
                            "ligne": lineno,
                            "extrait": line.strip()[:400],
                            "classe": classify(line, "CODE"),
                        })
            except OSError as exc:
                hits.append({"zone": zone, "fichier": str(path), "erreur": str(exc), "classe": "OPEN"})
    return hits


def run_scan() -> dict:
    results: list[dict] = []
    for path, zone in zones_vivantes() + zones_historiques():
        only_tail = zone == "VIVANTE" and path.name == "worklog.md"
        results.extend(scan_zone(path, zone, only_tail=only_tail))
    results.extend(scan_code())

    # Adjudication mécanique des candidats OPEN
    for item in results:
        if item["classe"] == "OPEN":
            item["classe"] = adjudiquer(item)
    counts: dict[str, int] = {}
    for item in results:
        counts[item["classe"]] = counts.get(item["classe"], 0) + 1
    open_items = [i for i in results if i["classe"] == "OPEN"]

    return {
        "task": "101-verif-differes",
        "verdict": "RESIDUS_OPEN" if open_items else "0_DIFFERE_CORRECTABLE",
        "nb_total_marqueurs": len(results),
        "comptages_par_classe": counts,
        "items_open": open_items,
        "details": results,
    }


def selftest() -> int:
    """Cas synthétiques : chaque classe doit être correctement attribuée."""
    cases = [
        ("pendance F1 véhicule rescellement [FUTURE — mission dédiée : brancher]", "HISTORIQUE", "HISTORIQUE"),
        ("pendance F1 : ÉTEINTE (Task 100, étape 2 branchée sur le scelleur v2.3)", "VIVANTE", "RESORBE"),
        ("rotation/révocation PAT [PROPRIÉTAIRE — CRITIQUE]", "VIVANTE", "PROPRIETAIRE"),
        ("PMs famille blocs §0 contenu L2 [AUTO aux prochaines montées]", "VIVANTE", "AUTO"),
        ("cron 531684 [AUTOMATIQUE — clause anti-boucle]", "VIVANTE", "AUTO"),
        ("écart structurel cas 6 voie M = proposition future hors cadence", "VIVANTE", "PROPOSITION"),
        ("le rapport contient une faille à corriger avant livraison", "VIVANTE", "OPEN"),
        ("consignation différée Task 28, régularisée Task 29", "VIVANTE", "RESORBE"),  # Task 32
        ("TODO réviser la garde de ce module", "CODE", "OPEN"),
        ("# FIXME retiré — corrige en réel (Task 76)", "CODE", "RESORBE"),
    ]
    failures = []
    for text, zone, expected in cases:
        got = classify(text, zone)
        if got != expected:
            failures.append({"texte": text[:60], "attendu": expected, "obtenu": got})
    suites = last_suites("## 2026-11-01 suite 1\nA\n## 2026-11-02 suite 2\nB\n## 2026-11-03 suite 3\nC\n## 2026-11-04 suite 4\nD\n", 2)
    if "suite 4" not in suites or "suite 2" in suites:
        failures.append({"texte": "last_suites(2)", "attendu": "suites 3-4", "obtenu": suites[:80]})
    # Correctif Task 50 : le format d'en-tête '## [AAAA-MM-JJ] Task N / suite NNN'
    # (suites 200+) doit être reconnu comme frontière de suite — mélangé aux
    # anciens en-têtes, la coupe prend les n dernières TOUTES FORMATS.
    mixte = ("## 2026-11-30 (Task 35, suite 191)\nV\n"
             "## [2026-12-06] Task 120 / suite 200\nW\n"
             "## [2026-12-12] Task 48 / suite 211\nX\n"
             "## [2026-12-12] Task 49 / suite 212\nY\n")
    suites2 = last_suites(mixte, 3)
    if "suite 191" in suites2:
        failures.append({"texte": "last_suites formats mixtes", "attendu": "suites 200-212 seules",
                         "obtenu": suites2[:80]})
    if "suite 212" not in suites2 or "suite 211" not in suites2 or "suite 200" not in suites2:
        failures.append({"texte": "last_suites nouveau format", "attendu": "suites 200+211+212",
                         "obtenu": suites2[:80]})
    # Correctif Task 52 : année NON codée en dur — un en-tête 2027 DOIT être une
    # frontière (sinon la coupe exclut les suites les plus récentes du scan).
    mixte27 = ("## 2026-11-28 (Task 35, suite 191)\nV\n"
               "## [2026-12-06] Task 120 / suite 200\nW\n"
               "## [2026-12-12] Task 49 / suite 212\nY\n"
               "## [2027-01-05] Task 60 / suite 230\nZ\n")
    suites3 = last_suites(mixte27, 3)
    if "suite 191" in suites3 or "suite 230" not in suites3 or "suite 212" not in suites3:
        failures.append({"texte": "last_suites année 2027", "attendu": "suites 200/212/230 seules",
                         "obtenu": suites3[:80]})
    # Correctif Task 52 : cron courant — identifiant NON codé en dur
    if classify("pendance Z — continuation cron 553419 au prochain cycle", "VIVANTE") != "AUTO":
        failures.append({"texte": "cron 553419 → AUTO", "attendu": "AUTO", "obtenu": "OPEN"})
    # Correctif Task 52 : consignation d'atterrissage (pendances liquidées) + ligne
    # de verdict d'harnais — classes RESORBE / METHODE (faux OPEN auto-référentiels)
    if classify("pendances liquidées suites 198-212 : push atterri", "VIVANTE") != "RESORBE":
        failures.append({"texte": "pendances liquidées", "attendu": "RESORBE", "obtenu": "OPEN"})
    # Correctif F5 (suite 217) : nom de clone thématique « git-pendances » cité dans
    # une consignation décrivant des clôtures — la ligne porte « CLÔTURÉS », mot
    # alors absent de RESORBE_RX → faux OPEN auto-référentiel (même classe de
    # faille que F4, déclenchée par l'entrée worklog suite 216 ajoutée après le
    # scan de clôture). RESORBE_RX étendu à « clôturé/clôturés/clôturée ».
    if classify("table des 7 thèmes actualisée (3 CLÔTURÉS sans activité delta) ; git-pendances (suites 212/214)", "VIVANTE") != "RESORBE":
        failures.append({"texte": "thèmes CLÔTURÉS + clone git-pendances", "attendu": "RESORBE", "obtenu": "OPEN"})
    if classify("pendance n°5 GIF — sera clôturée par le propriétaire seul", "VIVANTE") != "PROPRIETAIRE":
        failures.append({"texte": "clôturée MAIS propriétaire (priorité OWNER_RX)", "attendu": "PROPRIETAIRE", "obtenu": "RESORBE"})
    if adjudiquer({"fichier": "worklog.md", "extrait": "- CW (projet) --bloc : VERDICT GLOBAL PASS 21/21 ×2 idempotent (B5 pendances 2/2)"}) != "METHODE":
        failures.append({"texte": "verdict harnais en worklog", "attendu": "METHODE", "obtenu": "OPEN"})
    # Faux positifs éteints par conception des marqueurs
    if CODE_TODO_RX.search("todo configurado (pt-BR — tout en portugais)"):
        failures.append({"texte": "pt-BR todo", "attendu": "aucun match", "obtenu": "match"})
    if MARKERS.search("les deux états diffèrent sur 3 points"):
        failures.append({"texte": "diffèrent (verbe)", "attendu": "aucun match", "obtenu": "match"})
    if MARKERS.search("parallélisation par défaut sur preuve d'indépendance, application série"):
        failures.append({"texte": "indépendance (sous-chaîne)", "attendu": "aucun match", "obtenu": "match"})
    if not MARKERS.search("PENDANCES PROPRIÉTAIRE : rotation PAT"):
        failures.append({"texte": "PENDANCES (mot entier)", "attendu": "match", "obtenu": "aucun"})
    # Adjudication : règles ordonnées
    adj_cases = [
        ({"fichier": "gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.43.0.md", "extrait": "- TODO list ordonnée"}, "ARCHIVE_R4"),
        ({"fichier": "skills/@PM-SKILLS/charts/references/mermaid.md", "extrait": "EnRevue --> Brouillon : retours à corriger"}, "DOC_METHODE"),
        ({"fichier": "guizang-ppt/README.pt-BR.md", "extrait": "TODO bare"}, "PLATEFORME_NON_KB"),
        ({"fichier": "skills/dream-interpreter/scripts/example.py", "extrait": "# TODO: Add actual script logic"}, "PLATEFORME_NON_KB"),
        ({"fichier": "skills/memory-engineering/SKILL.md", "extrait": "x" * 300 + " ou un drift à corriger."}, "METHODE"),
        ({"fichier": "scripts/nouveau.py", "extrait": "faille réelle à corriger en mission dédiée"}, "OPEN"),
        ({"fichier": "cahier-des-charges/scripts/scaffold_tests.py", "extrait": "# TODO(M7) : assertions exécutables"}, "TEMPLATE_CONCU"),
        ({"fichier": "auto-target-tracker/SKILL.md", "extrait": "inviter l'utilisateur à corriger manuellement en cas d'écart"}, "METHODE"),
        ({"fichier": "scripts/task47-b-precision-v3331-edits.py", "extrait": "dérive à corriger (E13)"}, "METHODE_ARBITRE"),
        # Règles Task 115 (dynamisation — faux positifs réels constatés au re-jeu)
        ({"fichier": "scripts/t114-genplan-v3470.py", "extrait": '"tout message, TODO/fenêtre de tâches, résumé de continuation ou livrable"'}, "METHODE"),
        ({"fichier": "download/plan-courant.md", "extrait": 'criterion: "G2-G8 : ... appliquées ou explicitement différées au worklog"'}, "METHODE_ARBITRE"),
        ({"fichier": "download/plan-courant.md", "extrait": "**G1b** | Analyse approfondie ... (contexte, décisions, pendances héritées, leçons)"}, "METHODE"),
        ({"fichier": "download/plan-courant.md", "extrait": "vérification croisée pendances↔plan courant (recontextualisation avant continuation)"}, "METHODE"),
        ({"fichier": "scripts/ancien.py", "extrait": "# TODO vrai marqueur résiduel à traiter"}, "OPEN"),
        # Règles Task 116 (auto-référence rapport CW — écho du verdict B4 dans sa propre table)
        ({"fichier": "rapport-cw-task116-cloture-projet.md", "extrait": "| **B4 — Différés consignés (0_DIFFERE_CORRECTABLE)** | rc=0 · verdict=0_DIFFERE_CORRECTABLE | **PASS** |"}, "DOC_VERDICT_CW"),
        ({"fichier": "rapport-cw-task116-cloture-projet.md", "extrait": "**Périmètre vérifié** : état final de la chaîne plan-2026-11-21 après clôture — installation et garde réinjection, certification, conformité, différés consignés, clôture documentaire."}, "DOC_VERDICT_CW"),
        ({"fichier": "rapport-cw-futur.md", "extrait": "Différé réel : l'optimisation X est REPORTÉE à la prochaine session"}, "OPEN"),
        # Règles Task 32 (marqueurs cités en littéral dans des arbitres — faux positifs réels)
        ({"zone": "CODE", "fichier": "scripts/verifier_cw.py", "extrait": 'bad =  for m in ["\\ufffd", "TODO", "XXX"] if m in txt]'}, "METHODE_ARBITRE"),
        ({"zone": "CODE", "fichier": "scripts/verifier-clone.py", "extrait": 'check(": aucun placeholder", not re.search(r"\\{\\{[A-Z_]+\\}\\}|TODO|XXX|待补充", t))'}, "METHODE_ARBITRE"),
        ({"zone": "CODE", "fichier": "scripts/verifier-doc.py", "extrait": "C03 : 0 placeholder (TODO/XXX/undefined/NaN/待补充)"}, "METHODE_ARBITRE"),
        ({"zone": "CODE", "fichier": "scripts/legacy.py", "extrait": "# TODO vrai marqueur cité sans délimiteur"}, "OPEN"),
        # Règles Task 32 (plan courant — auto-référence item→action)
        ({"fichier": "plan-task99-x.md", "extrait": "# Plan Task 99 — Pendences restantes + différés consignés"}, "DOC_METHODE"),
        ({"fichier": "plan-task99-x.md", "extrait": "- **Directive** (trace 1a…) : « exécutes les pendences restantes »"}, "DOC_METHODE"),
        ({"fichier": "plan-task99-x.md", "extrait": "| D001 | PM corpus en retard (R2) | différé réel | G1 : cascade KO-L004 |"}, "DOC_METHODE"),
        ({"fichier": "plan-task99-x.md", "extrait": "| D005 | items plateforme | PLATEFORME_NON_KB | §0 à jour — rien à corriger |"}, "DOC_METHODE"),
        ({"fichier": "plan-task99-x.md", "extrait": "- **G4** Consignation worklog ×2 + commit + push + rapport rapport-task99-pendances.md"}, "DOC_METHODE"),
        ({"fichier": "plan-task99-x.md", "extrait": "| X | pendance réelle | EN ATTENTE — aucune action ce tour |"}, "OPEN"),
        # Règles Task 38 (régénération STEP — faux positifs réels du re-scan frais : worklog 18:40 + brouillon)
        ({"fichier": "worklog.md", "extrait": "## [2026-12-04 18:40 Europe/Paris] Task 37 — gen-plan (step) : correct-work + différés + PUSH miroir — session web-92d3e6e0"}, "METHODE"),
        ({"fichier": "worklog.md", "extrait": "- E8 : answer-key-checker 16/16 ALL PASS + check_plan_protocol P1-P5 — PLAN-AFFICHE (fenêtre native TodoWrite ouverte, mise à jour à chaque fin de groupe)."}, "METHODE"),
        ({"fichier": "worklog.md", "extrait": "- correct-work (projet) : verifier_cw_task37.py 10/10 PASS — VERDICT GLOBAL PASS → 0 finding frais, aucune erreur non-bloquante à corriger."}, "METHODE"),
        ({"fichier": "worklog.md", "extrait": "- Différés consignés — traitement :"}, "METHODE"),
        ({"fichier": "worklog.md", "extrait": "- pendance réelle restée sans correctif ce tour (aucune décision)"}, "OPEN"),
        ({"fichier": "plan-task38-regeneration-step-cw-differes-push.md", "extrait": "- decision: \"D003\" — recalibrage du scanner task101"}, "METHODE_ARBITRE"),
    ]
    for item, expected in adj_cases:
        got = adjudiquer(item)
        if got != expected:
            failures.append({"texte": item["fichier"], "attendu": expected, "obtenu": got})
    # Zones dynamiques (Task 115) : _latest résout hôte d'abord puis dépôt (mtime décroissant)
    import tempfile
    import time
    global ZONE_DL_HOTE, ZONE_DL_DEPOT  # noqa: PLW0603 — swap de test restauré en finally
    with tempfile.TemporaryDirectory() as td:
        hote = Path(td) / "h"
        miroir = Path(td) / "r"
        for dossier in (hote, miroir):
            dossier.mkdir()
        (miroir / "plan-a.md").write_text("A", encoding="utf-8")
        time.sleep(0.02)
        (hote / "plan-b.md").write_text("B", encoding="utf-8")
        ancien_h, ancien_r = ZONE_DL_HOTE, ZONE_DL_DEPOT
        try:
            ZONE_DL_HOTE, ZONE_DL_DEPOT = hote, miroir
            got = [p.name for p in _latest("plan-*.md", 5)]
            if got != ["plan-b.md"]:
                failures.append({"texte": "_latest hôte épuise la sélection", "attendu": ["plan-b.md"], "obtenu": got})
            ZONE_DL_HOTE = Path(td) / "inexistant"
            got2 = [p.name for p in _latest("plan-*.md", 5)]
            if got2 != ["plan-a.md"]:
                failures.append({"texte": "_latest repli dépôt", "attendu": ["plan-a.md"], "obtenu": got2})
        finally:
            ZONE_DL_HOTE, ZONE_DL_DEPOT = ancien_h, ancien_r
    report = {"selftest": "PASS" if not failures else "FAIL", "echecs": failures,
              # +2 F4 (liquidées/verdict) +2 F5 (CLÔTURÉS + priorité OWNER_RX)
              "nb_cas": len(cases) + 7 + len(adj_cases) + 4}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    report = run_scan()
    out = HOST / "download" / "task101-differes-report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("task", "verdict", "nb_total_marqueurs", "comptages_par_classe")}, ensure_ascii=False, indent=2))
    print(f"rapport: {out}")
    sys.exit(0 if report["verdict"] == "0_DIFFERE_CORRECTABLE" else 2)
