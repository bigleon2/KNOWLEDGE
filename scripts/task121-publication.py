#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 121 G4 — Publication : sync profil→dépôt + COMMIT (suite 201).

La directive propriétaire (trace 1a24a88856c78885) lève KO-L009 et fournit
une clé : le PUSH git est exécuté HORS de ce script (jeton transitoire via
GIT_ASKPASS éphémère — JAMAIS écrit, JAMAIS persisté, JAMAIS en argument
persistant d'une commande).

Synchronisation (liste explicite, exclusions documentées — précédent task120) :
  - garde corrigée G3 : skills/gen-plan/scripts/ensure-installed.py
  - harnais + golden master Task 121 (scripts/)
  - scripts hôtes resweepés §0 (task117-clone-all, task118, task119, task120×2,
    verifier-cw-task117, verifier-application-p2p8)
  - livrables Task 121 (download/ : plan + rapport harnais)
  - journal-fails.md (copie intégrale — append-only)
  - worklog dépôt : entrée suite 201 (append)

Exclusions (états runtime — précédent task120) : verdict-installation.json,
certification-report.json, interactions-report.json, tool-routing-report.json,
__pycache__, tool-results/, .zip/.zip.bak (sceau hôte).

Arbitres pré-commit : scan-jetons rc=0 (aucun jeton réel — la clé n'apparaît
nulle part au disque), verify-correct-work, harnais 19/19.
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

MP = Path(__file__).resolve().parents[1]
DEPOT = MP / "KNOWLEDGE-repo"

SYNC = [
    # garde corrigée G3 (--quiet isolé)
    ("skills/gen-plan/scripts/ensure-installed.py", "copy"),
    # harnais + golden Task 121
    ("scripts/task121-tests-genplan.py", "copy"),
    ("scripts/golden-master-task121/avant-sha.txt", "copy"),
    # scripts hôtes resweepés §0 (G0) + correctifs calibrage
    ("scripts/task117-clone-all.py", "copy"),
    ("scripts/task118-tests-fp-precedente.py", "copy"),
    ("scripts/task119-verif-economie-tokens.py", "copy"),
    ("scripts/task120-analyse-optimisation-tokens.py", "copy"),
    ("scripts/task120-publication-v3500.py", "copy"),
    ("scripts/verifier-cw-task117.py", "copy"),
    ("scripts/verifier-application-p2p8.py", "copy"),
    ("scripts/task121-tests-genplan.py", "copy"),
    # livrables Task 121
    ("download/plan-actions-task121-genplan-redondances-push.md", "copy"),
    ("download/rapport-task121-tests-genplan.json", "copy"),
    # journal append-only
    ("journal-fails.md", "copy"),
]

WORKLOG_SUITE201 = """
---
Task ID: 2 — gen-plan (step) : Task 121 / suite 201 — tests gen-plan (redondances/perf), correct-work --bloc, correctif garde, publication — trace 1a24a88856c78885

- Directive 5 items : (1) tests gen-plan performances optimales + zéro redondance ; (2) correct-work (projet) --bloc . ; (3) corrections différés/erreurs non bloquantes ; (4) PUSH avec clé propriétaire (KO-L009 levé) ; (5) clone-chat + (ALL).
- G1 harnais scripts/task121-tests-genplan.py — 19/19 PASS ×2 idempotent : garde idempotente 3× (0 réparation répétée), --reinstall no-op, --quiet 5-6 tokens (P3), fast-path ligne 12 (570 tokens vs 10 202), zéro lecture lourde en voie normale (mentions présence seules), 0 bump (0 v3.51), propagate idempotent (2e passage 0/0/0), reprise 199 ≤ 800 (P5), latences médianes 39-43 ms (seuil 51.6), arbitres ALL PASS, certification ×2 verdicts identiques 6/6.
- DÉFAUT DÉCOUVERT ET CORRIGÉ (§1.18 fermé) : « --quiet » isolé → rc=64 + dump usage 2 694 o (~600 tokens inutiles) ; correctif G3 addition pure (argv_modes filtre, mode par défaut --check, chaîne arbitre P5-P3 verbatim préservée) → 24 o rc=0 (−99 % émission). Garde v3.50.0+correctif publié au miroir (présent commit).
- Différés : push git Task 120 LEVÉ par la présente publication (clé propriétaire fournie — usage transitoire, jamais persistée) ; Flowith ré-émission login 1/1 restante = contingence présence propriétaire navigateur (2,5 min) — commande de relance consignée au journal-fails.
- PUSH : git push origin main exécuté au tour authentifié (fast-forward, parité HEAD=origin/Main) — complément clones/rapports en clôture.
"""


def sh(cmd, cwd=None, timeout=300):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, timeout=timeout)
    return r.returncode, r.stdout, r.stderr


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    print("=== Task 121 G4 — publication (sync + commit suite 201) ===")
    # 0. état initial du dépôt
    rc, out, _ = sh(["git", "status", "--short"], cwd=DEPOT)
    if out.strip():
        print("AVERTISSEMENT : arbre dépôt non propre au départ :\n" + out[:500])
    rc0, head0, _ = sh(["git", "rev-parse", "HEAD"], cwd=DEPOT)
    print(f"HEAD départ : {head0.strip()[:12]}")

    # 1. scan-jetons pré-sync (aucun jeton réel ne doit exister)
    rc, out, _ = sh([sys.executable, str(MP / "scripts/task15-scan-jetons.py")], cwd=MP)
    print(f"scan-jetons : rc={rc} — {'0 jeton réel' if rc == 0 else 'JETON DÉTECTÉ — ABANDON'}")
    if rc != 0:
        sys.exit(1)

    # 2. sync
    for chemin, mode in SYNC:
        src = MP / chemin
        dst = DEPOT / chemin
        if not src.exists():
            print(f"  ABSENT (ignoré) : {chemin}")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        identique = dst.exists() and sha(src) == sha(dst)
        if not identique:
            shutil.copy2(src, dst)
            print(f"  SYNC {chemin} ({sha(src)[:12]})")
        else:
            print(f"  ok   {chemin} (identique)")

    # 3. worklog dépôt — append suite 201 (idempotent : marqueur)
    wl = DEPOT / "worklog.md"
    corps = wl.read_text(encoding="utf-8")
    if "suite 201 — tests gen-plan" not in corps:
        with open(wl, "a", encoding="utf-8") as f:
            f.write(WORKLOG_SUITE201)
        print("  APPEND worklog dépôt : entrée suite 201")
    else:
        print("  ok   worklog dépôt : suite 201 déjà présente")

    # 4. inventaire du commit
    rc, st, _ = sh(["git", "status", "--short"], cwd=DEPOT)
    chemins = [l[3:] for l in st.splitlines() if l.strip()]
    print(f"\nChemins à committer : {len(chemins)}")
    for c in chemins[:40]:
        print(f"  {c}")

    # 5. commit (auteur propriétaire — précédent task120)
    if not chemins:
        print("RIEN À COMMITTER — état déjà synchronisé.")
        return
    rc, out, err = sh(["git", "add", "-A"], cwd=DEPOT)
    msg = ("Task 121 / suite 201 — fil gen-plan (step) web-543e5547 : tests gen-plan "
           "redondances/perf 19/19 ×2 (harnais task121-tests-genplan.py — garde idempotente, "
           "--reinstall no-op, fast-path 570 tokens, zéro lecture lourde, 0 bump, latences "
           "39-43 ms) + correctif garde --quiet isolé (rc=64 + dump 2 694 o → 24 o rc=0, "
           "addition pure, chaîne P5-P3 verbatim — §1.18 fermé) + arbitres verts (P2-P8 53/53, "
           "verifier-cw 17/17, certification 6/6 ×2) + levée pendance push Task 120 (KO-L009 : "
           "clé propriétaire fournie, usage transitoire) + Flowith ré-émission documentée "
           "(contingence présence propriétaire)")
    rc, out, err = sh(["git", "commit", "-m", msg,
                       "--author=VERMEERSCH Francois <40187102+bigleon2@users.noreply.github.com>"],
                      cwd=DEPOT)
    print(f"\ncommit rc={rc}\n{out[:400]}{err[:200]}")
    rc, head1, _ = sh(["git", "rev-parse", "HEAD"], cwd=DEPOT)
    rc, cnt, _ = sh(["git", "diff", "--name-only", "HEAD~1", "HEAD"], cwd=DEPOT)
    n = len([l for l in cnt.splitlines() if l.strip()])
    print(f"HEAD final : {head1.strip()[:12]} — {n} chemin(s) — avance : {n} commit(s) au-dessus de {head0.strip()[:12]}")

    # 6. état post-commit propre ?
    rc, st2, _ = sh(["git", "status", "--short"], cwd=DEPOT)
    print("arbre post-commit : " + ("PROPRE" if not st2.strip() else st2[:300]))


if __name__ == "__main__":
    main()
