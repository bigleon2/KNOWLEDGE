#!/usr/bin/env python3
"""
⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
"""

"""certification complète de l'écosystème — orchestrateur des 5 arbitres.

Session B7 : codification en une commande unique de la chaîne de certification
gen-plan:correct-work(projet) exécutée manuellement dans les sessions B5-B9
(chaque session relançait les 5 arbitres puis consolidait les verdicts à la main).

Arbitres orchestrés (ordre canonique du worklog, chemins relatifs à __file__ —
fonctionne dans le sandbox comme dans le véhicule de publication) :
  1. verify-cross.py — axes 1-6, mode défaut (source = skills/ + registre KB)
  2. verify-cross.py --mode correct-work — checks 7-8 (KB + frontmatter métier)
  3. skills/correct-work/scripts/verify-correct-work.py — v2.5.1 (calibré B1)
  4. check-ecosysteme-integrity.py — corpus, miroir, KB, evals (34 checks)
  5. test-coherence-interactions.py — interactions + §11b clone de référence
     (BASE codée en dur vers le sandbox, création B5 : teste le contenu source,
     identique au véhicule par construction de l'overlay rsync)

Option --environnement : pré-vol supplémentaire — clone de référence (legs
/tmp/KNOWLEDGE_CHECK B5+ ou knowledgerepo/ local), état du véhicule de
publication (legs /tmp/KNOWLEDGE_PUSH ou push-vehicle/ local), HEAD distant
(git ls-remote anonyme). Dégradé en ATTENTION (jamais en échec) si le réseau
ou les chemins sont indisponibles : le verdict consolidé ne dépend que des
5 arbitres.

Recalibrage Task 14 (2026-10-02, correct-work PROJET) : (1) le parseur
verify-cross attendait le format B4-B7 (« FAIL : M ») alors que verify-cross
sort depuis B8+ « ERRORS : E » — NON PARSÉ systématique, drift KO-L004 jamais
resorbé ; (2) doctrine de verdure alignée sur la lignée du dépôt (42c2a41 :
« PASS AVEC RÉSERVES » accepté) — un arbitre est vert s'il n'a AUCUN échec,
les avertissements (réserves documentées) sont rapportés au verdict consolidé.

Option --verbose : affiche la sortie complète de chaque arbitre (sinon, la
sortie complète n'est affichée que pour un arbitre en échec, à des fins de
diagnostic).

Rapport : scripts/certification-report.json — déterministe (aucun
horodatage, clés triées) pour préserver la propriété « drift zéro » des
artefacts démontrée en Task 9 (rsync -rcn vide après régénération).

Code retour : 0 si et seulement si les 5 arbitres sont verts.
Utilisation :
  python3 scripts/certification-complete.py
  python3 scripts/certification-complete.py --environnement [--verbose]
"""

import json
import re
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
BASE_DIR = SCRIPTS.parent
RAPPORT = SCRIPTS / "certification-report.json"

# Chemins d'environnement (option --environnement) — dynamisés Task 14 :
# priorité aux clones/véhicule de l'écosystème local, legs /tmp B5+ en repli.
CANDIDATS_CLONE_REF = [BASE_DIR / "knowledgerepo", Path("/tmp/KNOWLEDGE_CHECK")]
CANDIDATS_VEHICULE = [BASE_DIR / "push-vehicle", Path("/tmp/KNOWLEDGE_PUSH")]
DEPOT_DISTANT = "https://github.com/bigleon2/KNOWLEDGE.git"


def premier_existant(candidats):
    """Premier chemin existant de la liste (ou None)."""
    return next((c for c in candidats if c.is_dir()), None)

MODE_ENV = "--environnement" in sys.argv
MODE_VERBOSE = "--verbose" in sys.argv


def dernier_rapport_correct_work():
    """Dernier rapport correct-work PROJET (invariant dynamique KO-L003, Task 22) :
    l'arbitre verify-correct-work.py exige un chemin de rapport — l'agrégateur
    dérive le plus récent du download/ réel au lieu d'un chemin figé."""
    cands = sorted((BASE_DIR / "download").glob("rapport-correct-work-*.md"))
    return str(cands[-1]) if cands else None


_CW = [sys.executable, str(BASE_DIR / "skills" / "correct-work" / "scripts" / "verify-correct-work.py")]
_DERNIER_CW = dernier_rapport_correct_work()
if _DERNIER_CW:
    _CW.append(_DERNIER_CW)

ARBITRES = [
    ("verify-cross (axes 1-6)",
     [sys.executable, str(SCRIPTS / "verify-cross.py")],
     "cross_defaut"),
    ("verify-cross (mode correct-work)",
     [sys.executable, str(SCRIPTS / "verify-cross.py"), "--mode", "correct-work"],
     "cross_correct_work"),
    ("verify-correct-work v2.5.1",
     _CW,
     "correct_work"),
    ("check-ecosysteme-integrity",
     [sys.executable, str(SCRIPTS / "check-ecosysteme-integrity.py")],
     "integrite"),
    ("test-coherence-interactions (§11b)",
     [sys.executable, str(SCRIPTS / "test-coherence-interactions.py")],
     "interactions"),
    ("check-tool-routing (Task 22, D006)",
     [sys.executable, str(SCRIPTS / "check-tool-routing.py")],
     "routage"),
]


def dernier(pattern, texte):
    """Dernière occurrence du pattern (les RESUME terminent la sortie)."""
    trouves = re.findall(pattern, texte)
    return trouves[-1] if trouves else None


def extraire(cle, sortie):
    """(pass, total, échecs, avertissements, verdict brut) du RESUME/BILAN de l'arbitre.

    Formats stables observés B4-B9 (les libellés générateur suivent les
    conventions de session documentées au worklog) :
      verify-cross        : B4-B7 « PASS : N » / « FAIL : M » / « VERDICT : ... »
                           puis B8+ « Vérifications : N » / « WARNINGS : W » /
                           « ERRORS : E » / « Score de conformité » (Task 14)
      verify-correct-work : « PASS  : N/N » / « FAIL  : M/N » / « VERDICT : ... »
      check-ecosystème    : « === RESUME : N/N PASS, M FAIL === »
      interactions        : « BILAN : N PASS / W WARN / M FAIL — N checks »
    """
    if cle in ("cross_defaut", "cross_correct_work"):
        p = dernier(r"PASS\s*:\s*(\d+)", sortie)
        f = dernier(r"FAIL\s*:\s*(\d+)", sortie)
        e = dernier(r"ERRORS?\s*:\s*(\d+)", sortie)
        w = dernier(r"WARNINGS?\s*:\s*(\d+)", sortie)
        t = dernier(r"V[ée]rifications\s*:\s*(\d+)", sortie)
        v = dernier(r"VERDICT\s*:\s*(.+)", sortie)
        if p is None or (f is None and e is None):
            return 0, 0, 1, 0, "NON PARSÉ"
        pass_ = int(p)
        echecs = int(f) if f is not None else int(e)
        avert = int(w) if w is not None else 0
        total = int(t) if t is not None else pass_ + echecs + avert
        if echecs:
            verdict = "FAIL"
        elif avert == 0 and pass_ == total:
            verdict = "ALL PASS"
        else:
            verdict = f"PASS AVEC RÉSERVES ({avert} avertissement(s))"
        return pass_, total, echecs, avert, (verdict if not v else (v.strip() if "VERDICT" in (v or "") else verdict))

    if cle == "correct_work":
        p = dernier(r"PASS\s*:\s*(\d+)/(\d+)", sortie)
        f = dernier(r"FAIL\s*:\s*(\d+)/(\d+)", sortie)
        v = dernier(r"VERDICT\s*:\s*(.+)", sortie)
        if p is None:
            return 0, 0, 1, 0, "NON PARSÉ"
        pass_, total = int(p[0]), int(p[1])
        echecs = int(f[0]) if f else total - pass_
        return pass_, total, echecs, 0, (v.strip() if v else "ABSENT")

    if cle == "routage":
        p = len(re.findall(r"\[N[12] PASS\]", sortie))
        f = len(re.findall(r"\[N[12] FAIL\]", sortie))
        v = dernier(r"VERDICT\s*:\s*(.+)", sortie)
        if p == 0 and f == 0:
            return 0, 0, 1, 0, "NON PARSÉ"
        return p, p + f, f, 0, (v.strip() if v else "ABSENT")

    if cle == "integrite":
        m = dernier(r"(\d+)/(\d+)\s*PASS,\s*(\d+)\s*FAIL", sortie)
        if m is None:
            return 0, 0, 1, 0, "NON PARSÉ"
        pass_, total, echecs = int(m[0]), int(m[1]), int(m[2])
        verdict = "ALL PASS" if (echecs == 0 and pass_ == total) else "FAIL"
        return pass_, total, echecs, 0, verdict

    m = dernier(r"BILAN\s*:\s*(\d+)\s*PASS\s*/\s*(\d+)\s*WARN\s*/\s*(\d+)\s*FAIL", sortie)
    v = dernier(r"VERDICT\s*:\s*(.+)", sortie)
    if m is None:
        return 0, 0, 1, 0, "NON PARSÉ"
    pass_, avert, echecs = int(m[0]), int(m[1]), int(m[2])
    return pass_, pass_ + avert + echecs, echecs, avert, (v.strip() if v else "ABSENT")


def est_vert(cle, pass_, total, echecs, avert, verdict):
    """Critère de verdure par arbitre (recalibré Task 14, doctrine 42c2a41 :
    vert s'il n'y a AUCUN échec ; les réserves/avertissements sont tolérées
    — elles documentent des états hérités — et rapportées au verdict consolidé).
    « ALL PASS » / « PASS STRICT » restent l'idéal affiché dans le verdict."""
    if cle == "integrite":
        return echecs == 0 and pass_ == total
    return echecs == 0


def lancer_arbitre(nom, commande, cle):
    """Exécute un arbitre, parse son bilan, renvoie l'entrée de rapport."""
    print(f"--- {nom} ---")
    try:
        proc = subprocess.run(commande, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=900)
        sortie = (proc.stdout or "") + (proc.stderr or "")
    except subprocess.TimeoutExpired:
        print("  [ÉCHEC] ERREUR D'EXÉCUTION (timeout 900 s)")
        return {"nom": nom, "cle": cle, "pass": 0, "total": 0, "echecs": 1,
                "avertissements": 0, "verdict": "ERREUR D'EXÉCUTION (timeout)",
                "vert": False}

    pass_, total, echecs, avert, verdict = extraire(cle, sortie)
    vert = est_vert(cle, pass_, total, echecs, avert, verdict)
    if MODE_VERBOSE or not vert:
        print(sortie.rstrip())
    etat = "OK" if vert else "ÉCHEC"
    print(f"  [{etat}] {verdict} ({pass_}/{total} — {echecs} échec, {avert} avertissement)")
    return {"nom": nom, "cle": cle, "pass": pass_, "total": total,
            "echecs": echecs, "avertissements": avert, "verdict": verdict,
            "vert": vert}


def git(*args, cwd=None, timeout=30):
    return subprocess.run(["git", *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=timeout, cwd=cwd)


def verifier_environnement():
    """Pré-vol B9 : clone §11b pristine, véhicule, HEAD distant (anonyme).

    Renvoie [(libellé, statut 'OK'/'ATTENTION'/'INFO', détail)] — jamais
    comptabilisé dans le verdict consolidé (dégradation en ATTENTION).
    """
    notes = []

    # 1. Clone de référence (dynamisé Task 14 : knowledgerepo/ local ou legs /tmp)
    clone_ref = premier_existant(CANDIDATS_CLONE_REF)
    if clone_ref is not None:
        tete = git("rev-parse", "HEAD", cwd=str(clone_ref))
        statut = git("status", "--porcelain", cwd=str(clone_ref))
        propre = statut.returncode == 0 and statut.stdout.strip() == ""
        court = tete.stdout.strip()[:7] if tete.returncode == 0 else "?"
        ok = propre
        detail = f"HEAD {court}" + (", 0 fichier modifié" if propre else ", fichiers modifiés")
        notes.append((f"clone de référence ({clone_ref.name}/)",
                      "OK" if ok else "ATTENTION", detail))
    else:
        notes.append(("clone de référence",
                      "INFO", "absent de cet environnement (§11b non vérifiable)"))

    # 2. Véhicule de publication (dynamisé Task 14 : push-vehicle/ local ou legs /tmp)
    tete_vehicule = None
    vehicule = premier_existant(CANDIDATS_VEHICULE)
    if vehicule is not None:
        tete = git("rev-parse", "HEAD", cwd=str(vehicule))
        statut = git("status", "--porcelain", cwd=str(vehicule))
        propre = statut.returncode == 0 and statut.stdout.strip() == ""
        tete_vehicule = tete.stdout.strip() if tete.returncode == 0 else None
        court = tete_vehicule[:7] if tete_vehicule else "?"
        notes.append((f"véhicule de publication ({vehicule.name}/)",
                      "OK" if propre else "ATTENTION",
                      f"HEAD {court}, statut " + ("propre" if propre else "sale")))
    else:
        notes.append(("véhicule de publication",
                      "INFO", "absent de cet environnement"))

    # 3. HEAD distant (anonyme — aucun jeton requis ni utilisé)
    try:
        r = git("ls-remote", DEPOT_DISTANT, "refs/heads/main", timeout=30)
        if r.returncode == 0 and r.stdout.strip():
            tete_distante = r.stdout.split()[0]
            if tete_vehicule:
                synchronise = tete_distante == tete_vehicule
                notes.append(("dépôt distant (ls-remote anonyme)",
                              "OK" if synchronise else "ATTENTION",
                              f"main = {tete_distante[:7]}"
                              + ("" if synchronise else f" (diffère du véhicule {tete_vehicule[:7]})")))
            else:
                notes.append(("dépôt distant (ls-remote anonyme)",
                              "INFO", f"main = {tete_distante[:7]} (véhicule absent, non comparé)"))
        else:
            notes.append(("dépôt distant (ls-remote anonyme)",
                          "ATTENTION", "inaccessible (réseau ?)"))
    except (subprocess.TimeoutExpired, OSError):
        notes.append(("dépôt distant (ls-remote anonyme)",
                      "ATTENTION", "inaccessible (réseau ?)"))

    return notes


def main():
    print("=== CERTIFICATION COMPLÈTE — orchestrateur des 5 arbitres (session B7) ===")
    resultats = [lancer_arbitre(nom, commande, cle) for nom, commande, cle in ARBITRES]
    notes_env = verifier_environnement() if MODE_ENV else []

    verts = sum(1 for r in resultats if r["vert"])
    reserves = sum(r.get("avertissements", 0) for r in resultats)
    if verts == len(ARBITRES) and reserves == 0:
        verdict_global = "CERTIFICATION COMPLÈTE : ALL PASS"
    elif verts == len(ARBITRES):
        verdict_global = (f"CERTIFICATION COMPLÈTE : PASS AVEC RÉSERVES "
                          f"({reserves} avertissement(s), 0 échec)")
    else:
        verdict_global = (f"CERTIFICATION INCOMPLÈTE : "
                          f"{len(ARBITRES) - verts} arbitre(s) en échec")

    print()
    print("=" * 64)
    print("=== RESUME CONSOLIDÉ ===")
    for i, r in enumerate(resultats, 1):
        etat = "OK" if r["vert"] else "ÉCHEC"
        print(f"  [{i}/{len(resultats)}] {r['nom']:<40} "
              f"{r['verdict']} ({r['pass']}/{r['total']}) [{etat}]")
    if notes_env:
        print("  --- environnement (--environnement) : informational, hors verdict ---")
        for libelle, statut, detail in notes_env:
            print(f"  {libelle:<56} [{statut}] {detail}")
    print(f"  VERDICT : {verdict_global} ({verts}/{len(ARBITRES)})")
    print(f"Rapport JSON : scripts/{RAPPORT.name}")

    rapport = {
        "arbitres": resultats,
        "consolide": {
            "arbitres_verts": verts,
            "arbitres_total": len(ARBITRES),
            "verdict": verdict_global,
        },
    }
    if notes_env:
        rapport["environnement"] = [
            {"verifiant": libelle, "statut": statut, "detail": detail}
            for libelle, statut, detail in notes_env
        ]
    RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=2,
                                  sort_keys=True), encoding="utf-8")


    # — P7 (v3.50.0) : marqueur verdict-installation.json (raccourci « à jour ? ») —
    try:
        from datetime import datetime, timezone as _tz
        _marq = RAPPORT.parent / "verdict-installation.json"
        _marq.write_text(json.dumps({
            "date_iso": datetime.now(_tz.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "verdict": verdict_global,
            "certification_verte": verdict_global.startswith("CERTIFICATION COMPLÈTE"),
            "arbitres": [{"nom": r["nom"], "verdict": r["verdict"]} for r in resultats],
        }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    except Exception as _exc:
        print("Marqueur P7 non écrit (non bloquant) :", _exc)

    sys.exit(0 if verts == len(ARBITRES) else 1)


if __name__ == "__main__":
    main()
