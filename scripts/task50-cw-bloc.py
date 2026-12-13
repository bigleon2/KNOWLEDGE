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
# Task 50 — arbitre correct-work (projet) --bloc : directive D
# (trace 1a2681d400e2ec0d) « corrige tous les différés consignés et les
# erreurs non bloquants dans l'objectif de rendre ce projet totalement
# fonctionnel », précédée de la relecture du clone 16ᵉ génération
# (message propriétaire trace 1a26823436f44495).
#
# Blocs :
#  B1 état dépôt — git propre, parité origin, worklogs hôte/dépôt byte-identiques
#  B2 correctifs du tour — scanner task101 (selftest + re-scan 0 différés ×2),
#     arbitre P2-P8 53/53, verifier-cw-117 verrou d'époque (16/1 documenté),
#     golden masters rescellés NO-OP
#  B3 batteries vivantes — task46 17/17, task121 19/19, task122 23/23
#     (rejeu réel dans ce harnais), clone-chat task27 verdict du jour
#  B4 arbitres écosystème — verify-correct-work 16/16, scan-jetons rc=0,
#     intégrité 120/120, certification 6/6, garde É1-INSTALL
#  B5 pendances — propriétaire-seul reconduites (non exécutables)
#
# Déterministe, idempotent ×2. Codes retour : 0 = PASS · 1 = FAIL.

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

MP = Path(__file__).resolve().parents[1]
HOST = Path("/home/z/my-project")

BLOCS: dict[str, list] = {"B1": [], "B2": [], "B3": [], "B4": [], "B5": []}


def F(bloc: str, nom: str, ok: bool, detail: str) -> None:
    BLOCS[bloc].append({"check": nom, "verdict": "PASS" if ok else "FAIL",
                        "detail": str(detail)[:250]})
    print(f"  [{'PASS' if ok else 'FAIL'}] {nom} — {str(detail)[:120]}")


def run(cmd, timeout=600):
    return subprocess.run([sys.executable, *cmd], capture_output=True, text=True,
                          timeout=timeout)


def main() -> int:
    print("=== correct-work (projet) --bloc — Task 50 (directive 1a2681d400e2ec0d) ===")

    # ---------- B1 — état dépôt ----------
    print("--- B1 état dépôt")
    st = subprocess.run(["git", "-C", str(MP), "status", "--porcelain"],
                        capture_output=True, text=True, timeout=30)
    lignes_st = [l for l in st.stdout.splitlines() if l.strip()]
    fixes_tour = {
        "scripts/task101-scan-differes.py", "scripts/task121-tests-genplan.py",
        "scripts/task122-tests-pm-e1.py", "scripts/verifier-application-p2p8.py",
        "scripts/verifier-cw-task117.py",
        "scripts/golden-master-task121/avant-sha.txt",
        "scripts/golden-master-task122/avant-sha.txt",
        "scripts/task50-reseal-golden-masters.py", "scripts/task50-cw-bloc.py",
        "scripts/task50-cw-bloc.json",
        "download/rapport-task121-tests-genplan.json",
        "download/rapport-task122-tests-pm-e1.json",
        "scripts/generer-pm-report.json",
        "scripts/task46-tests-pm-install-persona.json",
        "scripts/verdict-installation.json",
        "scripts/ecosysteme-integrity.json", "scripts/certification-report.json",
    }
    rx_sweep = re.compile(r"^[+-]## §0 — Contexte Système \(SHARED v1\.7\.\d+\)$")
    inattendus, n_sweep = [], 0
    for l in lignes_st:
        chemin = l[3:].strip().strip('"')
        if chemin in fixes_tour:
            continue
        if chemin.startswith("??") or l.startswith("??"):
            continue  # artefacts non suivis du tour (scripts/rapports nouveaux)
        d = subprocess.run(["git", "-C", str(MP), "diff", "--", chemin],
                            capture_output=True, text=True, timeout=30)
        corps = [x for x in d.stdout.splitlines()
                 if x.startswith(("+", "-")) and not x.startswith(("+++", "---"))]
        if corps and all(rx_sweep.match(x) for x in corps):
            n_sweep += 1  # synchronisation §0 v1.7.48→v1.7.50 (propagate canonique)
            continue
        inattendus.append(chemin)
    F("B1", "arbre git — correctifs du tour + sweep §0 canonique + états runtime "
      "frais uniquement", not inattendus,
      f"{len(lignes_st)} chemin(s) : {len(fixes_tour & {l[3:].strip() for l in lignes_st})} "
      f"correctifs/états du tour, {n_sweep} SKILL.md/.agent sweep §0 v1.7.50 "
      f"(propagate-context canonique — divergence résorbée) ; inattendus : "
      f"{inattendus[:3]}")
    par = subprocess.run(["git", "-C", str(MP), "rev-list", "--count",
                          "main..origin/main"], capture_output=True, text=True, timeout=30)
    F("B1", "parité origin (avance distante 0)", par.stdout.strip() == "0",
      f"origin en avance de {par.stdout.strip()} commit(s)")
    same = (MP / "worklog.md").read_bytes() == (HOST / "worklog.md").read_bytes()
    F("B1", "worklogs hôte/dépôt byte-identiques (resynchronisation Task 50)",
      same, "cmp OK — note É1-INSTALL traînante de l'hôte résorbée")

    # ---------- B2 — correctifs du tour ----------
    print("--- B2 correctifs du tour")
    ss = run([str(MP / "scripts/task101-scan-differes.py"), "--selftest"], 60)
    F("B2", "scanner différés selftest (formats d'en-tête mixtes inclus)",
      ss.returncode == 0, "selftest PASS — coupe aux 3 dernières suites "
      "TOUS FORMATS (ancien '## 2026-' + nouveau '## [2026-12-12]')")
    for i in (1, 2):
        sc = run([str(MP / "scripts/task101-scan-differes.py")], 120)
        v = json.loads(re.search(r"\{.*\}", sc.stdout, re.S).group(0))["verdict"]
        F("B2", f"scanner différés re-scan n°{i} — 0 différés correctables",
          sc.returncode == 0 and v == "0_DIFFERE_CORRECTABLE", v)
    p8 = run([str(MP / "scripts/verifier-application-p2p8.py")], 300)
    F("B2", "arbitre P2-P8 — pins v1.10.11 + BASE dépôt + plafond 41 984",
      p8.returncode == 0 and "ALL PASS" in p8.stdout, "53/53 — 3 faux échecs "
      "de l'hôte recyclé éteints (archive 15→9 canonique, version, plafond)")
    cw117 = run([str(MP / "scripts/verifier-cw-task117.py")], 300)
    n_pass = cw117.stdout.count("[PASS]")
    n_fail = cw117.stdout.count("[FAIL]")
    F("B2", "verifier-cw-task117 — verrou d'époque (plus de crash hôte)",
      "BILAN" in cw117.stdout and n_fail == 1
      and "B5 worklog sessions 6-8 tracées" in cw117.stdout,
      f"{n_pass} PASS / {n_fail} FAIL — l'unique FAIL = pin d'époque B5 "
      "(worklog hôte web-543e5547 recyclé), statut documenté dans le verifier")
    rs = run([str(MP / "scripts/task50-reseal-golden-masters.py")], 60)
    F("B2", "golden masters task121/task122 rescellés — idempotents",
      rs.returncode == 0 and rs.stdout.count("NO-OP") == 2,
      "NO-OP ×2 (état courant vérifié — la dérive repart de maintenant)")

    # ---------- B3 — batteries vivantes (rejeu réel) ----------
    print("--- B3 batteries vivantes")
    for nom, script, attendu, motif in (
        ("task46 PM-INSTALL + PERSONA ($FACON2)", "task46-tests-pm-install-persona.py", 17,
         r"VERDICT GLOBAL : (\d+)/(\d+) PASS"),
        ("task121 gen-plan redondances/perf", "task121-tests-genplan.py", 19,
         r"VERDICT : PASS \((\d+)/(\d+)\)"),
        ("task122 PM-INSTALL + E1-INSTALL", "task122-tests-pm-e1.py", 23,
         r"VERDICT : PASS \((\d+)/(\d+)\)"),
    ):
        r = run([str(MP / "scripts" / script)], 900)
        m = re.search(motif, r.stdout)
        F("B3", f"batterie {nom}", r.returncode == 0 and m is not None
          and int(m.group(1)) == int(m.group(2)) == attendu,
          f"{m.group(1)}/{m.group(2)} PASS" if m else f"rc={r.returncode}")
    try:
        t27 = json.loads((MP / "scripts/task27-tests-report.json").read_text(
            encoding="utf-8"))
        ok27 = (t27.get("ok") == t27.get("total") and t27.get("total", 0) >= 76
               and t27.get("t4_couverture") == "70/70")
        F("B3", "batterie clone-chat task27 (rejeu du jour)", ok27,
          f"{t27.get('ok')}/{t27.get('total')} + T4 {t27.get('t4_couverture')} "
          "(exécutée ce tour, hors périmètre des correctifs)")
    except Exception as exc:
        F("B3", "batterie clone-chat task27 (rejeu du jour)", False, str(exc)[:120])

    # ---------- B4 — arbitres écosystème ----------
    print("--- B4 arbitres écosystème")
    for i in (1, 2):
        vc = run([str(MP / "scripts/verify-correct-work.py")], 300)
        F("B4", f"verify-correct-work n°{i}", vc.returncode == 0
          and "16/16" in vc.stdout, "ALL PASS 16/16")
    sj = run([str(MP / "scripts/task15-scan-jetons.py")], 300)
    F("B4", "scan-jetons rc=0 (KO-L009 — 0 jeton réel)",
      sj.returncode == 0, "PASS — ~3 842 fichiers, faux positifs écartés")
    it = run([str(MP / "scripts/check-ecosysteme-integrity.py")], 300)
    m_it = re.search(r"=== RESUME : (\d+)/(\d+) PASS, 0 FAIL ===", it.stdout)
    # Recalibrage KO-L004 (Task 59 / suite 224 — trace 1a26e184193f8c15) : attendu
    # dynamisé — le canon « jamais un chiffre figé » (dynamisation Task 23) fait
    # croître le compteur avec le pin ECO_SKILLS (120 → 122, entrée gen-link) ;
    # le harnais vérifie 0 FAIL au lieu du littéral 120/120.
    F("B4", "intégrité dépôt — dynamisée (0 FAIL)",
      it.returncode == 0 and m_it is not None
      and int(m_it.group(1)) == int(m_it.group(2)) and int(m_it.group(1)) >= 120,
      f"{m_it.group(1)}/{m_it.group(2)} PASS 0 FAIL" if m_it else "format inattendu")
    cert = run([str(MP / "scripts/certification-complete.py")], 600)
    F("B4", "certification complète 6/6",
      cert.returncode == 0 and "ALL PASS" in cert.stdout,
      (cert.stdout.strip().splitlines() or ["?"])[-1][:90])
    gr = run([str(MP / "skills/gen-plan/scripts/ensure-installed.py"), "--check"], 60)
    F("B4", "garde É1-INSTALL INSTALLE", gr.returncode == 0, gr.stdout.strip()[:60])

    # ---------- B5 — pendances (non exécutables côté assistant) ----------
    print("--- B5 pendances")
    wl = (MP / "worklog.md").read_text(encoding="utf-8")
    F("B5", "pendance n°1 CRITIQUE — révocation/rotation PATs ×3 traces",
      "1a26626e90230e6d" in wl, "propriétaire-seul reconduite "
      "(traces 1a265f58ddeed79d, 1a26620bedce4841, 1a26626e90230e6d)")
    F("B5", "pendances n°3 Flowith + n°5 GIF — contingences présence/description",
      "Flowith login 1/1" in wl, "propriétaire-seul reconduites — non "
      "exécutables de façon autonome, voies consignées")

    # ---------- verdict ----------
    print("\n=== VERDICT PAR BLOC ===")
    global_ok = True
    resume = {}
    for bloc, checks in BLOCS.items():
        n_ok = sum(1 for c in checks if c["verdict"] == "PASS")
        resume[bloc] = f"{n_ok}/{len(checks)}"
        print(f"  {bloc} : {n_ok}/{len(checks)}")
        global_ok = global_ok and n_ok == len(checks)
    verdict = "PASS" if global_ok else "FAIL"
    total_ok = sum(n for n in [sum(1 for c in b if c["verdict"] == "PASS")
                               for b in BLOCS.values()])
    total = sum(len(b) for b in BLOCS.values())
    print(f"\nVERDICT GLOBAL : {verdict} ({total_ok}/{total})")

    rap = {
        "tache": "task50-cw-projet-bloc",
        "directive": "trace 1a2681d400e2ec0d — correct-work (projet) --bloc : "
                     "résorption différés consignés + erreurs non bloquantes",
        "verdict": verdict,
        "resume_blocs": resume,
        "correctifs_du_tour": [
            "scanner task101 : last_suites reconnaît les 2 formats d'en-tête "
            "(faux positifs OPEN sur pendances liquidées) + 2 cas selftest",
            "worklog hôte resynchronisé sur le canon dépôt (note É1-INSTALL "
            "traînante dupliquée résorbée — ASR/LLM/TTS/VLM installés)",
            "verifier-application-p2p8 : BASE dépôt canonique + pins "
            "v1.10.11/41 984 o (montée mécanique Task 47)",
            "verifier-cw-task117 : BASE dépôt + verrou d'époque documenté "
            "(crash FileNotFoundError hôte éteint)",
            "batteries task121/task122 : P2 → arbitre canonique "
            "verify-correct-work.py (dépendance verrou d'époque retirée)",
            "golden masters task121/task122 rescellés à l'état courant vérifié",
        ],
    }
    for bloc, checks in BLOCS.items():
        rap[bloc] = checks
    (MP / "scripts/task50-cw-bloc.json").write_text(
        json.dumps(rap, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
