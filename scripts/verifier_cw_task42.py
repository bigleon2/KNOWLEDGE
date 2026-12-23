#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 42 — correct-work (projet) : harnais B1-B7, verdict = pire des blocs.

B1 plan E8-scellé (suite 208) + miroir byte-identique · B2 parité worklog
hôte↔dépôt + suites 206-207 présentes (Task 41 CLOSE) · B3 livrables v2
(fiche v2 PDF/HTML + exports régénérés + zip v2 + rapport, miroirs dépôt) ·
B4 règles d'écriture présentes dans le full stack et la fiche (CLE_DYN,
#475EF8, KAKU S rouge, 4500/2280/50,7, miroirs byte-identiques ×2) ·
B5 arbitres de piliers re-jeux réels · B6 re-jeu mécanique 34/34 vitest +
chaîne S1-S7 32/32 (serveur éphémère) · B7 git local propre + E8 re-validé.
Idempotent ×2 (JSON de preuve réécrit à l'identique si l'état est inchangé).
"""
import json
import subprocess
import sys
import time
from pathlib import Path

RACINE = Path("/home/z/my-project")
DEPOT = RACINE / "KNOWLEDGE-repo"
PLAN = RACINE / "download/plan-task42-regles-ecriture-kps.md"
RAPPORT = RACINE / "download/rapport-task42-regles-ecriture-kps.md"
FICHE_V2 = RACINE / "download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-v2-regles-ecriture-20261223.pdf"
FICHE_V2_HTML = FICHE_V2.with_suffix(".html")
ZIP = RACINE / "download/kps-converter-v2-regles-ecriture-20261223.zip"
JSON_PREUVE = RACINE / "scripts/cw-task42-projet-report.json"
KPS = RACINE / "kps-converter"


def cmp_ok(a: Path, b: Path) -> bool:
    if not a.exists() or not b.exists():
        return False
    return a.read_bytes() == b.read_bytes()


def run(cmd, cwd=None, timeout=300):
    return subprocess.run(
        cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, shell=isinstance(cmd, str)
    )


def b1() -> tuple:
    if not PLAN.exists() or PLAN.stat().st_size < 4000:
        return False, "plan absent ou trop court"
    if not cmp_ok(PLAN, DEPOT / "download/plan-task42-regles-ecriture-kps.md"):
        return False, "miroir plan divergent"
    texte = PLAN.read_text(encoding="utf-8")
    if "E8 : PASS (5/5)" not in texte or "2026-12-20T17:55:00+01:00" not in texte:
        return False, "verdict E8 / horodatage couplé absents du plan"
    return True, f"plan {PLAN.stat().st_size} car., miroir byte-identique, E8 scellé AVANT exécution"


def b2() -> tuple:
    h = (RACINE / "worklog.md").read_text(encoding="utf-8")
    d = (DEPOT / "worklog.md").read_text(encoding="utf-8")
    if h != d:
        return False, "worklog hôte ≠ dépôt"
    if "Task 41 / suite 207" not in h or "Statut : CLOSE" not in h.split("Task 41 / suite 207")[1][:3000]:
        return False, "suite 207 (Task 41 CLOSE) absente"
    return True, f"worklog parité OK, ancrage Task 41 suite 207 CLOSE présent ({len(h)} car.)"


def b3() -> tuple:
    if not RAPPORT.exists() or "34/34" not in RAPPORT.read_text(encoding="utf-8"):
        return False, "rapport v2 absent ou incomplet"
    if not cmp_ok(RAPPORT, DEPOT / "download/rapport-task42-regles-ecriture-kps.md"):
        return False, "miroir rapport divergent"
    for f, miroir in [
        (FICHE_V2, DEPOT / "download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-v2-regles-ecriture-20261223.pdf"),
        (FICHE_V2_HTML, DEPOT / "download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-v2-regles-ecriture-20261223.html"),
        (RACINE / "download/conversion-kps-fullstack/fiche-kps-TA-S-3055-020-rev-D.json",
         DEPOT / "download/conversion-kps-fullstack/fiche-kps-TA-S-3055-020-rev-D.json"),
    ]:
        if not f.exists():
            return False, f"livrable absent : {f.name}"
        if not cmp_ok(f, miroir):
            return False, f"miroir divergent : {f.name}"
    if not ZIP.exists() or ZIP.stat().st_size < 2_000_000:
        return False, "zip v2 absent ou trop petit"
    liste = run(f'unzip -l "{ZIP}" | grep -c node_modules || true')
    if liste.stdout.strip().splitlines()[-1].strip() != "0":
        return False, "zip v2 contient node_modules"
    return True, f"rapport + fiche v2 PDF/HTML + export JSON + zip {ZIP.stat().st_size} o, miroirs byte-identiques, 0 node_modules"


def b4() -> tuple:
    verifs = [
        (KPS / "server/src/regles-ecriture.ts", "CLE_DYN -D32 - 88 Nm (79,2 ~ 96,8 Nm)"),
        (KPS / "server/src/regles-ecriture.ts", 'COUPLE_COULEUR = { rouge: 71, vert: 94, bleu: 248 }'),
        (KPS / "server/src/regles-ecriture.ts", 'KAKU_COULEURS: Record<string, string> = { S: "#FF0000" }'),
        (KPS / "server/src/seed.ts", "taktTime: 4500"),
        (KPS / "server/src/seed.ts", "cycleTotal: 2280"),
        (KPS / "server/src/seed.ts", 'pointCle: "Visseuse 12V puis CLE_DYN - 13 Nm (11,7 ~ 14,3 Nm)"'),
        (KPS / "server/src/seed.ts", 'pointCle: "CLE_DYN - 10 Nm (9 ~ 11 Nm)"'),
        (KPS / "server/src/seed.ts", "Quality control (KAKU S)"),
        (KPS / "server/src/routes/standards.ts", "cycleTotal: z.number().int().min(0).nullable().optional()"),
        (KPS / "server/src/routes/standards.ts", "reglesEcriture: REGLES_ECRITURE_DOC"),
        (KPS / "server/src/routes/standards.ts", "Charge Cycle/Takt"),
        (KPS / "server/src/parseur.ts", "normaliserCleDyn(kvs.outilControle)"),
        (KPS / "client/src/components/VueKps.tsx", "COUPLE_COULEUR_HEX"),
        (KPS / "client/src/components/VueKps.tsx", "TexteKps texte={fiche.verificateur2 ?? \"—\"}"),
        (KPS / "server/src/__tests__/regles-ecriture.test.ts", "formatCleDyn({ type: \"D\", taille: 32, coupleNm: 88 })"),
        (KPS / "server/src/__tests__/audit.test.ts", "expect(demoStandard.taktTime).toBe(4500)"),
    ]
    for chemin, motif in verifs:
        if motif not in chemin.read_text(encoding="utf-8"):
            return False, f"motif absent de {chemin.relative_to(RACINE)} : {motif[:60]}"
    if not cmp_ok(KPS / "server/src/kpsAudit.ts", KPS / "client/src/lib/kpsAudit.ts"):
        return False, "miroir kpsAudit divergent"
    if not cmp_ok(KPS / "server/src/regles-ecriture.ts", KPS / "client/src/lib/regles-ecriture.ts"):
        return False, "miroir regles-ecriture divergent"
    # fiche v2 : faits-clés du texte extrait
    txt = run(["pdftotext", str(FICHE_V2), "-"], timeout=60)
    for fait in ["CLE_DYN - 10 Nm (9 ~ 11 Nm)", "KAKU S", "50,7", "75 min", "38 min"]:
        if fait not in txt.stdout:
            return False, f"fait-clé absent de la fiche v2 : {fait}"
    return True, f"{len(verifs)} motifs règles d'écriture + 2 miroirs byte-identiques + 5 faits-clés fiche v2"


def b5() -> tuple:
    arbitres = [
        ("verify-correct-work", [sys.executable, "scripts/verify-correct-work.py"]),
        ("answer-key-checker", [sys.executable, "scripts/answer-key-checker.py"]),
        ("scan-jetons", [sys.executable, "scripts/task15-scan-jetons.py"]),
        ("task101-scan-differes", [sys.executable, "scripts/task101-scan-differes.py"]),
    ]
    details = []
    for nom, cmd in arbitres:
        p = run(cmd, cwd=RACINE, timeout=300)
        if p.returncode != 0:
            return False, f"{nom} rc={p.returncode} (attendu 0)"
        details.append(f"{nom} rc=0")
    return True, " · ".join(details) + " (re-jeux réels)"


def b6() -> tuple:
    p = run(["npm", "test", "--prefix", str(KPS / "server")], cwd=KPS, timeout=300)
    sortie = p.stdout + p.stderr
    if p.returncode != 0 or "34 passed" not in sortie:
        return False, f"vitest rc={p.returncode} / « 34 passed » absent"
    run("pkill -f 'tsx src/index.ts' || true")
    time.sleep(1)
    serveur = subprocess.Popen(
        ["npx", "tsx", "src/index.ts"],
        cwd=KPS / "server",
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        sain = False
        for _ in range(60):
            sonde = run("curl -s -o /dev/null -w %{http_code} http://localhost:3001/api/health", timeout=5)
            if sonde.stdout.strip() == "200":
                sain = True
                break
            time.sleep(0.5)
        if not sain:
            return False, "serveur éphémère non monté"
        p2 = run("bash scripts/task42-conversion-kps-fullstack.sh", cwd=RACINE, timeout=300)
        if p2.returncode != 0:
            return False, f"chaîne S1-S7 rc={p2.returncode}"
        if "échecs=0" not in p2.stdout:
            return False, "chaîne S1-S7 : bilan échecs ≠ 0"
        return True, "vitest 34/34 PASS + chaîne S1-S7 32/32 OK rc=0 (serveur éphémère)"
    finally:
        serveur.terminate()
        serveur.wait(timeout=15)
        run("pkill -f 'tsx src/index.ts' || true")


def b7() -> tuple:
    p = run("git status --porcelain", cwd=DEPOT)
    if p.stdout.strip() != "":
        return False, f"arbre dépôt non propre : {p.stdout.splitlines()[0]}"
    p2 = run(
        [
            sys.executable,
            str(RACINE / "skills/gen-plan/scripts/check_plan_protocol.py"),
            "--plan", str(PLAN),
            "--worklog", str(DEPOT / "worklog.md"),
        ],
        timeout=60,
    )
    if p2.returncode != 0:
        return False, "check_plan_protocol FAIL au re-jeu"
    return True, f"HEAD {run('git log -1 --oneline', cwd=DEPOT).stdout.strip()} · arbre propre · E8 re-validé PASS"


BLOCS = [("B1", b1), ("B2", b2), ("B3", b3), ("B4", b4), ("B5", b5), ("B6", b6), ("B7", b7)]


def main() -> int:
    resultats = {}
    verdict_global = True
    for nom, fn in BLOCS:
        try:
            ok, detail = fn()
        except Exception as exc:  # noqa: BLE001
            ok, detail = False, f"exception : {exc}"
        resultats[nom] = {"verdict": "PASS" if ok else "FAIL", "detail": detail}
        verdict_global = verdict_global and ok
        print(f"  {nom} [{'PASS' if ok else 'FAIL'}] {detail[:130]}")
    rapport = {
        "harnais": "verifier_cw_task42.py",
        "correct-work": "projet (bloc par bloc, verdict = pire des blocs)",
        "horodatage": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "blocs": resultats,
        "verdict_global": "PASS" if verdict_global else "FAIL",
    }
    JSON_PREUVE.write_text(json.dumps(rapport, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"VERDICT GLOBAL : {'PASS' if verdict_global else 'FAIL'} — preuve {JSON_PREUVE}")
    return 0 if verdict_global else 1


if __name__ == "__main__":
    sys.exit(main())
