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
"""Task 118 — Harnais étendu (addition pure) : tests F+P des éléments créés/modifiés
dans la requête PRÉCÉDENTE (session 8 — réapplication post-S3 + chaîne Task 117).

Directive propriétaire trace 1a24a478765056b9 (« génère + teste fonctionnel et de
performances les éléments créés/modifiés dans ma requête précédente — vérifier leurs
impacts sur les performances de l'écosystème, corriger leurs failles, optimiser leurs
fonctionnements internes »).

Périmètres (angles morts du harnais task117-tests-fp.py, KO-L003) :
  (F) idempotence propre ×2 des 4 éditeurs/restaurateurs task117 (SHA byte-identiques)
  (F) arbitre correct-work verifier-cw-task117.py rc=0 ×2
  (F) clones présents, non vides, en-têtes conformes + régénération clone-all byte-exacte
  (P) latence par script (médiane ×3) + suite d'arbitres écosystème
  (P) identité d'état avant/après = 0 régression (R2)

Sortie : download/rapport-task118-tests-fp-precedente.json — 0 = PASS, 1 = FAIL.
Idempotent, stdlib uniquement. AUCUNE modification d'arbitre existant (addition pure).
"""
import json
import subprocess
import sys
import time
from pathlib import Path

RACINE = Path("/home/z/my-project")
GOLDEN = RACINE / "scripts/golden-master-task118/avant-sha.txt"
RAPPORT = RACINE / "download/rapport-task118-tests-fp-precedente.json"

EDITEURS = [
    ("task117-restauration-corpus.py", "restauration corpus"),
    ("task117-recalibrations.py", "recalibrations cascade"),
    ("task117-registre-contingences.py", "registre contingences"),
    ("task117-garde-p3-p7.py", "garde P3/P7"),
]
NON_IDENTITY = {"verdict-installation.json"}  # horodatage courant, hors identité d'état

tests = []


def F(nom, condition, detail=""):
    tests.append({"type": "F", "nom": nom, "verdict": "PASS" if condition else "FAIL",
                  "detail": detail})
    return bool(condition)


def run(script, timeout=180):
    return subprocess.run([sys.executable, str(RACINE / "scripts" / script)],
                          capture_output=True, text=True, timeout=timeout)


def mediane(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def sha_dossier_cibles():
    """SHA-256 des cibles d'identité d'état (golden + corpus complet)."""
    import hashlib
    ent = {}
    for ligne in GOLDEN.read_text(encoding="utf-8").splitlines():
        h, _, p = ligne.partition("  ")
        f = RACINE / p
        if f.exists():
            ent[str(p)] = hashlib.sha256(f.read_bytes()).hexdigest()
    return ent


def main():
    # — Fonctionnel —
    # F1 — idempotence ×2 des 4 éditeurs : rc=0 aux deux passages, état byte-identique
    golden_avant = sha_dossier_cibles()
    for script, label in EDITEURS:
        rcs, ok_sha = [], True
        for _ in range(2):
            r = run(script)
            rcs.append(r.returncode)
        apres = sha_dossier_cibles()
        divergents = [k for k, v in golden_avant.items()
                      if k not in NON_IDENTITY and apres.get(k) != v]
        ok_sha = not divergents
        F(f"F1_{Path(script).stem}", rcs == [0, 0] and ok_sha,
          f"rc={rcs} ; " + ("état byte-identique" if ok_sha
                            else f"divergences: {divergents[:2]}"))
    # F2 — arbitre correct-work (17 contrôles) ×2
    cw = [run("verifier-cw-task117.py", timeout=300) for _ in range(2)]
    cw_ok = all(r.returncode == 0 for r in cw)
    dernier = cw[-1].stdout.strip().splitlines()[-1] if cw[-1].stdout else cw[-1].stderr[-100:]
    F("F2_verifier_cw_task117", cw_ok, dernier)
    # F3 — clones : présence, non-vides, en-tête clone-chat
    clones = ["mon-ecosysteme-task117-clone-2026-12-06.md",
              "mon-ecosysteme-task117-clone-themes-index-2026-12-06.md",
              "mon-ecosysteme-task117-clone-theme-task117-cloture-2026-12-06.md",
              "mon-ecosysteme-task117-clone-theme-optimisation-gen-plan-2026-12-06.md",
              "mon-ecosysteme-task117-clone-theme-flowith-install-2026-12-06.md",
              "mon-ecosysteme-task117-clone-theme-application-p2-p8-reapplication-2026-12-06.md"]
    etat_clones = []
    for n in clones:
        f = RACINE / "download" / n
        if not f.exists() or f.stat().st_size == 0:
            etat_clones.append(f"{n}: absent/vide")
        elif "clone-chat" not in f.read_text(encoding="utf-8")[:4000].lower():
            etat_clones.append(f"{n}: en-tête non conforme")
    F("F3_clones_6", not etat_clones, "; ".join(etat_clones[:2]) or "6/6 conformes")
    # F4 — régénération clone-all byte-exacte (mécanisme §5, idempotent)
    avant_clones = {n: (RACINE / "download" / n).read_bytes()
                    for n in clones if (RACINE / "download" / n).exists()}
    r4 = run("task117-clone-all.py", timeout=300)
    apres_clones = {n: (RACINE / "download" / n).read_bytes()
                    for n in clones if (RACINE / "download" / n).exists()}
    F("F4_cloneall_byteexact", r4.returncode == 0 and avant_clones == apres_clones
      and len(apres_clones) == 6,
      f"rc={r4.returncode} ; {len(apres_clones)}/6 régénérés"
      + (" identiques" if avant_clones == apres_clones else " DIVERGENTS"))
    # F5 — identité d'état finale (R2) : golden = après toute la batterie
    golden_apres = sha_dossier_cibles()
    divergences = [k for k, v in golden_apres.items()
                   if k not in NON_IDENTITY and golden_avant.get(k) != v]
    F("F5_identite_etat_R2", not divergences,
      ", ".join(divergences[:2]) or f"{len(golden_apres)} cibles byte-identiques")

    # — Performances —
    perfs = {}
    for script, label in EDITEURS:
        lat = []
        for _ in range(3):
            t0 = time.perf_counter()
            run(script)
            lat.append((time.perf_counter() - t0) * 1000)
        perfs[script] = round(mediane(lat), 1)
    F("P1_editeurs_latence", all(v < 60000 for v in perfs.values()),
      " ; ".join(f"{k}={v} ms" for k, v in perfs.items()) + " (cible < 60 s chacun)")
    lat = []
    for _ in range(3):
        t0 = time.perf_counter()
        run("verifier-cw-task117.py", timeout=300)
        lat.append(time.perf_counter() - t0)
    perfs["verifier-cw-task117_s"] = round(mediane(lat), 2)
    F("P2_verifier_cw_latence", perfs["verifier-cw-task117_s"] < 120,
      f"{perfs['verifier-cw-task117_s']} s (cible < 120 s)")
    # P3 — suite d'arbitres écosystème (integrity + certification complète)
    t0 = time.perf_counter()
    r_int = run("check-ecosysteme-integrity.py", timeout=180)
    t_int = time.perf_counter() - t0
    t0 = time.perf_counter()
    r_cert = run("certification-complete.py", timeout=600)
    t_cert = time.perf_counter() - t0
    perfs["integrity_s"] = round(t_int, 2)
    perfs["certification_s"] = round(t_cert, 2)
    F("P3_suite_arbitres", r_int.returncode == 0 and r_cert.returncode == 0
      and (t_int + t_cert) < 300,
      f"integrity {t_int:.2f} s + certification {t_cert:.2f} s (cible suite < 300 s)")

    nf = sum(1 for x in tests if x["verdict"] == "FAIL")
    rapport = {"tache": "Task 118 — tests F+P des éléments de la requête précédente",
               "trace": "1a24a478765056b9",
               "synthese": {"total": len(tests), "pass": len(tests) - nf, "fail": nf},
               "performances": perfs, "tests": tests}
    RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=1) + "\n",
                       encoding="utf-8")
    for x in tests:
        print(("PASS " if x["verdict"] == "PASS" else "FAIL ") + x["nom"]
              + (" — " + x["detail"] if x["detail"] else ""))
    print(f"\nPERF : {json.dumps(perfs, ensure_ascii=False)}")
    print(f"VERDICT : {rapport['synthese']['pass']}/{len(tests)} PASS"
          + (" — FAIL détectés" if nf else ""))
    return 0 if nf == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
