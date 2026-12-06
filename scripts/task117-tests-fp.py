#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
Référence canonique : « mon skill X » = forme installée skills/X/, JAMAIS le PM.
"""

# -*- coding: utf-8 -*-
"""Task 117 — Batterie de tests fonctionnels (F) et de performances (P).

Directive propriétaire trace 1a245bbff4d81b01 (« génère + teste (fonctionnel et
performances) les éléments créés/modifiés dans cette requête et la précédente —
vérifier leurs impacts sur les performances de l'écosystème, corriger leurs failles,
optimiser leurs fonctionnements internes ») + réapplication post-S3 (traces
1a24a314fea8000d / 1a24a37555125d15).

Périmètres testés (état disque courant, KO-L003) : garde É1-INSTALL ×3 modes,
formes v3.50.0 (SKILL.md) / v1.10.10 (PM-INSTALL) / v1.7.50 (SHARED),
KB/ECO_SKILLS/PM/ULTRA, archive scellée round-trip, citations vives sans stale,
arbitre conformité P2-P8 (53 contrôles), réapplication corpus (SHA round-trip),
baselines avant P2-P8 (SKILL.md 46 841 o / PM-INSTALL 67 352 o).

Sortie : download/rapport-task117-tests-fp.json — codes retour : 0 = PASS, 1 = FAIL.
Idempotent (lecture seule sauf sortie rapport), stdlib uniquement.
"""
import json
import subprocess
import sys
import time
import zipfile
from pathlib import Path

RACINE = Path("/home/z/my-project")
SKILL = RACINE / "skills/gen-plan/SKILL.md"
GARDE = RACINE / "skills/gen-plan/scripts/ensure-installed.py"
PMI = RACINE / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"
SHARED = RACINE / "skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md"
PM50 = RACINE / "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md"
ULTRA = RACINE / "skills/@mon-ecosysteme/PROMPT-ULTRA-MAITRE-ORCHESTRATION.md"
KB = RACINE / "skills/KNOWLEDGE.md"
ARCHIVE = RACINE / "download/mon-ecosysteme_archive.zip"
RAPPORT = RACINE / "download/rapport-task117-tests-fp.json"
ROUTAGE = RACINE / "skills/gen-plan/scripts/routage-skills-agents.py"

BASELINE_SKILL = 46841   # octets avant P2-P8
BASELINE_PMI = 67352     # octets avant P2-P8

tests = []


def F(nom, condition, detail=""):
    tests.append({"type": "F", "nom": nom, "verdict": "PASS" if condition else "FAIL",
                  "detail": detail})
    return bool(condition)


def garde(mode_extra=None):
    cmd = [sys.executable, str(GARDE), "--check"] + (mode_extra or [])
    return subprocess.run(cmd, capture_output=True, text=True, timeout=30)


def main():
    # F1 — garde ×3 modes
    r1 = garde()
    try:
        d1 = json.loads(r1.stdout.strip().splitlines()[0])
        F("F1_garde_check", r1.returncode == 0 and d1.get("verdict") == "INSTALLE", d1.get("verdict", "?"))
    except Exception as exc:
        F("F1_garde_check", False, str(exc)[:120])
    r1q = garde(["--quiet"])
    try:
        d1q = json.loads(r1q.stdout.strip())
        F("F1_garde_quiet", r1q.returncode == 0 and list(d1q.keys()) == ["verdict"], r1q.stdout.strip())
    except Exception as exc:
        F("F1_garde_quiet", False, str(exc)[:120])
    r1m = subprocess.run([sys.executable, str(GARDE), "--marqueur"], capture_output=True, text=True, timeout=30)
    F("F1_garde_marqueur", r1m.returncode == 0 and "MARQUEUR-CONCORDANT" in r1m.stdout,
      r1m.stdout.strip()[:90])
    # F2 — formes v3.50.0 / v1.10.10 / v1.7.50
    sk = SKILL.read_text(encoding="utf-8")
    F("F2_skill_350", "version: 3.50.0" in sk and "## §0 — Contexte Système (SHARED v1.7.50)" in sk,
      f"{len(sk.encode('utf-8'))} o")
    pmi = PMI.read_text(encoding="utf-8")
    F("F2_pmi_11010", "Version : 1.10.10" in pmi and "FAST-PATH (P1 + P8" in pmi, f"{len(pmi.encode('utf-8'))} o")
    sh = SHARED.read_text(encoding="utf-8")
    F("F2_shared_1750", "> **Version** : 1.7.50" in sh and "Règle d'installation via la garde" in sh, "v1.7.50 + P8")
    # F3 — KB / ECO_SKILLS / PM / ULTRA
    kb = KB.read_text(encoding="utf-8")
    F("F3_kb_350", "\n## gen-plan v3.50.0" in kb)
    F("F3_ecoskills_350", '"gen-plan": "3.50.0"' in (RACINE / "scripts/check-ecosysteme-integrity.py").read_text(encoding="utf-8"))
    F("F3_pm_350", PM50.exists() and "v3.50.0" in PM50.read_text(encoding="utf-8")[:600]
      and 1200 <= (PM50.read_text(encoding="utf-8").count("\n") + 1) <= 1900, f"{PM50.stat().st_size} o")
    F("F3_ultra_1750", "1.7.50" in ULTRA.read_text(encoding="utf-8"))
    # F4 — archive round-trip byte-exact (9 entrées)
    with zipfile.ZipFile(ARCHIVE) as z:
        noms = [n for n in z.namelist() if not n.endswith("/")]
        F("F4_archive_9", len(noms) == 9, f"{len(noms)} entrées")
        octet_ok = all((RACINE / "skills/@mon-ecosysteme" / Path(n).name).read_bytes() == z.read(n)
                       for n in noms)
        F("F4_archive_roundtrip", octet_ok, "9/9 byte-identiques au corpus")
    # F5 — citations vives sans stale + PM v3.49.0 archivé R4
    import re
    stales = []
    for sp in sorted((RACINE / "skills").glob("*/SKILL.md")):
        if sp.parent.name == "@mon-ecosysteme":
            continue
        for i, line in enumerate(sp.read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r"gen-plan v(\d+\.\d+\.\d+)(\+?)", line):
                HIST = ("N34", "historique", "intégration", "TRAÇABILITÉ", "lignage", "consignation",
                        "d'alors", "Task 1", "Task 2", "figé", "PM figé", "estampille", "révision",
                        "N20", "N23", "N28")
                if m.group(1) != "3.50.0" and not m.group(2) and not any(mk in line for mk in HIST):
                    stales.append(f"{sp.parent.name}:{i}")
    F("F5_citations_sans_stale", not stales, ", ".join(stales[:3]) or "0 ligne vive stale")
    F("F5_pm49_historique", (RACINE / "skills/@historique/prompts-maitres/gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md").exists()
      and not (RACINE / "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md").exists(), "R4 — retrait sanctionné")
    # F6 — arbitre conformité P2-P8 (53 contrôles) + certification marqueur
    r6 = subprocess.run([sys.executable, str(RACINE / "scripts/verifier-application-p2p8.py")],
                        capture_output=True, text=True, timeout=120)
    F("F6_arbitre_p2p8", r6.returncode == 0 and "53 PASS / 0 FAIL" in r6.stdout,
      r6.stdout.strip().splitlines()[-1] if r6.stdout else r6.stderr[-120:])
    import hashlib
    marqueur = json.loads((RACINE / "scripts/verdict-installation.json").read_text(encoding="utf-8"))
    F("F6_marqueur_verte", marqueur.get("certification_verte") is True, marqueur.get("date_iso"))
    # F7 — réapplication déterministe : taille finale == 30 610 o (passes 1-7) + 3 o (correctif PEK .md, contrôle 5c session 4 — journal-fails 10:20Z)
    taille = len(sk.encode("utf-8"))
    F("F7_reapplication_30613", taille == 30613,
      f"{taille} o == 30 610 o (passes condensation) + 3 o (extension PEK .md, contrôle 5c)")
    # F8 — routage É5 (scénario réel)
    r8 = subprocess.run([sys.executable, str(ROUTAGE), "--tache", "traduire un pdf chinois en français",
                         "--format", "json"], capture_output=True, text=True, timeout=30)
    try:
        d8 = json.loads(r8.stdout)
        F("F8_routage", r8.returncode == 0 and d8.get("verdict_complexite") in ("SIMPLE", "MOYEN", "COMPLEXE"),
          d8.get("verdict_complexite", "?"))
    except Exception as exc:
        F("F8_routage", False, str(exc)[:120])

    # — Performances (mesurées, jamais estimées à la main) —
    perfs = {}
    # P1 — latence garde --quiet vs --check (×5, médiane, ms)
    def mediane(xs):
        xs = sorted(xs)
        n = len(xs)
        return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2
    lat_quiet, lat_check = [], []
    for _ in range(5):
        t0 = time.perf_counter(); garde(["--quiet"]); lat_quiet.append((time.perf_counter() - t0) * 1000)
        t0 = time.perf_counter(); garde(); lat_check.append((time.perf_counter() - t0) * 1000)
    perfs["garde_quiet_ms_mediane"] = round(mediane(lat_quiet), 1)
    perfs["garde_check_ms_mediane"] = round(mediane(lat_check), 1)
    F("P1_garde_latence", perfs["garde_check_ms_mediane"] < 1000.0,
      f"--quiet {perfs['garde_quiet_ms_mediane']} ms / --check {perfs['garde_check_ms_mediane']} ms (cible < 1000 ms §1.17)")
    # P2 — empreinte sortie --quiet (~30 tokens : verdict/4)
    out_q = json.loads(garde(["--quiet"]).stdout)
    tokens = len(json.dumps(out_q)) // 4
    perfs["garde_quiet_tokens"] = tokens
    F("P2_quiet_tokens", tokens <= 30, f"{tokens} tokens (cible ≈ 30, P3)")
    # P3 — gains de poids vs baselines avant P2-P8
    g_skill = BASELINE_SKILL - taille
    g_pmi = BASELINE_PMI - len(pmi.encode("utf-8"))
    perfs["gain_genplan_octets"] = g_skill
    perfs["gain_pminstall_octets"] = g_pmi
    F("P3_gain_genplan", taille == 30613 and g_skill == BASELINE_SKILL - 30613,
      f"SKILL.md {BASELINE_SKILL} → {taille} o (−{g_skill} o, −{100*g_skill/BASELINE_SKILL:.1f} %)")
    F("P3_gain_pminstall", g_pmi == BASELINE_PMI - 40810,
      f"PM-INSTALL {BASELINE_PMI} → 40 810 o (−{g_pmi} o, −{100*g_pmi/BASELINE_PMI:.1f} %)")
    # P4 — temps certification complète + integrity (murale)
    t0 = time.perf_counter()
    subprocess.run([sys.executable, str(RACINE / "scripts/check-ecosysteme-integrity.py")],
                   capture_output=True, text=True, timeout=180)
    perfs["integrity_s"] = round(time.perf_counter() - t0, 2)
    F("P4_integrity_temps", perfs["integrity_s"] < 60, f"{perfs['integrity_s']} s (cible < 60 s)")
    # P5 — idempotence du rapport (×2 régénérations identiques hors timing)
    nf = sum(1 for x in tests if x["verdict"] == "FAIL")
    rapport = {"tache": "Task 117 tests F+P (réapplication post-S3 incluse)",
               "trace": "1a245bbff4d81b01 + 1a24a314fea8000d + 1a24a37555125d15",
               "synthese": {"total": len(tests), "pass": len(tests) - nf, "fail": nf},
               "performances": perfs, "tests": tests}
    RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x in tests:
        print(("PASS " if x["verdict"] == "PASS" else "FAIL ") + x["nom"]
              + (" — " + x["detail"] if x["detail"] else ""))
    print(f"\nPERF : {json.dumps(perfs, ensure_ascii=False)}")
    print(f"VERDICT : {rapport['synthese']['pass']}/{len(tests)} PASS"
          + (" — FAIL détectés" if nf else ""))
    return 0 if nf == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
