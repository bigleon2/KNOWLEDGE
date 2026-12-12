#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 121 G1 — Harnais tests gen-plan : performances d'exécution optimales
+ zéro redondance inutile en ré-exécution (directive trace 1a24a88856c78885).

Contrôles :
  F1-F5   fonctionnels (garde ×3 modes, fast-path, formes v3.50.0)
  R1-R8   REDONDANCES ré-exécution (idempotence garde, --reinstall no-op,
          --quiet isolé minimal, 0 bump, propagate idempotent, lectures lourdes
          absentes de la voie normale, journal-versions monovalué)
  M1-M3   mesures économie #token (skill, reprise, fast-path)
  P1-P2   performances (latences garde, arbitres verts)
  R2g     non-régression golden master (9 cibles invariantes + 1 cible
          contrôlée delta-borné : ensure-installed.py, correctif --quiet G3)

Idempotent ×2 — rapport JSON download/rapport-task121-tests-genplan.json.
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import hashlib
import json
import re
import statistics
import subprocess
import sys
import time
from pathlib import Path

MP = Path(__file__).resolve().parents[1]
GARDE = MP / "skills/gen-plan/scripts/ensure-installed.py"
SKILL = MP / "skills/gen-plan/SKILL.md"
PMI = MP / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"
JOURNAL_V = MP / "skills/gen-plan/references/journal-versions.md"
GOLDEN = MP / "scripts/golden-master-task121/avant-sha.txt"
VERDICT_JSON = MP / "scripts/verdict-installation.json"
RAPPORT = MP / "download/rapport-task121-tests-genplan.json"

TESTS = []
RESULTS = []


def F(nom, ok, detail):
    RESULTS.append({"nom": nom, "verdict": "PASS" if ok else "FAIL", "detail": str(detail)[:200]})
    print(("  PASS " if ok else "  FAIL ") + nom + " — " + str(detail)[:150])


def run(cmd, timeout=60):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def garde(args):
    return run([sys.executable, str(GARDE)] + args, timeout=30)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    print("=== Task 121 G1 — tests gen-plan : redondances / performances ===")

    # ---------- F — fonctionnel ----------
    r1 = garde(["--check"])
    d1 = json.loads(r1.stdout.strip().splitlines()[0]) if r1.stdout.strip() else {}
    F("F1_garde_check", r1.returncode == 0 and d1.get("verdict") in ("INSTALLE", "INSTALLE-REPARÉ"),
      d1.get("verdict", "?"))

    r1q = garde(["--check", "--quiet"])
    try:
        dq = json.loads(r1q.stdout.strip())
        F("F2_garde_quiet", r1q.returncode == 0 and list(dq.keys()) == ["verdict"]
          and len(r1q.stdout.encode()) // 4 <= 30,
          f"{len(r1q.stdout.encode())} o = {len(r1q.stdout.encode()) // 4} tokens")
    except Exception as exc:
        F("F2_garde_quiet", False, str(exc)[:120])

    r1m = garde(["--marqueur"])
    F("F3_garde_marqueur", r1m.returncode == 0 and "MARQUEUR-CONCORDANT" in r1m.stdout,
      r1m.stdout.strip()[:80])

    pmi_txt = PMI.read_text(encoding="utf-8")
    lignes = pmi_txt.splitlines()
    fp_line = next((i for i, l in enumerate(lignes) if "FAST-PATH (P1 + P8" in l), -1)
    fin = next((i for i, l in enumerate(lignes) if i > fp_line and l.startswith("## ")), len(lignes))
    fp_o = len("\n".join(lignes[:fin]).encode())
    F("F4_fastpath_tete", 0 <= fp_line <= 15 and fp_o <= 2600,
      f"ligne {fp_line + 1} — bloc {fp_o} o = {fp_o // 4} tokens")

    sk_o = len(SKILL.read_bytes())
    F("F5_skill_forme", sk_o <= 30720 and "version: 3.50.0" in SKILL.read_text(encoding="utf-8"),
      f"{sk_o} o = {sk_o // 4} tokens (plafond 30 720)")

    # ---------- R — REDONDANCES de ré-exécution ----------
    # R1 : 3 exécutions consécutives de la garde dans la MÊME session →
    # aucune réparation répétée (0 append worklog) — « pas la première fois ».
    wl = MP / "worklog.md"
    avant = wl.read_text(encoding="utf-8").count("É1-INSTALL")
    verdicts = []
    for _ in range(3):
        r = garde(["--check"])
        verdicts.append(r.returncode)
    apres = wl.read_text(encoding="utf-8").count("É1-INSTALL")
    F("R1_garde_idempotente_3x", all(v == 0 for v in verdicts) and apres == avant,
      f"rc×3 {verdicts} — appends worklog {avant}→{apres} (0 réparation répétée)")

    # R2 : --reinstall sur état installé = no-op (protection première exécution).
    rr = garde(["--reinstall"])
    F("R2_reinstall_noop", rr.returncode == 0 and "no-op" in rr.stdout and "Déjà installé" in rr.stdout,
      rr.stdout.strip()[:90])

    # R3 : --quiet ISOLÉ = émission minimale (rc=0, 5 tokens) — cible du
    # défaut « dump usage ~600 tokens » (correctif G3).
    rb = garde(["--quiet"])
    try:
        db = json.loads(rb.stdout.strip())
        ok3 = rb.returncode == 0 and list(db.keys()) == ["verdict"] and len(rb.stdout.encode()) // 4 <= 30
        det3 = f"{len(rb.stdout.encode())} o = {len(rb.stdout.encode()) // 4} tokens"
    except Exception:
        ok3, det3 = False, f"rc={rb.returncode} — dump usage {len(rb.stdout.encode())} o (défaut)"
    F("R3_quiet_isole_minimal", ok3, det3)

    # R4 : 0 bump en ré-exécution — aucun v3.51.x au profil.
    hits = []
    for p in (MP / "skills").rglob("*.md"):
        if "@historique" in str(p):
            continue
        if "3.51" in p.read_text(encoding="utf-8", errors="replace"):
            hits.append(str(p.relative_to(MP)))
    F("R4_zero_bump", not hits, f"{len(hits)} fichier(s) v3.51.x — {hits[:3]}")

    # R5 : propagate idempotent — le second passage CONSÉCUTIF doit être 0
    # écriture (le 1er peut légitimement synchroniser des fichiers récents —
    # convergence one-shot observée G1, documentée au rapport) + 9 cibles
    # golden inchangées (ensure-installed.py exclu : cible correctif G3, R6).
    run([sys.executable, str(MP / "scripts/propagate-context.py")], timeout=300)
    rp = run([sys.executable, str(MP / "scripts/propagate-context.py")], timeout=300)
    m_s = re.search(r"✅ (\d+) skills? mis à jour", rp.stdout)
    m_p = re.search(r"✅ (\d+) scripts? mis à jour", rp.stdout)
    m_a = re.search(r"✅ (\d+) agents? mis à jour", rp.stdout)
    n_skill = int(m_s.group(1)) if m_s else -1
    n_scripts = int(m_p.group(1)) if m_p else -1
    n_agents = int(m_a.group(1)) if m_a else -1
    golden = {}
    for line in GOLDEN.read_text(encoding="utf-8").splitlines():
        s, o, c = line.split("  ", 2)
        golden[c.strip()] = (s, int(o))
    deltas = [c for c, (s, o) in golden.items()
              if c != "skills/gen-plan/scripts/ensure-installed.py" and sha(MP / c) != s]
    F("R5_propagate_idempotent", n_skill == 0 and n_scripts == 0 and n_agents == 0 and not deltas,
      f"2e passage consécutif : {n_skill} skill / {n_scripts} script / {n_agents} agent — "
      f"{len(deltas)} delta(s) golden — {deltas[:2]}")

    # R6 : cible du correctif — byte-identique (pré) OU delta borné avec chaîne
    # P5-P3 verbatim préservée (post-correctif G3, contrainte arbitre ligne 117).
    ei_txt = GARDE.read_text(encoding="utf-8")
    s_gold = golden["skills/gen-plan/scripts/ensure-installed.py"][0]
    o_gold = golden["skills/gen-plan/scripts/ensure-installed.py"][1]
    o_cur = len(GARDE.read_bytes())
    if sha(GARDE) == s_gold:
        F("R6_cible_correctif_controlee", True, "byte-identique au golden (pré-correctif)")
    else:
        ok6 = (abs(o_cur - o_gold) < 400 and 'QUIET = "--quiet" in sys.argv' in ei_txt
               and "def emettre" in ei_txt and "--quiet" in ei_txt)
        F("R6_cible_correctif_controlee", ok6,
          f"delta {o_cur - o_gold:+d} o — chaîne P5-P3 verbatim "
          f"{'préservée' if 'QUIET = \"--quiet\" in sys.argv' in ei_txt else 'PERDUE'}")

    # R7 : la garde ne LIT ni SHARED ni PM corpus ni PM-INSTALL en voie normale
    # — les mentions @mon-ecysteme sont des entrées de la liste de PRÉSENCE
    # (lignes 84-86, vérification d'existence) : aucune lecture de contenu.
    lignes_ei = ei_txt.splitlines()
    mentions = [l for l in lignes_ei if "@mon-ecosysteme" in l]
    lecture = [l for l in mentions if "read" in l or "open(" in l]
    n_genplan_corpus = ei_txt.count("PROMPT-MAITRE-GEN-PLAN")
    n_shared = ei_txt.count("PROMPT-MAITRE-SHARED")
    F("R7_garde_sans_lecture_lourde", not lecture and n_genplan_corpus == 0 and n_shared <= 2,
      f"{len(mentions)} mentions présence (0 lecture) / PM corpus {n_genplan_corpus} / "
      f"SHARED {n_shared}")

    # R8 : journal-versions = archive R4 des versions PASSÉES — l'entrée
    # v3.49.0 y a migré quand v3.50.0 est devenue courante (SKILL.md §5.6) ;
    # aucune version future (3.51) ne doit exister.
    jv = JOURNAL_V.read_text(encoding="utf-8")
    n349 = len(re.findall(r"v3\.49\.0", jv))
    n351 = len(re.findall(r"3\.51", jv))
    F("R8_journal_archive_coherente", n349 >= 1 and n351 == 0,
      f"archive v3.49.0 ×{n349} (migration R4) — 3.51 ×{n351} (0 version future)")

    # ---------- M — mesures économie ----------
    sk_t = len(SKILL.read_bytes()) // 4
    F("M1_skill_tokens", sk_t <= 8000, f"{sk_t} tokens (≤ 8000)")
    m_o = len(r1m.stdout.encode())
    v_o = len(VERDICT_JSON.read_bytes()) if VERDICT_JSON.exists() else 0
    q_o = len(r1q.stdout.encode())
    reprise_t = (q_o + m_o + v_o) // 4
    F("M2_reprise_tokens", reprise_t <= 800, f"quiet {q_o // 4} + marqueur {m_o // 4} + "
      f"verdict {v_o // 4} = {reprise_t} tokens (plafond P5 800)")
    F("M3_fastpath_tokens", fp_o // 4 <= 800,
      f"lecture courte {fp_o // 4} tokens vs PMI complet {len(PMI.read_bytes()) // 4}")

    # ---------- P — performances ----------
    lat = {"check": [], "quiet": [], "marqueur": []}
    for _ in range(5):
        t0 = time.perf_counter(); garde(["--check"]); lat["check"].append((time.perf_counter() - t0) * 1000)
        t0 = time.perf_counter(); garde(["--check", "--quiet"]); lat["quiet"].append((time.perf_counter() - t0) * 1000)
        t0 = time.perf_counter(); garde(["--marqueur"]); lat["marqueur"].append((time.perf_counter() - t0) * 1000)
    med = {k: round(statistics.median(v), 1) for k, v in lat.items()}
    seuil_task120 = 51.6  # baseline task119 ×1,2
    F("P1_latences_garde", all(v < 1000 for v in med.values()) and max(med.values()) <= seuil_task120,
      f"médianes {med} ms (seuil {seuil_task120} — §1.17 < 1000 ms)")

    ra = run([sys.executable, str(MP / "scripts/verifier-application-p2p8.py")], timeout=120)
    ok_a = ra.returncode == 0 and "VERDICT : ALL PASS" in ra.stdout
    # Correctif Task 50 : verifier-cw-task117.py = verrou d'époque (pins Task 117,
    # 2026-12-06 — worklog hôte web-543e5547 recyclé) → remplacé par l'arbitre
    # canonique verify-correct-work.py (16/16), toujours vert à l'état courant.
    rc = run([sys.executable, str(MP / "scripts/verify-correct-work.py")], timeout=120)
    ok_c = rc.returncode == 0 and "ALL PASS" in rc.stdout
    try:
        vert = json.loads(VERDICT_JSON.read_text(encoding="utf-8")).get("certification_verte") is True
    except Exception:
        vert = False
    F("P2_arbitres_verts", ok_a and ok_c and vert,
      f"P2-P8 {'ALL PASS' if ok_a else 'FAIL'} / verify-cw-canonique "
      f"{'ALL PASS' if ok_c else 'FAIL'} / marqueur "
      f"{'vert' if vert else 'rouge'}")

    # ---------- R2g — certification ×2 verdicts identiques ----------
    certs = []
    for _ in range(2):
        rc2 = run([sys.executable, str(MP / "scripts/certification-complete.py")], timeout=600)
        lignes_v = [l for l in rc2.stdout.splitlines() if "VERDICT" in l]
        certs.append(lignes_v[-1] if lignes_v else "(verdict absent)")
    F("R2g_certification_x2_identique", certs[0] == certs[1] and "PASS" in certs[0],
      certs[0][:90])

    # ---------- verdict ----------
    n_pass = sum(1 for r in RESULTS if r["verdict"] == "PASS")
    verdict = "PASS" if n_pass == len(RESULTS) else "FAIL"
    rap = {
        "tache": "task121-tests-genplan-redondances-perf",
        "directive": "trace 1a24a88856c78885 — item 1 : performances optimales + zéro redondance",
        "verdict": verdict,
        "controles": f"{n_pass}/{len(RESULTS)}",
        "tests": RESULTS,
        "perfs_ms": {"garde_medianes": med, "seuil_task120_ms": seuil_task120},
        "mesures_tokens": {"skill": sk_t, "reprise": reprise_t, "fastpath": fp_o // 4},
        "golden_master": "scripts/golden-master-task121/avant-sha.txt",
    }
    RAPPORT.write_text(json.dumps(rap, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nVERDICT : {verdict} ({n_pass}/{len(RESULTS)}) — rapport {RAPPORT}")
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
