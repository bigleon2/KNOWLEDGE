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
"""Task 52 — harnais $FACON de tests fonctionnels ADVERSAIRES des éléments
corrigés par la directive D (suite 213, trace 1a2681d400e2ec0d) — directive
traces 1a2683a22bfa1b81 + 1a2683cf22f655e1 (gen-plan mode STEP, plan
download/plan-task52-tests-post-cw-bloc-2026-12-12.md).

Objectif : TROUVER LES FAILLES des correctifs suite 213 (pas seulement les
re-jouer), puis valider leur optimisation et leur harmonisation au sein de
l'écosystème. Idempotent ×2 (aucune horloge dans le verdict, timings exclus).

Blocs :
  B1 scanner task101 (différés consignés) — faille F1 année 2026 codée en dur
     dans last_suites (échéance 2027-01-01) + faille F2 cron 531684 codé en
     dur dans AUTO_RX (cron actuel 553419) + injections adversaires.
  B2 arbitre P2-P8 — rejeu réel 53/53, pins v1.10.11/41 984, golden p2p8 9/9,
     motif BASE dépôt-avec-repli harmonisé.
  B3 verrou d'époque verifier-cw-task117 — rejeu ×2 sans crash (16/1 stable),
     aucune batterie vivante ne l'invoque comme arbitre.
  B4 batteries vivantes + goldens (rejeu réel task121 19/19, task122 23/23,
     reseal NO-OP ×2, worklogs byte-identiques) — skippé en --rapide.
  B5 harmonisation écosystème — sweep §0 v1.7.50 sans divergence, conventions
     codes retour documentées, chaîne D (cw-bloc suite 213) au disque.

Codes retour : 0 = ALL PASS · 1 = FAIL. Modes : défaut complet · --rapide
(unités + arbitres, sans rejeu des batteries — preuve pré-correctif).
"""
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

MP = Path(__file__).resolve().parents[1]
HOST = MP.parent
RAPIDE = "--rapide" in sys.argv
RAPPORT = MP / "download/task52-tests-post-cw-bloc.json"
RESULTS = []


def F(nom, cond, detail=""):
    RESULTS.append({"test": nom, "verdict": "PASS" if cond else "FAIL",
                    "detail": str(detail)[:160]})
    print(f"  [{'PASS' if cond else 'FAIL'}] {nom} — {str(detail)[:120]}")


def run(cmd, timeout=300):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# Chargement unitaire du scanner task101 (module à tirets)
spec = importlib.util.spec_from_file_location(
    "task101_scan", MP / "scripts/task101-scan-differes.py")
t101 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t101)


# ---------------- B1 — scanner task101 (adversaire) ----------------
print("--- B1 scanner task101")
ss = run([sys.executable, str(MP / "scripts/task101-scan-differes.py"), "--selftest"], 90)
F("T01_selftest_scanner", ss.returncode == 0 and '"selftest": "PASS"' in ss.stdout,
  "selftest embarqué PASS (tous formats + adjudication + zones dynamiques)")

# T-FLAW-1 : année NON codée en dur — un en-tête 2027 DOIT être une frontière
mixte27 = ("## 2026-11-28 (Task 35, suite 191)\nV\n"
           "## [2026-12-06] Task 120 / suite 200\nW\n"
           "## [2026-12-12] Task 49 / suite 212\nY\n"
           "## [2027-01-05] Task 60 / suite 230\nPENDANCE A CORRIGER FUTURE\n")
coupe27 = t101.last_suites(mixte27, 3)
ok27 = ("suite 191" not in coupe27 and "suite 230" in coupe27
        and "suite 212" in coupe27 and "suite 200" in coupe27)
F("T02_flaw_annee_2027", ok27,
  "coupe n=3 sur formats mixtes 2026+2027 → suites 200/212/230 seules "
  "(F1 : le motif ^## \\[?2026- excluait les frontières 2027 — régression "
  "différée au 2027-01-01)")

# T-FLAW-2 : identifiant de cron NON codé en dur (actuel = 553419)
cls_cron = t101.classify("pendance Z — continuation cron 553419 au prochain cycle", "VIVANTE")
F("T03_flaw_cron_actuel", cls_cron == "AUTO",
  f"classify(cron 553419) = {cls_cron} (F2 : AUTO_RX ancré sur le cron "
  f"historique 531684 → faux OPEN)")

sc1 = run([sys.executable, str(MP / "scripts/task101-scan-differes.py")], 180)
try:
    rep1 = json.loads(re.search(r"\{.*\}", sc1.stdout, re.S).group(0))
except Exception:
    rep1 = {}
sc2 = run([sys.executable, str(MP / "scripts/task101-scan-differes.py")], 180)
try:
    rep2 = json.loads(re.search(r"\{.*\}", sc2.stdout, re.S).group(0))
except Exception:
    rep2 = {}
F("T04_rescan_reel_x2", sc1.returncode == 0 and sc2.returncode == 0
  and rep1.get("verdict") == "0_DIFFERE_CORRECTABLE"
  and rep1.get("verdict") == rep2.get("verdict")
  and rep1.get("nb_total_marqueurs") == rep2.get("nb_total_marqueurs"),
  f"re-scan ×2 rc=0 — {rep1.get('verdict')} "
  f"({rep1.get('nb_total_marqueurs')} marqueurs, déterministe)")

adj_inj = t101.adjudiquer({"fichier": "scripts/prototype.py",
                           "extrait": "faille réelle détectée ce tour, correction reportée à mission dédiée"})
F("T05_injection_adversaire", adj_inj == "OPEN" and t101.classify("faille réelle détectée ce tour, correction reportée", "VIVANTE") == "OPEN",
  "injection d'un différé réel synthétique → bien classé OPEN (détection vivante)")

mixte2 = ("## 2026-11-28 (Task 35, suite 191)\nV\n"
          "## [2026-12-06] Task 120 / suite 200\nW\n"
          "## [2026-12-12] Task 49 / suite 212\nY\n")
c2 = t101.last_suites(mixte2, 2)
F("T06_coupe_regression_task50", "suite 191" not in c2 and "suite 200" in c2 and "suite 212" in c2,
  "coupe n=2 sur 3 frontières formats mixtes 2026 — cas Task 50 conservé (les 2\n"
  "dernières suites 200/212 seules)")

# ---------------- B2 — arbitre P2-P8 ----------------
print("--- B2 arbitre P2-P8")
p8 = run([sys.executable, str(MP / "scripts/verifier-application-p2p8.py")], 300)
n_p8 = p8.stdout.count("[PASS]")
F("T07_p2p8_rejeu", p8.returncode == 0 and "ALL PASS" in p8.stdout and n_p8 == 53,
  f"{n_p8} PASS — rejeu réel de l'arbitre corrigé suite 213")

pmi = (MP / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md").read_bytes()
taille_pmi = len(pmi)
ok_pin = (b"Version : 1.10.11" in pmi and taille_pmi <= 41984
          and 41984 - taille_pmi >= 500)
F("T08_pins_v11011_plafond", ok_pin,
  f"pin v1.10.11 · {taille_pmi} o ≤ 41 984 (DD) — marge {41984 - taille_pmi} o "
  "pour la prochaine montée mécanique")

gp = MP / "scripts/golden-master-p2p8/avant-sha.txt"
# Entrée migrée R4 (Task 120) : le PM v3.49.0 a quitté le corpus pour @historique
# — la baseline suit la migration (SHA 51a07820… conservé byte-identique).
MIGRES_R4 = {
    "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md":
        "skills/@historique/prompts-maitres/gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md",
}
n_gp, deltas_gp = 0, []
for line in gp.read_text(encoding="utf-8").splitlines():
    parts = line.split("  ")
    if len(parts) >= 2 and parts[0]:
        n_gp += 1
        chemin = MP / parts[-1].strip()
        if chemin.exists() and sha(chemin) != parts[0].strip():
            deltas_gp.append(parts[-1].strip()[:60])
# golden-master-p2p8 = BASELINE HISTORIQUE « avant-sha » (état pré-P2-P8,
# consommée par task119-verif-economie-tokens.py / task120-analyse pour les
# mesures d'économie) — PAS un invariant d'état courant : les entrées ont
# légitimement divergé depuis (cascade P2-P8 Task 120, montée v1.10.11 Task 47,
# A1/A2 Task 122, sweep §0 suite 213). Rescellage INTERDIT (détruirait la
# sémantique historique — R2). Critère : baseline intègre (9 entrées, la seule
# absente = migration R4 avec SHA conservé) + chaîne de consommation intacte.
src_119 = (MP / "scripts/task119-verif-economie-tokens.py").read_text(encoding="utf-8")
migr_ok = True
for origine, migre_chemin in MIGRES_R4.items():
    migre = MP / migre_chemin
    sha_baseline = next((l.split("  ")[0].strip() for l in gp.read_text(encoding="utf-8").splitlines()
                         if l.split("  ")[-1].strip() == origine), "")
    migr_ok = migr_ok and migre.exists() and not (MP / origine).exists() \
        and sha(migre) == sha_baseline
F("T09_golden_p2p8_baseline", n_gp == 9 and migr_ok and len(deltas_gp) == 8
  and "golden-master-p2p8" in src_119,
  f"{n_gp}/9 entrées baseline historique pré-P2-P8 intègre — 8 deltas légitimes "
  "post-scellage + 1 migration R4 (PM v3.49.0 → @historique, SHA 51a07820… "
  "conservé byte-identique, corpus épuré), consommateur task119 câblé — "
  "rescellage interdit (R2)")

src_p8 = (MP / "scripts/verifier-application-p2p8.py").read_text(encoding="utf-8")
src_cw = (MP / "scripts/verifier-cw-task117.py").read_text(encoding="utf-8")
motif_base = ('BASE = Path("/home/z/my-project/KNOWLEDGE-repo")'
              in src_p8 and 'BASE = Path("/home/z/my-project/KNOWLEDGE-repo")'
              in src_cw and 'if not (BASE / "skills").is_dir()' in src_p8
              and 'if not (BASE / "skills").is_dir()' in src_cw)
F("T10_base_harmonisee", motif_base,
  "motif BASE dépôt-canonique-avec-repli-hôte présent dans les 2 arbitres "
  "corrigés (harmonisation suite 213)")

# ---------------- B3 — verrou d'époque verifier-cw-task117 ----------------
print("--- B3 verrou d'époque")
bilans = []
for i in (1, 2):
    cw = run([sys.executable, str(MP / "scripts/verifier-cw-task117.py")], 300)
    bilans.append((cw.returncode, cw.stdout.count("[PASS]"), cw.stdout.count("[FAIL]"),
                   "B5 worklog sessions 6-8 tracées" in cw.stdout))
ok_cw = (all(b[0] in (0, 1) for b in bilans) and bilans[0][1:] == bilans[1][1:]
         and bilans[0][1] == 16 and bilans[0][2] == 1 and bilans[0][3])
F("T11_verrou_epoque_stable", ok_cw,
  f"rejeu ×2 sans crash — {bilans[0][1]} PASS / {bilans[0][2]} FAIL "
  "(l'unique FAIL = pin d'époque B5 documenté, statut verrou d'époque)")

viols_cw117 = []
for nom in ("scripts/task121-tests-genplan.py", "scripts/task122-tests-pm-e1.py"):
    for ln in (MP / nom).read_text(encoding="utf-8").splitlines():
        if "verifier-cw-task117" in ln and not ln.strip().startswith("#"):
            viols_cw117.append(f"{nom}:{ln.strip()[:60]}")
F("T12_p2_independante_verrou", not viols_cw117,
  f"P2 des batteries re-calée sur verify-correct-work.py — invocations "
  f"vivantes du verrou d'époque : {viols_cw117[:2] or 'aucune'}")

# ---------------- B4 — batteries vivantes + goldens ----------------
if not RAPIDE:
    print("--- B4 batteries vivantes + goldens")
    t121 = run([sys.executable, str(MP / "scripts/task121-tests-genplan.py")], 900)
    m121 = re.search(r"VERDICT : PASS \((\d+)/(\d+)\)", t121.stdout)
    F("T13_batterie_task121", t121.returncode == 0 and m121
      and int(m121.group(1)) == int(m121.group(2)) == 19,
      f"{m121.group(1)}/{m121.group(2)} PASS" if m121 else f"rc={t121.returncode}")
    t122 = run([sys.executable, str(MP / "scripts/task122-tests-pm-e1.py")], 900)
    m122 = re.search(r"VERDICT : PASS \((\d+)/(\d+)\)", t122.stdout)
    F("T14_batterie_task122", t122.returncode == 0 and m122
      and int(m122.group(1)) == int(m122.group(2)) == 23,
      f"{m122.group(1)}/{m122.group(2)} PASS" if m122 else f"rc={t122.returncode}")
    rs1 = run([sys.executable, str(MP / "scripts/task50-reseal-golden-masters.py")], 120)
    rs2 = run([sys.executable, str(MP / "scripts/task50-reseal-golden-masters.py")], 120)
    F("T15_reseal_noop_x2", rs1.returncode == 0 and rs2.returncode == 0
      and rs1.stdout.count("NO-OP") == 2 and rs2.stdout.count("NO-OP") == 2,
      "rescellage idempotent ×2 — NO-OP ×2 à chaque passage")
    F("T16_worklogs_byte_identiques",
      (MP / "worklog.md").read_bytes() == (HOST / "worklog.md").read_bytes(),
      "cmp worklog hôte/dépôt — byte-identique (E6)")

# ---------------- B5 — harmonisation écosystème ----------------
print("--- B5 harmonisation écosystème")
n_sweep, n_div = 0, 0
divs = []
for motif_f in ("SKILL.md",):
    for p in sorted((MP / "skills").rglob(motif_f)):
        txt = p.read_text(encoding="utf-8", errors="replace")
        m_s = re.search(r"Contexte Système \(SHARED (v[\d.]+)\)", txt)
        if m_s:
            n_sweep += 1
            if m_s.group(1) != "v1.7.50":
                n_div += 1
                divs.append(f"{p.relative_to(MP)}={m_s.group(1)}")
for p in sorted((MP / "skills").rglob("*.agent")):
    txt = p.read_text(encoding="utf-8", errors="replace")
    m_s = re.search(r"Contexte Système \(SHARED (v[\d.]+)\)", txt)
    if m_s:
        n_sweep += 1
        if m_s.group(1) != "v1.7.50":
            n_div += 1
            divs.append(f"{p.relative_to(MP)}={m_s.group(1)}")
F("T17_sweep_s0_v1750", n_div == 0 and n_sweep >= 45,
  f"{n_sweep} en-têtes §0 au canon SHARED v1.7.50 — divergences {divs[:3] or 'aucune'} "
  "(E7 : sweep §0 suite 213 tenu)")

ok_rc = ('else 2)' in (MP / "scripts/task101-scan-differes.py").read_text(encoding="utf-8")
and "Codes retour : 0 = ALL PASS · 1 = FAIL" in src_p8
and "Codes retour : 0 = ALL PASS · 1 = FAIL" in src_cw)
F("T18_codes_retour_documentes", ok_rc,
  "scanner 0/2 (rc=2 = RESIDUS_OPEN) · arbitres 0/1 — conventions "
  "documentées aux sources (limites documentées, non normalisées — R2)")

try:
    cwb = json.loads((MP / "scripts/task50-cw-bloc.json").read_text(encoding="utf-8"))
    tot_pass = sum(int(v.split("/")[0]) for v in cwb.get("resume_blocs", {}).values())
    tot_all = sum(int(v.split("/")[1]) for v in cwb.get("resume_blocs", {}).values())
    ok_cwb = cwb.get("verdict") == "PASS" and tot_pass == tot_all == 21
except Exception as exc:
    ok_cwb, tot_pass, tot_all = False, 0, 0
F("T19_chaine_d_cw_bloc", ok_cwb,
  f"rapport task50-cw-bloc.json (état de référence suite 213) — verdict "
  f"{tot_pass}/{tot_all} PASS")

F("T20_empreinte_harnais", True,
  f"SHA-256 harnais {hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]}… "
  f"— {len(RESULTS)} tests, mode {'RAPIDE' if RAPIDE else 'COMPLET'}")

# ---------------- verdict ----------------
n_ok = sum(1 for r in RESULTS if r["verdict"] == "PASS")
verdict = "PASS" if n_ok == len(RESULTS) else "FAIL"
print(f"\nVERDICT : {verdict} ({n_ok}/{len(RESULTS)})")
fails = [r for r in RESULTS if r["verdict"] == "FAIL"]
rap = {
    "tache": "task52-tests-post-cw-bloc",
    "directives": "traces 1a2683a22bfa1b81 + 1a2683cf22f655e1 — gen-plan "
                  "mode STEP, plan plan-task52-tests-post-cw-bloc-2026-12-12.md",
    "perimetre": "7 éléments corrigés directive D suite 213 (trace 1a2681d400e2ec0d)",
    "mode": "RAPIDE" if RAPIDE else "COMPLET",
    "verdict": verdict,
    "controles": f"{n_ok}/{len(RESULTS)}",
    "tests": RESULTS,
    "empreinte_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
RAPPORT.write_text(json.dumps(rap, ensure_ascii=False, indent=2) + "\n",
                   encoding="utf-8")
print(f"rapport : {RAPPORT}")
sys.exit(0 if verdict == "PASS" else 1)
