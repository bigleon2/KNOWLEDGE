#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""correct-work (projet) --bloc — Task 38 : régénération STEP du plan d'actions.

Vérification mécanique en 8 blocs B1-B8 (correct-work v2.12.2, mode PROJET —
décomposition bloc par bloc PAR DÉFAUT v2.12.0). Chaque bloc est dérivé de
l'état RÉEL du disque (KO-L003) — jamais pré-écrit.
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import json
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path("/home/z/my-project")
REPO = RACINE / "KNOWLEDGE-repo"
PLAN_NOM = "plan-task38-regeneration-step-cw-differes-push.md"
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

# B2 — worklog : parité + journalisation + PLAN-AFFICHE même entrée
wl_h, wl_d = RACINE / "worklog.md", REPO / "worklog.md"
wl = lire(wl_d)
blocs_wl = re.split(r"^---\s*$", wl, flags=re.MULTILINE)
meme_entree = any(PLAN_NOM in b and "PLAN-AFFICHE" in b for b in blocs_wl)
b2 = (wl_h.exists() and wl_d.exists()
      and wl_h.read_bytes() == wl_d.read_bytes()
      and PLAN_NOM in wl
      and "suite 197" in wl
      and "Task 38" in wl
      and meme_entree)
bloc("B2 worklog parité + journalisation + PLAN-AFFICHE", b2,
     "parité hôte/dépôt, suite 197, plan journalisé, PLAN-AFFICHE même entrée")

# B3 — écosystème : garde + arbitres de piliers (re-jeux frais)
r_garde = run([sys.executable, str(REPO / "skills/gen-plan/scripts/ensure-installed.py"), "--check"])
garde_ok = r_garde.returncode == 0 and '"verdict": "INSTALLE"' in r_garde.stdout
r_cw = run([sys.executable, str(REPO / "skills/correct-work/scripts/verify-correct-work.py")], cwd=REPO)
cw_ok = r_cw.returncode == 0 and "16/16" in r_cw.stdout and "ALL PASS" in r_cw.stdout
r_ak = run([sys.executable, str(REPO / "scripts/answer-key-checker.py")], cwd=REPO)
ak_ok = r_ak.returncode == 0 and "16/16" in r_ak.stdout and "ALL PASS" in r_ak.stdout
bloc("B3 écosystème garde + arbitres 16/16 ×2", garde_ok and cw_ok and ak_ok,
     f"É1-INSTALL rc={r_garde.returncode} ; verify-correct-work {'16/16' if cw_ok else 'FAIL'} ; "
     f"answer-key-checker {'16/16' if ak_ok else 'FAIL'}")

# B4 — adjudication task101 : selftest + re-scan + parité scanner
r_st = run([sys.executable, str(REPO / "scripts/task101-scan-differes.py"), "--selftest"], cwd=REPO)
st_ok = r_st.returncode == 0 and '"echecs": []' in r_st.stdout
r_scan = run([sys.executable, str(REPO / "scripts/task101-scan-differes.py")], cwd=REPO)
scan_ok = r_scan.returncode == 0
try:
    verdict_scan = json.loads(lire(RACINE / "download/task101-differes-report.json")).get("verdict")
except Exception:
    verdict_scan = ""
sc_h = RACINE / "scripts/task101-scan-differes.py"
sc_d = REPO / "scripts/task101-scan-differes.py"
scanner_parite = sc_h.exists() and sc_d.exists() and sc_h.read_bytes() == sc_d.read_bytes()
bloc("B4 adjudication task101 + scanner parité",
     st_ok and scan_ok and verdict_scan == "0_DIFFERE_CORRECTABLE" and scanner_parite,
     f"selftest rc={r_st.returncode} ; re-scan rc={r_scan.returncode} verdict {verdict_scan} ; "
     "scanner hôte/dépôt byte-identiques")

# B5 — livrables parités + journal-fails (FAIL-CLOSE §1.18)
jf = lire(REPO / "journal-fails.md")
n_e8 = len(re.findall(r"Task38/E8-gate", jf))
harn_h = RACINE / "scripts/verifier_cw_task38.py"
harn_d = REPO / "scripts/verifier_cw_task38.py"
harn_parite = harn_h.exists() and harn_d.exists() and harn_h.read_bytes() == harn_d.read_bytes()
bloc("B5 livrables parités + journal-fails", n_e8 == 1 and harn_parite,
     f"journal-fails entrée Task38/E8-gate ×{n_e8} ; harnais hôte/dépôt byte-identiques")

# B6 — sécurité KO-L009 : scan-jetons + 0 jeton dans plan/worklog/journal-fails
r_jet = run([sys.executable, str(REPO / "scripts/task15-scan-jetons.py")], cwd=REPO)
jet_ok = r_jet.returncode == 0 and "0 jeton réel" in r_jet.stdout
rx = re.compile(r"github_pat_[A-Za-z0-9_]+|ghp_[A-Za-z0-9]{20,}")
zero = not (rx.search(txt) or rx.search(wl) or rx.search(jf))
bloc("B6 KO-L009 sécurité", jet_ok and zero,
     f"scan-jetons rc={r_jet.returncode} ; 0 jeton dans plan/worklog/journal-fails")

# B7 — protocole E8 : check_plan_protocol P1-P5
r_p8 = run([sys.executable, str(REPO / "skills/gen-plan/scripts/check_plan_protocol.py"),
            "--plan", str(plan_h), "--worklog", str(wl_d)], cwd=REPO)
p8_ok = r_p8.returncode == 0 and "VERDICT : PASS" in r_p8.stdout
bloc("B7 protocole E8 P1-P5", p8_ok,
     f"check_plan_protocol rc={r_p8.returncode} — {'PASS 5/5' if p8_ok else 'FAIL'}")

# B8 — git local : arbre propre + HEAD consigné
r_st_g = run(["git", "status", "--porcelain"], cwd=REPO)
r_head = run(["git", "rev-parse", "HEAD"], cwd=REPO)
head = r_head.stdout.strip()[:12]
b8 = r_st_g.returncode == 0 and r_st_g.stdout.strip() == "" and bool(head)
bloc("B8 git local arbre propre + HEAD", b8, f"0 porcelain ; HEAD {head}")

# --- verdict global (pire des blocs) ---
echecs = [b for b in blobs if b["verdict"] == "FAIL"]
verdict = "PASS" if not echecs else "FAIL"
rapport = {"arbitre": "verifier_cw_task38.py (correct-work v2.12.2 — mode PROJET, bloc par bloc)",
           "cible": "régénération STEP du plan d'actions Task 38 + chaîne correct-work/différés/PUSH",
           "blocs": blobs, "verdict": verdict,
           "total": len(blobs), "passes": len(blobs) - len(echecs), "head": head}
out = RACINE / "scripts/cw-task38-projet-report.json"
out.write_text(json.dumps(rapport, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"\n=== BLOCS : {len(blobs) - len(echecs)}/{len(blobs)} PASS — VERDICT GLOBAL : {verdict} ===")
print(f"Rapport JSON : {out}")
sys.exit(0 if not echecs else 1)
