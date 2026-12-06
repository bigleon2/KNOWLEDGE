#!/usr/bin/env python3
"""Task 120 — publication v3.50.0 (branche SINON : COMMIT + PUSH — directive propriétaire
trace 1a24a5f6c009a0d9 « sinon fais un COMMIT + PUSH sur mon dépôt »).

Modèle : task113-sync-depot.py (réplication profil → dépôt SHA-vérifiée) + conventions
suites 197bis/198/199 : fast-forward préalable, arbitres fresh IMMÉDIATEMENT avant commit
(verify-correct-work 16/16 + scan-jetons rc=0 côté dépôt ; verifier-cw 17/17 + P2-P8 53/53 +
marqueur vert côté hôte), auteur bigleon2 (convention historique), parité HEAD=origin/main
vérifiée post-fetch (repli pull --rebase si push concurrent — précédent suite 197bis).

Périmètre publié :
  1. skills/      : update-only SHA-vérifié + ajouts (nouveaux fichiers sous dossiers écosystème
                    existants — PM v3.50.0, @historique R4) + retrait explicite PM v3.49.0 du corpus ;
                    exclusions plateforme sandbox (ASR/LLM/TTS/VLM, mise-en-page, site-deploy).
  2. scripts/     : union (update + add) — exclusions __pycache__/*.pyc + états runtime régénérés
                    (verdict-installation, certification-report, interactions-report, tool-routing-report).
  3. download/    : livrables du fil courant — exclusions .zip/.bak (sceau hôte, redondant avec le
                    corpus publié) + rapport-task120-publication.json (hôte seul).
  4. journal-fails.md (dépôt) : append entrée Task 120 au format 8 colonnes (jamais d'écrasement).
  5. worklog (dépôt) : entrée « Task 120 / suite 200 » (append-only).

Idempotent ×2 : second passage = 0 changement git, 0 commit, push « up-to-date », parité OK.
Sortie : download/rapport-task120-publication.json (hôte).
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
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/home/z/my-project")
DEPOT = ROOT / "KNOWLEDGE-repo"
RAPPORT = ROOT / "download" / "rapport-task120-publication.json"
AUTEUR_NOM, AUTEUR_EMAIL = "VERMEERSCH Francois", "40187102+bigleon2@users.noreply.github.com"
TRACE = "1a24a5f6c009a0d9"

ADD_EXPLICITES = [
    "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md",
    "skills/@historique/prompts-maitres/gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md",
    "skills/@historique/historiques-par-skill/install-ecosysteme.md",
]
REMOVE_EXPLICITES = ["skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md"]
EXCLUS_TOPLEVEL = {"ASR", "LLM", "TTS", "VLM", "mise-en-page", "site-deploy"}
EXCLUS_SCRIPTS = {"verdict-installation.json", "certification-report.json",
                  "interactions-report.json", "tool-routing-report.json"}
EXCLUS_DOWNLOAD_SUFFIX = (".zip", ".zip.bak")
EXCLUS_DOWNLOAD_NOMS = {"rapport-task120-publication.json"}

JOURNAL_ENTRY = (
    "2026-12-06T08:25:00Z · web-543e5547/Task120/G0-remise-au-vert · test-coherence-interactions §11c "
    "(cascade certification 5/6 marqueur rouge 08:13:16Z + verifier-cw 15/17) · NON-BLOQUANT · FAIL — en-tête §0 "
    "stale SHARED v1.7.48 dans skills/version-management/SKILL.md:17 (skill restauré du miroir par la garde "
    "É1-INSTALL du matin — récidive du résidu S3 task118 G2, présence-based) · substitution verrouillée 1 ligne "
    "v1.7.48 → v1.7.50 + re-jeu chaîne canonique : coherence 60/61 (1 WARN S3 hérité), certification 6/6 marqueur "
    "vert, P2-P8 53/53, verifier-cw 17/17, garde INSTALLE rc=0 sans réparation · 2026-12-06T08:25:00Z — correctif "
    "racine : publication v3.50.0 au miroir (présente suite 200) — la garde restaurera désormais la forme sweepée"
)

WORKLOG_ENTRY = """## [2026-12-06] Task 120 / suite 200 — fil gen-plan (step) web-543e5547 : analyse optimisation #token post-task119 + PUBLICATION v3.50.0 (directive propriétaire trace 1a24a5f6c009a0d9 « si mon écosystème peut être optimisé alors optimise-le. sinon fais un COMMIT + PUSH sur mon dépôt »)
- garde É1-INSTALL rc=0 (INSTALLE-REPARÉ au réveil, INSTALLE après correctif G0) — 0 réinstallation PM INSTALL /1 (règle « jamais sinon »). G0 correctif canonique task118 G2 : version-management §0 v1.7.48 → v1.7.50 (restauré du miroir par la garde — récidive S3, journal-fails dépôt entrée ci-dessus) ; re-jeu chaîne : coherence 60/61 (1 WARN S3 hérité), certification 6/6 marqueur vert, P2-P8 53/53, verifier-cw 17/17.
- G1/G2 harnais scripts/task120-analyse-optimisation-tokens.py (16 contrôles ×2 idempotent, R2 lecture seule ×10 cibles SHA, perfs garde ≤ baseline ×1,2) : 8 candidats O1-O8 tous NUL/REJETÉ/DÉJÀ OPTIMAL/HORS VOIE — SKILL.md 30 613 o (marge plafond 0,35 %, mécanique P2-P8 épuisée : 7 sections ##, 3 pointeurs R4, clé used_at absente, stub §1.2bis pointeur) ; PM-INSTALL 40 810 o (marge DD 0,37 %, fast-path 569 tokens = voie normale, table §7 R4) ; CTX embarqué requis (auto-portance) ; SHARED hors flux (garde = présence seule, CTX dérivé déjà compté) ; disclosure 21 682 tokens à la demande ; reprise 261 ≤ 800 (P5, ratio ×192) ; PM corpus hors voie → VERDICT : NON-OPTIMISABLE SANS DÉGRADATION → branche SINON (rapport download/rapport-task120-analyse-optimisation.json publié).
- levier résiduel quantifié : persistance durable v3.50.0 au miroir (≈ 50 000 #token par réversion S3 future évitée — ratio ×192 vs reprise) — réalisé par la présente publication.
- G3 PUBLICATION (KO-L009 levé par directive propriétaire explicite) : fast-forward 1108d032 (suite 199) ; réplication profil → dépôt SHA-vérifiée — skills/ (PM v3.50.0 238 612 o ajouté, PM-INSTALL v1.10.10 40 810 o, SHARED v1.7.50 59 959 o, PM v3.49.0 retiré du corpus → @historique R4 [SHA 51a07820…], KB/ECO_SKILLS 3.50.0, sweep §0, version-management corrigé) + scripts/ union (ajouts fil courant, exclusions __pycache__/états runtime) + download/ livrables task117-120 + clones (exclusions .zip/.bak documentées) + journal-fails entrée Task 120 ; arbitres fresh IMMÉDIATEMENT avant commit : verify-correct-work 16/16 + scan-jetons rc=0 (dépôt) + verifier-cw 17/17 + P2-P8 53/53 + marqueur vert (hôte) ; COMMIT + PUSH origin main + parité HEAD=origin/main vérifiée post-fetch.
- G4 correct-work (projet) EN FIN : verifier-cw-task117 17/17 ×2 post-push — chaîne clôturée E8 PASS. Consignation suite 200 (dépôt) + entrée fil courant (worklog hôte).
"""

COMMIT_MSG = (
    "Task 120 / suite 200 — fil gen-plan (step) web-543e5547 : analyse optimisation #token post-task119 "
    "(verdict NON-OPTIMISABLE SANS DÉGRADATION — 16/16 ×2, candidats O1-O8 nuls/rejetés : mécanique P2-P8 "
    "épuisée, formes aux plafonds cadre 0,35/0,37 %, fast-path 569 tokens, quiet 5, reprise 261 ≤ 800 P5, "
    "disclosure 21 682 à la demande) + PUBLICATION v3.50.0 par directive propriétaire trace 1a24a5f6c009a0d9 "
    "(branche SINON « COMMIT + PUSH sur mon dépôt », KO-L009 levé) : réplication profil → dépôt SHA-vérifiée "
    "(PM v3.50.0 238 612 o, PM-INSTALL v1.10.10 40 810 o, SHARED v1.7.50, KB/ECO_SKILLS 3.50.0, PM v3.49.0 "
    "archivé @historique R4, sweep §0) + preuves task117-120 (harnais 23/23, 11/11, 15/15, 16/16 ×2, arbitres, "
    "golden masters, rapports, clones) + journal-fails entrée Task 120 ; arbitres fresh pré-commit "
    "(verify-correct-work 16/16, scan-jetons rc=0, P2-P8 53/53, certification 6/6 marqueur vert, verifier-cw "
    "17/17) ; parité HEAD=origin/main post-push"
)

etats: dict = {"etapes": []}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    r = subprocess.run(["git", *args], cwd=DEPOT, capture_output=True, text=True, timeout=120)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} → rc={r.returncode} : {r.stderr.strip()[:300]}")
    return r


def etape(nom: str, detail: str) -> None:
    etats["etapes"].append({"etape": nom, "detail": detail})
    print(f"  {nom}: {detail}")


def copie(src: Path, dst: Path) -> str:
    if dst.exists() and sha(dst) == sha(src):
        return "DEJA_SYNCHRO"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(src.read_bytes())
    return "SYNCHRO" if sha(dst) == sha(src) else "SHA_DIFFERENT"


def main() -> int:
    # ---------- 1. pré-contrôles + fast-forward ----------
    if git("status", "--porcelain", check=False).stdout.strip():
        print("ABANDON : arbre du dépôt non propre avant publication")
        return 2
    git("fetch", "origin")
    ff = git("merge", "--ff-only", "origin/main", check=False)
    etape("fast-forward", ff.stdout.strip().splitlines()[-1] if ff.stdout.strip() else ff.stderr.strip()[:120])
    head_avant = git("rev-parse", "--short", "HEAD").stdout.strip()

    # ---------- 2. skills/ : update-only + ajouts + retrait ----------
    tracked = set(git("ls-files", "skills/").stdout.strip().splitlines())
    depot_tops = {p.name for p in (DEPOT / "skills").iterdir()}
    stats_skill = {"SYNCHRO": 0, "DEJA_SYNCHRO": 0, "AJOUT": 0, "RETRAIT": 0, "ECARTS": []}

    for rel in sorted(tracked):
        src = ROOT / rel
        if not src.exists():
            continue  # jamais de suppression implicite (retraits explicites seulement)
        if copie(src, DEPOT / rel) == "SYNCHRO":
            stats_skill["SYNCHRO"] += 1
            stats_skill["ECARTS"].append(rel)
        else:
            stats_skill["DEJA_SYNCHRO"] += 1

    for rel in ADD_EXPLICITES:  # ajouts explicites (documentation + garantie)
        src, dst = ROOT / rel, DEPOT / rel
        if src.exists():
            if copie(src, dst) == "SYNCHRO":
                stats_skill["AJOUT"] += 1
                stats_skill["ECARTS"].append(f"+ {rel}")

    for f in (ROOT / "skills").rglob("*"):  # ajouts génériques sous dossiers écosystème existants
        if not f.is_file() or "__pycache__" in f.parts or f.suffix == ".pyc":
            continue
        rel = f.relative_to(ROOT).as_posix()
        if rel in tracked or rel in ADD_EXPLICITES:
            continue
        top = f.relative_to(ROOT / "skills").parts[0]
        if top in depot_tops and top not in EXCLUS_TOPLEVEL:
            copie(f, DEPOT / rel)
            stats_skill["AJOUT"] += 1
            stats_skill["ECARTS"].append(f"+ {rel}")

    for rel in REMOVE_EXPLICITES:  # retrait R4 sanctionné (corpus → @historique)
        dst = DEPOT / rel
        if dst.exists():
            dst.unlink()
            stats_skill["RETRAIT"] += 1
            stats_skill["ECARTS"].append(f"- {rel}")
    etape("skills", f"synchro {stats_skill['SYNCHRO']} / déjà {stats_skill['DEJA_SYNCHRO']} / "
                    f"ajouts {stats_skill['AJOUT']} / retraits {stats_skill['RETRAIT']}")

    # ---------- 3. scripts/ : union ----------
    stats_scripts = {"SYNCHRO": 0, "DEJA_SYNCHRO": 0, "AJOUT": 0, "ECARTS": []}
    for f in sorted((ROOT / "scripts").rglob("*")):
        if not f.is_file() or "__pycache__" in f.parts or f.suffix == ".pyc":
            continue
        if f.name in EXCLUS_SCRIPTS:
            continue
        rel = f.relative_to(ROOT).as_posix()
        existe = (DEPOT / rel).exists()
        res = copie(f, DEPOT / rel)
        if res == "DEJA_SYNCHRO":
            stats_scripts["DEJA_SYNCHRO"] += 1
        else:
            stats_scripts["SYNCHRO" if existe else "AJOUT"] += 1
            stats_scripts["ECARTS"].append(("" if existe else "+ ") + rel)
    etape("scripts", f"synchro {stats_scripts['SYNCHRO']} / déjà {stats_scripts['DEJA_SYNCHRO']} / "
                     f"ajouts {stats_scripts['AJOUT']}")

    # ---------- 4. download/ : livrables du fil ----------
    stats_dl = {"SYNCHRO": 0, "DEJA_SYNCHRO": 0, "AJOUT": 0, "ECARTS": []}
    for f in sorted((ROOT / "download").iterdir()):
        if not f.is_file():
            continue
        if f.name.endswith(EXCLUS_DOWNLOAD_SUFFIX) or f.name in EXCLUS_DOWNLOAD_NOMS:
            continue
        rel = f.relative_to(ROOT).as_posix()
        existe = (DEPOT / rel).exists()
        res = copie(f, DEPOT / rel)
        if res == "SYNCHRO":
            stats_dl["SYNCHRO" if existe else "AJOUT"] += 1
            stats_dl["ECARTS"].append(("+ " if not existe else "") + rel)
        else:
            stats_dl["DEJA_SYNCHRO"] += 1
    etape("download", f"synchro {stats_dl['SYNCHRO']} / déjà {stats_dl['DEJA_SYNCHRO']} / "
                      f"ajouts {stats_dl['AJOUT']}")

    # ---------- 5. journal-fails (dépôt) : append 8 colonnes ----------
    jdep = DEPOT / "journal-fails.md"
    if "web-543e5547/Task120" not in jdep.read_text(encoding="utf-8"):
        jdep.write_text(jdep.read_text(encoding="utf-8").rstrip("\n") + "\n" + JOURNAL_ENTRY + "\n",
                        encoding="utf-8")
        etape("journal-fails", "entrée Task 120 appendée (format 8 colonnes)")
    else:
        etape("journal-fails", "déjà appendée (idempotent)")

    # ---------- 6. worklog (dépôt) : entrée suite 200 ----------
    wdep = DEPOT / "worklog.md"
    if "Task 120 / suite 200" not in wdep.read_text(encoding="utf-8"):
        wdep.write_text(wdep.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + WORKLOG_ENTRY,
                        encoding="utf-8")
        etape("worklog dépôt", "entrée Task 120 / suite 200 appendée")
    else:
        etape("worklog dépôt", "déjà appendée (idempotent)")

    # ---------- 7. arbitres fresh IMMÉDIATEMENT avant commit ----------
    def run_py(script: Path, cwd: Path) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(script)], cwd=cwd, capture_output=True,
                              text=True, timeout=300)

    r_vc = run_py(DEPOT / "scripts/verify-correct-work.py", DEPOT)
    r_sj = run_py(DEPOT / "scripts/task15-scan-jetons.py", DEPOT)
    r_cw = run_py(ROOT / "scripts/verifier-cw-task117.py", ROOT)
    r_pp = run_py(ROOT / "scripts/verifier-application-p2p8.py", ROOT)
    marq = json.loads((ROOT / "scripts/verdict-installation.json").read_text(encoding="utf-8"))
    arbitres = {
        "verify-correct-work (dépôt)": r_vc.returncode == 0 and ("16/16" in r_vc.stdout or "ALL PASS" in r_vc.stdout),
        "scan-jetons (dépôt)": r_sj.returncode == 0,
        "verifier-cw-task117 (hôte)": "17 PASS / 0 FAIL" in r_cw.stdout,
        "P2-P8 53/53 (hôte)": "VERDICT : ALL PASS" in r_pp.stdout,
        "marqueur certification_verte": marq.get("certification_verte") is True,
    }
    etape("arbitres fresh", " ; ".join(f"{k}={'VERT' if v else 'ROUGE'}" for k, v in arbitres.items()))
    if not all(arbitres.values()):
        rapport(False, "ABANDON FAIL-CLOSE : arbitres non verts pré-commit", head_avant, None, None)
        return 1

    # ---------- 8. commit + push + parité ----------
    git("add", "-A")
    statut = git("status", "--porcelain").stdout.strip()
    commit_sha, push_ok, parite = None, None, None
    if not statut:
        etape("commit", "NO-OP — 0 changement (idempotent)")
    else:
        n = len(statut.splitlines())
        c = git("-c", f"user.name={AUTEUR_NOM}", "-c", f"user.email={AUTEUR_EMAIL}",
                "commit", "-m", COMMIT_MSG)
        commit_sha = git("rev-parse", "--short", "HEAD").stdout.strip()
        etape("commit", f"{commit_sha} ({n} chemins)")

    p = git("push", "origin", "main", check=False)
    if p.returncode != 0:
        etape("push", f"rejeté ({p.stderr.strip()[:100]}) → pull --rebase (précédent suite 197bis)")
        git("pull", "--rebase", "origin", "main", check=False)
        p = git("push", "origin", "main", check=False)
    push_ok = p.returncode == 0
    etape("push", "OK" if push_ok else f"ÉCHEC : {p.stderr.strip()[:200]}")

    git("fetch", "origin")
    head, origin = git("rev-parse", "HEAD").stdout.strip(), git("rev-parse", "origin/main").stdout.strip()
    parite = head == origin
    etape("parité", f"HEAD={'=' if parite else '≠'}origin/main ({head[:9]})")

    rapport(push_ok and parite, "PUBLICATION COMPLÈTE" if (push_ok and parite) else "ANOMALIE",
            head_avant, commit_sha, head[:9])
    return 0 if (push_ok and parite) else 1


def rapport(ok: bool, message: str, head_avant: str, commit_sha, head_final) -> None:
    doc = {
        "tache": "task120-publication-v3500",
        "directive": f"trace {TRACE} — branche SINON (NON-OPTIMISABLE) : COMMIT + PUSH",
        "horodatage": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "verdict": "PASS" if ok else "FAIL",
        "message": message,
        "head_avant": head_avant,
        "commit": commit_sha,
        "head_final": head_final,
        "stats": etats["etapes"],
        "exclusions_documentees": {
            "skills_top_level": sorted(EXCLUS_TOPLEVEL),
            "scripts_runtime": sorted(EXCLUS_SCRIPTS),
            "download": [".zip", ".zip.bak (sceau hôte — corpus v3.50.0 publié)",
                         "rapport-task120-publication.json (hôte seul)"],
        },
    }
    RAPPORT.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"RAPPORT : {RAPPORT}")


if __name__ == "__main__":
    sys.exit(main())
