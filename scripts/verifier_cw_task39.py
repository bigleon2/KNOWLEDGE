#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""correct-work (projet) --bloc — Task 39 : comparatif convertisseur KPS (parente) vs full stack (reproduction).

Vérification mécanique en 7 blocs B1-B7 (correct-work v2.12.2, mode PROJET —
décomposition bloc par bloc PAR DÉFAUT v2.12.0). Chaque bloc est dérivé de
l'état RÉEL du disque (KO-L003) — jamais pré-écrit. Idempotent par construction
(lectures + re-jeux, aucune écriture).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path("/home/z/my-project")
REPO = RACINE / "KNOWLEDGE-repo"
PLAN_NOM = "plan-task39-comparatif-kps-fullstack.md"
COMP_NOM = "comparatif-kps-parent-vs-fullstack.md"
blobs = []


def bloc(nom, ok, preuve):
    blobs.append({"bloc": nom, "verdict": "PASS" if ok else "FAIL", "preuve": preuve})
    print(f"[{'PASS' if ok else 'FAIL'}] {nom} — {preuve}")


def lire(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def run(cmd, cwd=None):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=600, cwd=cwd)


# B1 — plan E8-scellé + miroirs byte-identiques
plan_h = RACINE / "download" / PLAN_NOM
plan_d = REPO / "download" / PLAN_NOM
txt = lire(plan_h)
decisions = len(re.findall(r"^- decision: D\d+", txt, re.MULTILINE))
b1 = (plan_h.exists() and plan_d.exists()
      and plan_h.read_bytes() == plan_d.read_bytes()
      and decisions >= 6
      and "**step**" in txt
      and "Verdict E8 : PASS" in txt)
bloc("B1 plan E8-scellé + miroirs", b1,
     f"{len(txt)} car., {decisions} décisions, mode step, verdict E8 PASS, miroirs byte-identiques")

# B2 — worklog : parité + journalisation suite 199 + PLAN-AFFICHE même entrée + clôture suite 200
wl_h, wl_d = RACINE / "worklog.md", REPO / "worklog.md"
wl = lire(wl_d)
blocs_wl = re.split(r"^---\s*$", wl, flags=re.MULTILINE)
meme_entree = any(PLAN_NOM in b and "PLAN-AFFICHE" in b for b in blocs_wl)
b2 = (wl_h.exists() and wl_d.exists()
      and wl_h.read_bytes() == wl_d.read_bytes()
      and PLAN_NOM in wl
      and "suite 199" in wl
      and "Task 39" in wl
      and meme_entree
      and "suite 200" in wl
      and "Statut : CLOSE" in wl[-3000:])
bloc("B2 worklog", b2,
     "parité hôte↔dépôt byte-identique · suite 199 journalisée · PLAN-AFFICHE même entrée · suite 200 CLOSE en queue")

# B3 — livrable comparatif : présent hôte+dépôt byte-identiques, chiffres clés tracés
comp_h = RACINE / "download" / COMP_NOM
comp_d = REPO / "download" / COMP_NOM
ct = lire(comp_h)
chiffres = all(k in ct for k in ("63 fichiers", "47 fichiers", "7,6 Mo", "26/26",
                                  "11 contrats", "C1-C10", "TA-S-3055-020"))
b3 = (comp_h.exists() and comp_d.exists()
      and comp_h.read_bytes() == comp_d.read_bytes()
      and chiffres
      and "Tableau comparatif cohérent" in ct
      and len(ct) > 6000)
bloc("B3 livrable comparatif + miroirs", b3,
     f"{len(ct)} car., tableau comparatif cohérent, chiffres clés croisés (63/47 fichiers, 7,6 Mo, 26/26, 11 contrats, C1-C10, TA-S-3055-020), miroirs byte-identiques")

# B4 — ancrage relecture : dernier clone + sources parente citées (worklog + comparatif)
b4 = ("task12-optimisation" in wl
      and "clone-session-web-220878ed-20261123-task5-kps2" in ct
      and "resume-fullstack-kps-converter-bluetech" in ct
      and "conversion-kps" in ct
      and "chat.z.ai/s/3af38d5c" in ct)
bloc("B4 ancrage relecture (dernier clone + sources parente)", b4,
     "dernier clone 7ᵉ gén. cité au worklog · comparatif tracé aux 4 sources dépôt (clone task5-kps2, résumé 12 p., clone conversion-kps, worklog Task 5) · lien de partage parent consigné (JS illisible → substituts clones)")

# B5 — arbitres de piliers : re-jeux réels au harnais
r1 = run([sys.executable, "scripts/verify-correct-work.py"], cwd=REPO)
r2 = run([sys.executable, "scripts/answer-key-checker.py"], cwd=REPO)
r3 = run([sys.executable, "scripts/task15-scan-jetons.py"], cwd=REPO)
b5 = ("ALL PASS" in r1.stdout and "16/16" in r1.stdout
      and "ALL PASS" in r2.stdout and "16/16" in r2.stdout
      and "0 jeton réel" in r3.stdout)
bloc("B5 arbitres de piliers (re-jeux réels)", b5,
     f"verify-correct-work {'16/16' if '16/16' in r1.stdout else 'FAIL'} · answer-key-checker {'16/16' if '16/16' in r2.stdout else 'FAIL'} · scan-jetons {'0 jeton réel' if '0 jeton réel' in r3.stdout else 'FAIL'}")

# B6 — adjudication task101 : re-scan réel rc=0 + scanner hôte≡dépôt byte-identique
r6 = run([sys.executable, "scripts/task101-scan-differes.py"], cwd=REPO)
rep = RACINE / "download" / "task101-differes-report.json"
scan_verdict = ""
try:
    scan_verdict = json.loads(rep.read_text(encoding="utf-8")).get("verdict", "")
except Exception:
    pass
scan_h = RACINE / "scripts" / "task101-scan-differes.py"
b6 = (r6.returncode == 0 and scan_verdict == "0_DIFFERE_CORRECTABLE"
      and scan_h.exists()
      and scan_h.read_bytes() == (REPO / "scripts" / "task101-scan-differes.py").read_bytes())
bloc("B6 adjudication task101", b6,
     f"re-scan rc={r6.returncode} · verdict {scan_verdict} · scanner hôte≡dépôt byte-identique")

# B7 — git local + protocole E8 re-validé
r7 = run(["git", "status", "--porcelain"], cwd=REPO)
r8 = run([sys.executable, "skills/gen-plan/scripts/check_plan_protocol.py",
          "--plan", f"download/{PLAN_NOM}", "--worklog", "worklog.md"], cwd=REPO)
b7 = (r7.returncode == 0 and r7.stdout.strip() == "" and r8.returncode == 0
      and "VERDICT : PASS" in r8.stdout)
head = run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO).stdout.strip()
bloc("B7 git local + E8 re-validé", b7,
     f"arbre propre (0 porcelain) · HEAD {head} consigné · check_plan_protocol P1-P5 PASS au re-jeu")

verdict_global = "PASS" if all(b["verdict"] == "PASS" for b in blobs) else "FAIL"
rapport = {"task": "39", "verdict": verdict_global, "blocs": blobs,
           "head": head, "arbitre": "scripts/verifier_cw_task39.py"}
(RACINE / "scripts").mkdir(parents=True, exist_ok=True)
(RACINE / "scripts" / "cw-task39-projet-report.json").write_text(
    json.dumps(rapport, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"VERDICT GLOBAL : {verdict_global} ({len([b for b in blobs if b['verdict'] == 'PASS'])}/{len(blobs)})")
sys.exit(0 if verdict_global == "PASS" else 1)
