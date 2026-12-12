#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 122 G1 — Harnais tests PM-INSTALL + E1-INSTALL : performances optimales
et zéro redondance inutile lors de l'exécution via gen-plan (directive trace
1a24a99a24fa9241, item 1).

Cibles (distinctes de Task 121 qui testait gen-plan global) :
  - PM-INSTALL  : fast-path en tête, P8 verbatim, CTX embarqué unique
                  (auto-portance), cohérence croisée gen-plan §1.16, émission
                  no-op = garde --quiet, économie fast-path vs intégral.
  - E1-INSTALL  : fonctionnel ×4 modes, redondances de ré-exécution
                  (idempotence 3×, one-shot repair, --reinstall no-op, 0 bump,
                  réparation = forme sweepée du miroir PUBLIÉ), lecture UNIQUE
                  du registre KB (contrôle A1 — défaut découvert à É1), zéro
                  lecture lourde, zéro exécution PM INSTALL /1.
  P         latences médianes + arbitres verts.
  R2g       non-régression golden master (8 cibles — la garde = cible
            correctif contrôlée delta-borné, chaîne P5-P3 ligne 117 verbatim).

Disciplines mobilisées (directive « toutes les disciplines nécessaires ») :
loop-engineering (graders + idempotence ×2), harness-engineering (garde,
golden master, timeouts), refactor-guard (R2 zéro-régression),
memory-engineering (contrôles auto-contenus, pas d'état inter-contrôles).

Idempotent ×2 — rapport JSON download/rapport-task122-tests-pm-e1.json.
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
KB = MP / "skills/KNOWLEDGE.md"
VM = MP / "skills/version-management/SKILL.md"
GOLDEN = MP / "scripts/golden-master-task122/avant-sha.txt"
VERDICT_JSON = MP / "scripts/verdict-installation.json"
WORKLOG = MP / "worklog.md"
RAPPORT = MP / "download/rapport-task122-tests-pm-e1.json"

RESULTS = []


def F(nom, ok, detail):
    RESULTS.append({"nom": nom, "verdict": "PASS" if ok else "FAIL",
                    "detail": str(detail)[:200]})
    print(("  PASS " if ok else "  FAIL ") + nom + " — " + str(detail)[:150])


def run(cmd, timeout=60):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def garde(args):
    return run([sys.executable, str(GARDE)] + args, timeout=60)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    print("=== Task 122 G1 — tests PM-INSTALL + E1-INSTALL (via gen-plan) ===")

    # ---------- PA — PM-INSTALL (exécution via gen-plan) ----------
    pmi_txt = PMI.read_text(encoding="utf-8")
    lignes = pmi_txt.splitlines()
    fp_line = next((i for i, l in enumerate(lignes)
                    if "FAST-PATH (P1 + P8" in l), -1)
    fin = next((i for i, l in enumerate(lignes)
                if i > fp_line and l.startswith("## ")), len(lignes))
    fp_o = len("\n".join(lignes[:fin]).encode())
    fp_t = fp_o // 4
    F("PA1_fastpath_tete", 0 <= fp_line <= 15 and fp_t <= 800,
      f"ligne {fp_line + 1} — bloc {fp_o} o = {fp_t} tokens (plafond 800)")

    F("PA2_p8_verbatim",
      "JAMAIS exécuté en direct sans verdict" in pmi_txt and "rc≠0" in pmi_txt
      and "rc=0 → NO-OP" in pmi_txt,
      "pipeline JAMAIS en direct sans rc≠0 + no-op rc=0 (fast-path ligne 12)")

    F("PA3_ctx_unique",
      pmi_txt.count("⚙️ CONTEXTE SYSTÈME") == 1
      and pmi_txt.count("## §0 — Règle zéro") == 1
      and "Extrait SHARED v1.7.50" in pmi_txt,
      "1 bloc CTX (1 §0, SHARED v1.7.50) — aucune table dupliquée")

    F("PA4_autoportance",
      "Dépend : CONTEXTE SYSTÈME (embarqué" in pmi_txt,
      "dépendance CTX embarquée — 0 lecture SHARED externe à l'exécution")

    sk_txt = SKILL.read_text(encoding="utf-8")
    F("PA5_coherence_genplan_116",
      "rc=0 → no-op" in sk_txt
      and "ne s'exécute JAMAIS en direct sans verdict rc≠0" in sk_txt
      and "garde à TOUTE invocation" in sk_txt.replace("**", ""),
      "gen-plan §1.16 ↔ fast-path PM-INSTALL concordants "
      "(garde à toute invocation, no-op rc=0, jamais en direct)")

    rb = garde(["--quiet"])
    try:
        db = json.loads(rb.stdout.strip())
        ok_q = (rb.returncode == 0 and list(db.keys()) == ["verdict"]
                and len(rb.stdout.encode()) // 4 <= 30)
        det_q = f"émission no-op {len(rb.stdout.encode())} o = " \
                f"{len(rb.stdout.encode()) // 4} tokens (≤ 30 P3)"
    except Exception as exc:
        ok_q, det_q = False, str(exc)[:120]
    F("PA6_emission_noop_genplan", ok_q, det_q)

    pmi_t = len(PMI.read_bytes()) // 4
    F("PA7_economie_fastpath", fp_t <= 800,
      f"voie courte {fp_t} tokens vs PM-INSTALL intégral {pmi_t} "
      f"(ratio ×{round(pmi_t / fp_t, 1)})")

    # Preuve « pas la première fois » : PM INSTALL /1 jamais exécuté quand
    # la garde rend rc=0 — aucune réinstallation automatique au worklog.
    n_reinst = WORKLOG.read_text(encoding="utf-8").count(
        "réinstallation automatique exécutée")
    F("PA8_zero_pm_install_exec", n_reinst == 0,
      f"{n_reinst} exécution PM INSTALL /1 au worklog (rc=0 → no-op absolu)")

    # ---------- E — E1-INSTALL (garde, exécution via gen-plan) ----------
    r1 = garde(["--check"])
    d1 = json.loads(r1.stdout.strip().splitlines()[0]) if r1.stdout.strip() else {}
    F("E1_garde_check", r1.returncode == 0
      and d1.get("verdict") in ("INSTALLE", "INSTALLE-REPARÉ"),
      d1.get("verdict", "?"))

    r1m = garde(["--marqueur"])
    F("E2_garde_marqueur", r1m.returncode == 0
      and "MARQUEUR-CONCORDANT" in r1m.stdout, r1m.stdout.strip()[:80])

    rr = garde(["--reinstall"])
    F("E3_reinstall_noop", rr.returncode == 0
      and "no-op" in rr.stdout and "Déjà installé" in rr.stdout,
      rr.stdout.strip()[:90])

    # « Pas la première fois dans une discussion » : 3 exécutions
    # consécutives → aucune réparation répétée (0 append worklog).
    avant = WORKLOG.read_text(encoding="utf-8").count("É1-INSTALL")
    verdicts = [garde(["--check"]).returncode for _ in range(3)]
    apres = WORKLOG.read_text(encoding="utf-8").count("É1-INSTALL")
    F("E4_idempotence_3x", all(v == 0 for v in verdicts) and apres == avant,
      f"rc×3 {verdicts} — appends worklog {avant}→{apres} (0 répétition)")

    # One-shot repair : si un passage répare (S3 réinjection), le passage
    # CONSÉCUTIF doit être INSTALLE sans réparation + forme sweepée (v1.7.50).
    ra = garde(["--check"])
    da = json.loads(ra.stdout.strip().splitlines()[0]) if ra.stdout.strip() else {}
    rb2 = garde(["--check"])
    db2 = json.loads(rb2.stdout.strip().splitlines()[0]) if rb2.stdout.strip() else {}
    ok_os = (db2.get("verdict") == "INSTALLE"
             and not db2.get("skills_reparés")
             and "SHARED v1.7.50" in VM.read_text(encoding="utf-8")[:2000])
    F("E5_oneshot_repair", ok_os,
      f"1er {da.get('verdict', '?')} → 2e {db2.get('verdict', '?')} "
      f"(0 réparation répétée, §0 sweeped v1.7.50 — racine fermée)")

    hits = []
    for p in (MP / "skills").rglob("*.md"):
        if "@historique" in str(p):
            continue
        if "3.51" in p.read_text(encoding="utf-8", errors="replace"):
            hits.append(str(p.relative_to(MP)))
    F("E6_zero_bump", not hits, f"{len(hits)} fichier(s) v3.51.x — {hits[:3]}")

    # A1 — contrôle du défaut découvert : le registre KB (263 592 o) doit être
    # lu UNE SEULE fois par invocation (etat() : comptage + dérivation).
    ei_txt = GARDE.read_text(encoding="utf-8")
    n_kb_reads = ei_txt.count("kb.read_text")
    F("E7_kb_lecture_unique", n_kb_reads == 1,
      f"{n_kb_reads} occurrence(s) kb.read_text (attendu 1 — défaut A1 si 2 : "
      f"263 592 o × 2 = lecture double à chaque --check)")

    # A2 — affectation morte (BASE_MARQUEUR jamais utilisé).
    F("E8_zero_affectation_morte", "BASE_MARQUEUR" not in ei_txt,
      "BASE_MARQUEUR absent (affectation morte ligne 311 sinon)")

    # Affectations mortes généralisées : présence-only pour @mon-ecosysteme.
    mentions = [l for l in ei_txt.splitlines() if "@mon-ecosysteme" in l]
    lecture = [l for l in mentions if "read" in l or "open(" in l]
    F("E9_sans_lecture_lourde", not lecture,
      f"{len(mentions)} mentions présence (0 lecture)")

    # Reprise P5 : quiet + marqueur + verdict ≤ 800 tokens.
    r1q = garde(["--check", "--quiet"])
    q_o = len(r1q.stdout.encode())
    m_o = len(r1m.stdout.encode())
    v_o = len(VERDICT_JSON.read_bytes()) if VERDICT_JSON.exists() else 0
    reprise_t = (q_o + m_o + v_o) // 4
    F("E10_reprise_tokens", reprise_t <= 800,
      f"quiet {q_o // 4} + marqueur {m_o // 4} + verdict {v_o // 4} = "
      f"{reprise_t} tokens (plafond P5 800)")

    # ---------- P — performances ----------
    lat = {"check": [], "quiet": [], "marqueur": []}
    for _ in range(5):
        t0 = time.perf_counter(); garde(["--check"])
        lat["check"].append((time.perf_counter() - t0) * 1000)
        t0 = time.perf_counter(); garde(["--check", "--quiet"])
        lat["quiet"].append((time.perf_counter() - t0) * 1000)
        t0 = time.perf_counter(); garde(["--marqueur"])
        lat["marqueur"].append((time.perf_counter() - t0) * 1000)
    med = {k: round(statistics.median(v), 1) for k, v in lat.items()}
    seuil_task120 = 51.6  # baseline task119 ×1,2
    F("P1_latences_garde", all(v < 1000 for v in med.values())
      and max(med.values()) <= seuil_task120,
      f"médianes {med} ms (seuil {seuil_task120} — §1.17 < 1000 ms)")

    ra = run([sys.executable, str(MP / "scripts/verifier-application-p2p8.py")],
             timeout=180)
    ok_a = ra.returncode == 0 and "VERDICT : ALL PASS" in ra.stdout
    # Correctif Task 50 : verifier-cw-task117.py = verrou d'époque (pins Task
    # 117 — worklog hôte web-543e5547 recyclé) → remplacé par l'arbitre
    # canonique verify-correct-work.py (16/16).
    rc = run([sys.executable, str(MP / "scripts/verify-correct-work.py")],
             timeout=120)
    ok_c = rc.returncode == 0 and "ALL PASS" in rc.stdout
    try:
        vert = json.loads(VERDICT_JSON.read_text(encoding="utf-8")
                          ).get("certification_verte") is True
    except Exception:
        vert = False
    F("P2_arbitres_verts", ok_a and ok_c and vert,
      f"P2-P8 {'ALL PASS' if ok_a else 'FAIL'} / verify-cw-canonique "
      f"{'ALL PASS' if ok_c else 'FAIL'} / marqueur "
      f"{'vert' if vert else 'rouge'}")

    certs = []
    for _ in range(2):
        rc2 = run([sys.executable, str(MP / "scripts/certification-complete.py")],
                  timeout=600)
        lignes_v = [l for l in rc2.stdout.splitlines() if "VERDICT" in l]
        certs.append(lignes_v[-1] if lignes_v else "(verdict absent)")
    F("R2g_certification_x2_identique", certs[0] == certs[1]
      and "PASS" in certs[0], certs[0][:90])

    # ---------- R2 — non-régression golden master ----------
    golden = {}
    for line in GOLDEN.read_text(encoding="utf-8").splitlines():
        parts = line.split("  ", 2)
        if len(parts) == 3:
            golden[parts[2].strip()] = (parts[0], int(parts[1]))
    cible = "skills/gen-plan/scripts/ensure-installed.py"
    # scripts/verdict-installation.json = ÉTAT RUNTIME réécrit par la
    # certification (R2g l'exécute dans ce harnais même) — exclu des
    # invariants (convention task120 « états runtime documentés »).
    runtime = {"scripts/verdict-installation.json"}
    deltas = [c for c, (s, _) in golden.items()
              if c != cible and c not in runtime and sha(MP / c) != s]
    F("R2_golden_invariant", not deltas,
      f"{len(golden) - 2} cibles invariantes inchangées (1 correctif contrôlé "
      f"+ 1 état runtime exclus) — deltas {deltas[:2]}")
    if sha(GARDE) == golden[cible][0]:
        F("R2_cible_correctif_controlee", True,
          "byte-identique au golden (pré-correctif)")
    else:
        o_cur = len(GARDE.read_bytes())
        o_gold = golden[cible][1]
        ok_ctrl = (abs(o_cur - o_gold) < 400
                   and 'QUIET = "--quiet" in sys.argv' in ei_txt
                   and "def emettre" in ei_txt and n_kb_reads == 1)
        F("R2_cible_correctif_controlee", ok_ctrl,
          f"delta {o_cur - o_gold:+d} o — chaîne P5-P3 ligne 117 verbatim "
          f"{'préservée' if 'QUIET = \"--quiet\" in sys.argv' in ei_txt else 'PERDUE'}"
          f" — kb.read_text ×{n_kb_reads}")

    # ---------- verdict ----------
    n_pass = sum(1 for r in RESULTS if r["verdict"] == "PASS")
    verdict = "PASS" if n_pass == len(RESULTS) else "FAIL"
    rap = {
        "tache": "task122-tests-pm-e1-install-via-genplan",
        "directive": "trace 1a24a99a24fa9241 — item 1 : PM-INSTALL + "
                     "E1-INSTALL performances optimales, zéro redondance",
        "verdict": verdict,
        "controles": f"{n_pass}/{len(RESULTS)}",
        "tests": RESULTS,
        "perfs_ms": {"garde_medianes": med, "seuil_task120_ms": seuil_task120},
        "mesures_tokens": {"fastpath_pminstall": fp_t,
                           "pmi_integral": pmi_t, "reprise": reprise_t},
        "defauts": {"A1_double_lecture_kb": n_kb_reads != 1,
                    "A2_affectation_morte": "BASE_MARQUEUR" in ei_txt},
        "golden_master": "scripts/golden-master-task122/avant-sha.txt",
    }
    RAPPORT.write_text(json.dumps(rap, ensure_ascii=False, indent=2),
                       encoding="utf-8")
    print(f"\nVERDICT : {verdict} ({n_pass}/{len(RESULTS)}) — rapport {RAPPORT}")
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
