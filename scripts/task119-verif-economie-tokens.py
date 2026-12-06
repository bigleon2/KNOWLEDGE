#!/usr/bin/env python3
"""Task 119 — harnais de vérification : l'économie de #token des modifications P2-P8 est-elle vraiment effective ?

Mesures sur contenu RÉEL (baseline pré-P2-P8 extraite du miroir KNOWLEDGE-repo @ bd988fbc,
SHA-vérifiée contre scripts/golden-master-p2p8/avant-sha.txt — jamais de mémoire supposée).
Méthode d'estimation : tokens = octets // 4 (méthode harnais task117 P2, cohérente avant/après).
Idempotent ×2 ; lecture seule (R2 — SHA des cibles inchangés avant/après).
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

from __future__ import annotations
import hashlib
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/z/my-project")
MIRROR = ROOT / "KNOWLEDGE-repo"
COMMIT = "bd988fbc"
RAPPORT = ROOT / "download" / "rapport-task119-verif-economie-tokens.json"
GOLDEN = ROOT / "scripts" / "golden-master-task119"

# Baselines pré-P2-P8 attendues (golden master scripts/golden-master-p2p8/avant-sha.txt)
SHA_SKILL_OLD = "6f90612617d00608370f11bcdfb983b2f919cc32b74695e855b136312d2793bb"
SHA_PMI_OLD = "acdcc0e33902fc917bbd9730385680c2a93c59cb336abc1095f3b9ebcbe907c2"
TAILLE_SKILL_OLD = 46841
TAILLE_PMI_OLD = 67352

CIBLES = [
    "skills/gen-plan/SKILL.md",
    "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md",
    "skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md",
    "skills/gen-plan/references/grille-token.md",
    "skills/gen-plan/references/protocoles-detailles.md",
    "skills/gen-plan/references/journal-versions.md",
    "skills/gen-plan/scripts/ensure-installed.py",
    "scripts/verdict-installation.json",
]

tests: list[dict] = []
perfs: dict = {}


def F(nom: str, condition: bool, detail: str = "") -> bool:
    tests.append({"type": "M" if nom.startswith("M") else "F", "nom": nom,
                  "verdict": "PASS" if condition else "FAIL", "detail": detail})
    return bool(condition)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def run(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, cwd=cwd, timeout=60)


def git_show(path: str) -> bytes | None:
    r = run(["git", "show", f"{COMMIT}:{path}"], cwd=MIRROR)
    return r.stdout if r.returncode == 0 else None


def garde(args: list[str]) -> subprocess.CompletedProcess:
    return run([sys.executable, str(ROOT / "skills/gen-plan/scripts/ensure-installed.py"), "--check"] + args)


def tokens(octets: int) -> int:
    return octets // 4


def golden_master() -> dict:
    if not GOLDEN.exists():
        GOLDEN.mkdir(parents=True)
        lignes = []
        for c in CIBLES:
            p = ROOT / c
            lignes.append(f"{sha(p.read_bytes())}  {c}")
        (GOLDEN / "avant-sha.txt").write_text("\n".join(lignes) + "\n")
    lignes = (GOLDEN / "avant-sha.txt").read_text().strip().splitlines()
    return {l.split("  ")[1]: l.split("  ")[0] for l in lignes}


def main() -> int:
    golden = golden_master()

    # F1 — garde ×3 modes (fondation : la voie de reprise mesurée doit être fonctionnelle)
    r_c = garde([])
    r_q = garde(["--quiet"])
    r_m = garde(["--marqueur"])
    F("F1_garde_3modes", r_c.returncode == 0 and r_q.returncode == 0 and r_m.returncode == 0,
      f"check {r_c.returncode} / quiet {r_q.returncode} / marqueur {r_m.returncode}")

    # F2 — formes v3.50.0 présentes aux tailles attendues
    tailles = {c: (ROOT / c).stat().st_size for c in CIBLES}
    F("F2_formes_v3500",
      30600 <= tailles["skills/gen-plan/SKILL.md"] <= 30620
      and tailles["skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"] == 40810
      and tailles["skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md"] == 59959,
      f"SKILL {tailles['skills/gen-plan/SKILL.md']} / PMI {tailles['skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md']} / SHARED {tailles['skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md']}")

    # F3 — baseline pré-P2-P8 du miroir SHA-vérifiée (D1 : contenu réel, jamais mémoire supposée)
    old_skill = git_show("skills/gen-plan/SKILL.md")
    old_pmi = git_show("skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md")
    F("F3_baseline_miroir_sha",
      old_skill is not None and old_pmi is not None
      and sha(old_skill) == SHA_SKILL_OLD and len(old_skill) == TAILLE_SKILL_OLD
      and sha(old_pmi) == SHA_PMI_OLD and len(old_pmi) == TAILLE_PMI_OLD,
      f"SKILL old {len(old_skill)} o SHA {'OK' if sha(old_skill) == SHA_SKILL_OLD else 'KO'} ; PMI old {len(old_pmi)} o SHA {'OK' if sha(old_pmi) == SHA_PMI_OLD else 'KO'}")

    # F4 — baselines documentées à ≥ 2 sources (provenance KO-L003)
    worklog = (ROOT / "worklog.md").read_text()
    rapport_p2p8 = (ROOT / "download/rapport-application-p2p8.md").read_text()
    F("F4_provenance_baselines",
      "46 841" in worklog and "46 841" in rapport_p2p8
      and "67 352" in worklog and "67 352" in rapport_p2p8,
      "worklog + rapport-application-p2p8.md citent 46 841 et 67 352")

    # F5 — contingences P5 présentes grille-token.md
    grille = (ROOT / "skills/gen-plan/references/grille-token.md").read_text()
    F("F5_contingences_p5", "300-800" in grille and "50 000" in grille,
      "reprise 300-800 / réinstallation ≈ 50 000 présentes")

    # F6 — pointeurs disclosure présents dans le SKILL.md condensé
    skill_new = (ROOT / "skills/gen-plan/SKILL.md").read_text()
    pointeurs = ["references/protocoles-detailles.md", "references/journal-versions.md",
                 "references/grille-token.md"]
    F("F6_pointeurs_disclosure", all(p in skill_new for p in pointeurs),
      "3 pointeurs references/ cités")

    # F7 — fast-path présent en tête du PM-INSTALL
    pmi_new_bytes = (ROOT / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md").read_bytes()
    lignes_pmi = pmi_new_bytes.split(b"\n")
    idx_fast = next(i for i, l in enumerate(lignes_pmi) if b"FAST-PATH" in l)
    octets_fast = sum(len(l) + 1 for l in lignes_pmi[: idx_fast + 1])
    F("F7_fastpath_tete", idx_fast < 20, f"ligne {idx_fast + 1} — lecture courte = {octets_fast} o")

    # M1 — économie SKILL.md (revendiqué −34,6 %, seuil ≥ 30 %)
    n_new = tailles["skills/gen-plan/SKILL.md"]
    t_old, t_new = tokens(TAILLE_SKILL_OLD), tokens(n_new)
    gain1 = round((TAILLE_SKILL_OLD - n_new) * 100 / TAILLE_SKILL_OLD, 1)
    F("M1_economie_skill", gain1 >= 30.0,
      f"{t_old} → {t_new} tokens ({TAILLE_SKILL_OLD} → {n_new} o) = −{gain1} %")

    # M2 — économie PM-INSTALL (revendiqué −39,4 %, seuil ≥ 30 %)
    n_pmi = tailles["skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"]
    t2_old, t2_new = tokens(TAILLE_PMI_OLD), tokens(n_pmi)
    gain2 = round((TAILLE_PMI_OLD - n_pmi) * 100 / TAILLE_PMI_OLD, 1)
    F("M2_economie_pmi", gain2 >= 30.0,
      f"{t2_old} → {t2_new} tokens ({TAILLE_PMI_OLD} → {n_pmi} o) = −{gain2} %")

    # M3 — fast-path : lecture courte vs lecture complète (seuil ≥ 85 %)
    t_fast, t_full_new, t_full_old = tokens(octets_fast), tokens(n_pmi), tokens(TAILLE_PMI_OLD)
    gain3 = round((TAILLE_PMI_OLD - octets_fast) * 100 / TAILLE_PMI_OLD, 1)
    F("M3_fastpath_economie", gain3 >= 85.0,
      f"lecture courte {t_fast} tokens vs voie ancienne complète {t_full_old} tokens = −{gain3} %")

    # M4 — empreinte garde --quiet (revendiqué ~30 tokens, P3)
    oct_q = len(r_q.stdout.strip())
    t_q = tokens(oct_q)
    F("M4_quiet_tokens", t_q <= 30, f"sortie {oct_q} o = {t_q} tokens (cible ≤ 30)")

    # M5 — voie de reprise mesurable ≤ 800 tokens (plafond contingence P5)
    oct_m = len(r_m.stdout.strip())
    oct_v = tailles["scripts/verdict-installation.json"]
    t_reprise = t_q + tokens(oct_m) + tokens(oct_v)
    F("M5_reprise_plafond", t_reprise <= 800,
      f"quiet {t_q} + marqueur {tokens(oct_m)} + verdict {tokens(oct_v)} = {t_reprise} tokens ≤ 800")

    # M6 — ratio réinstallation / reprise ≥ ×60 (contingence réinstallation ≈ 50 000)
    ratio = round(50000 / max(t_reprise, 1))
    F("M6_ratio_reprise_reinstall", ratio >= 60, f"50 000 / {t_reprise} = ×{ratio}")

    # M7 — disclosure à la demande : charge déplacée R4 quantifiée
    refs = ["skills/gen-plan/references/grille-token.md",
            "skills/gen-plan/references/protocoles-detailles.md",
            "skills/gen-plan/references/journal-versions.md"]
    t_refs = tokens(sum(tailles[r] for r in refs))
    ancien_portait_tables = bool(re.search(rb"Answer key E1|hooks patterns|E7-DISP", old_skill))
    F("M7_disclosure_demande",
      t_refs > t_new and ancien_portait_tables,
      f"tables R4 = {t_refs} tokens à la demande (> SKILL.md {t_new}) ; ancien SKILL.md portait les tables intégrales : {'oui' if ancien_portait_tables else 'non'}")

    # R2 — 0 mutation : SHA des cibles inchangés
    apres = {c: sha((ROOT / c).read_bytes()) for c in CIBLES}
    F("R2_non_regression", all(apres[c] == golden[c] for c in CIBLES),
      f"{len(CIBLES)} cibles SHA inchangées avant/après")

    # Latences (informationnel — mesuré, seuil < 1 s §1.17)
    lats = {"check": [], "quiet": [], "marqueur": []}
    for _ in range(3):
        for nom, args in (("check", []), ("quiet", ["--quiet"]), ("marqueur", ["--marqueur"])):
            import time
            t0 = time.perf_counter()
            garde(args)
            lats[nom].append((time.perf_counter() - t0) * 1000)
    perfs.update({f"garde_{k}_ms_mediane": round(statistics.median(v), 1) for k, v in lats.items()})

    total = len(tests)
    passes = sum(1 for t in tests if t["verdict"] == "PASS")
    rapport = {
        "tache": "task119-verif-economie-tokens",
        "verdict": "PASS" if passes == total else "FAIL",
        "controles": f"{passes}/{total}",
        "methode_tokens": "octets // 4 (harnais task117 P2)",
        "baseline_source": f"git show {COMMIT}:… (miroir KNOWLEDGE-repo) — SHA golden master vérifiés",
        "mesures": {
            "skill_tokens": {"avant": t_old, "apres": t_new, "gain_pct": gain1},
            "pmi_tokens": {"avant": t2_old, "apres": t2_new, "gain_pct": gain2},
            "fastpath_tokens": {"lecture_courte": t_fast, "voie_ancienne": t_full_old, "gain_pct": gain3},
            "garde_quiet_tokens": t_q,
            "reprise_tokens": {"quiet": t_q, "marqueur": tokens(oct_m), "verdict": tokens(oct_v), "total": t_reprise},
            "ratio_reprise_vs_reinstallation": f"×{ratio}",
            "disclosure_a_la_demande_tokens": t_refs,
        },
        "tests": tests,
        "perfs_ms": perfs,
        "golden_master": "scripts/golden-master-task119/avant-sha.txt",
    }
    RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n")
    print(f"TASK119 — {rapport['verdict']} : {passes}/{total} contrôles PASS")
    for t in tests:
        if t["verdict"] != "PASS":
            print(f"  FAIL {t['nom']} — {t['detail']}")
    return 0 if passes == total else 1


if __name__ == "__main__":
    sys.exit(main())
