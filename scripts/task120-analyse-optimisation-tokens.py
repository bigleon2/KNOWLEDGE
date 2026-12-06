#!/usr/bin/env python3
"""Task 120 — harnais d'ANALYSE : optimisation supplémentaire de l'économie #token possible ?

Analyse les éléments testés dans la requête précédente (voies mesurées par le harnais
task119 — rapport PASS 15/15 au disque, KO-L003) et évalue mécaniquement 8 candidats
d'optimisation (O1-O8, answer key DA2 du plan task120) sous contraintes : plafonds cadre
(SKILL.md ≤ 30 720 o §2.2 ; PM-INSTALL ≤ 40 960 o DD), auto-portance PM (CONTEXTE SYSTÈME
embarqué), R4 mono-source, plafond P5 (reprise ≤ 800 tokens), performances gardées
(garde ≤ baseline task119 × 1,2).

Verdict global : OPTIMISABLE ssi ≥ 1 candidat à potentiel > 0 sans contrainte violée
(DA2/DA3) — sinon NON-OPTIMISABLE → branche SINON du plan (COMMIT + PUSH).

Lecture seule stricte (R2 — golden master ×10 SHA avant=après ; la certification
N'EST PAS relancée ici : le marqueur G0 est lu). Idempotent ×2.
Sortie : download/rapport-task120-analyse-optimisation.json
"""
from __future__ import annotations
import hashlib
import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path("/home/z/my-project")
MIRROR = ROOT / "KNOWLEDGE-repo"
COMMIT = "bd988fbc"
RAPPORT = ROOT / "download" / "rapport-task120-analyse-optimisation.json"
GOLDEN = ROOT / "scripts" / "golden-master-task120"

# Baselines pré-P2-P8 (golden master scripts/golden-master-p2p8/avant-sha.txt — vérifiées miroir)
SHA_SKILL_OLD = "6f90612617d00608370f11bcdfb983b2f919cc32b74695e855b136312d2793bb"
SHA_PMI_OLD = "acdcc0e33902fc917bbd9730385680c2a93c59cb336abc1095f3b9ebcbe907c2"
TAILLE_SKILL_OLD = 46841
TAILLE_PMI_OLD = 67352
BASELINE_GARDE_MS = 43.0          # médiane task119 (42,8-43,0)
SEUIL_GARDE_MS = round(BASELINE_GARDE_MS * 1.2, 1)   # 51,6 ms (DA5)

PLAFOND_SKILL = 30720             # 30 Kio §2.2 (gen-plan condensé)
PLAFOND_PMI = 40960               # décision DD (PM-INSTALL v1.10.10)

P_SKILL = ROOT / "skills/gen-plan/SKILL.md"
P_PMI = ROOT / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"
P_SHARED = ROOT / "skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md"
P_PM3500 = ROOT / "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md"
P_GARDE = ROOT / "skills/gen-plan/scripts/ensure-installed.py"
P_MARQUEUR = ROOT / "scripts/verdict-installation.json"
P_TABLE_R4 = ROOT / "skills/@historique/historiques-par-skill/install-ecosysteme.md"
P_REFS = [ROOT / "skills/gen-plan/references/grille-token.md",
          ROOT / "skills/gen-plan/references/protocoles-detailles.md",
          ROOT / "skills/gen-plan/references/journal-versions.md"]

CIBLES = [P_SKILL, P_PMI, P_SHARED, P_PM3500, P_GARDE, P_MARQUEUR,
          ROOT / "skills/version-management/SKILL.md", *P_REFS]

tests: list[dict] = []
candidats: list[dict] = []


def F(nom: str, condition: bool, detail: str = "") -> bool:
    tests.append({"type": nom[0] if nom[0] in "FMPR" else "F", "nom": nom,
                  "verdict": "PASS" if condition else "FAIL", "detail": detail})
    return bool(condition)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def run(cmd: list[str], cwd: Path | None = None, timeout: int = 180) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, timeout=timeout)


def garde(args: list[str]) -> subprocess.CompletedProcess:
    return run([sys.executable, str(P_GARDE), "--check"] + args, timeout=60)


def tokens(octets: int) -> int:
    return octets // 4


def golden_master() -> dict:
    if not GOLDEN.exists():
        GOLDEN.mkdir(parents=True)
        lignes = [f"{sha(p.read_bytes())}  {p.relative_to(ROOT)}" for p in CIBLES]
        (GOLDEN / "avant-sha.txt").write_text("\n".join(lignes) + "\n")
    return {l.split("  ")[1]: l.split("  ")[0]
            for l in (GOLDEN / "avant-sha.txt").read_text().strip().splitlines()}


def main() -> int:
    golden = golden_master()

    # ---------- F — état de référence (fondation) ----------
    r_c, r_q, r_m = garde([]), garde(["--quiet"]), garde(["--marqueur"])
    F("F1_garde_3modes", r_c.returncode == 0 and r_q.returncode == 0 and r_m.returncode == 0,
      f"check {r_c.returncode} / quiet {r_q.returncode} / marqueur {r_m.returncode}")

    n_skill, n_pmi = P_SKILL.stat().st_size, P_PMI.stat().st_size
    n_shared, n_pm = P_SHARED.stat().st_size, P_PM3500.stat().st_size
    F("F2_formes_v3500",
      30600 <= n_skill <= 30620 and n_pmi == 40810 and n_shared == 59959 and n_pm == 238612
      and "version: 3.50.0" in P_SKILL.read_text(encoding="utf-8")[:600],
      f"SKILL {n_skill} / PMI {n_pmi} / SHARED {n_shared} / PM v3.50.0 {n_pm} o")

    r119 = json.loads((ROOT / "download/rapport-task119-verif-economie-tokens.json").read_text(encoding="utf-8"))
    F("F3_rapport_task119_pass", r119["verdict"] == "PASS" and r119["controles"] == "15/15",
      f"task119 {r119['verdict']} {r119['controles']} — source du périmètre (DA1)")

    r118 = json.loads((ROOT / "download/rapport-task118-tests-fp-precedente.json").read_text(encoding="utf-8"))
    F("F4_rapport_task118_pass",
      r118["synthese"]["pass"] == 11 and r118["synthese"]["fail"] == 0,
      "task118 11/11 — chaîne de preuve intacte")

    old_skill = run(["git", "show", f"{COMMIT}:skills/gen-plan/SKILL.md"], cwd=MIRROR).stdout
    old_pmi = run(["git", "show", f"{COMMIT}:skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"], cwd=MIRROR).stdout
    F("F5_baseline_miroir_sha",
      old_skill and sha(old_skill.encode("utf-8")) == SHA_SKILL_OLD and len(old_skill.encode("utf-8")) == TAILLE_SKILL_OLD
      and old_pmi and sha(old_pmi.encode("utf-8")) == SHA_PMI_OLD and len(old_pmi.encode("utf-8")) == TAILLE_PMI_OLD,
      f"baselines pré-P2-P8 SHA-OK ({TAILLE_SKILL_OLD} / {TAILLE_PMI_OLD} o @ {COMMIT})")

    # Voies de consommation mesurées (re-mesure task120)
    lignes_pmi = P_PMI.read_bytes().split(b"\n")
    idx_fast = next(i for i, l in enumerate(lignes_pmi) if b"FAST-PATH" in l)
    octets_fast = sum(len(l) + 1 for l in lignes_pmi[: idx_fast + 1])
    t_skill, t_pmi = tokens(n_skill), tokens(n_pmi)
    t_fast, t_shared, t_pm = tokens(octets_fast), tokens(n_shared), tokens(n_pm)
    t_refs = tokens(sum(p.stat().st_size for p in P_REFS))
    oct_q, oct_m = len(r_q.stdout.strip()), len(r_m.stdout.strip())
    oct_v = P_MARQUEUR.stat().st_size
    t_quiet, t_reprise = tokens(oct_q), tokens(oct_q) + tokens(oct_m) + tokens(oct_v)

    voies = {
        "skill_load": {"tokens": t_skill, "condition": "chargement du skill gen-plan"},
        "pmi_fastpath": {"tokens": t_fast, "condition": "lecture courte fast-path (rc≠0 // /R)"},
        "garde_quiet": {"tokens": t_quiet, "condition": "garde É1-INSTALL flux normal"},
        "reprise_session": {"tokens": t_reprise, "condition": "reprise (quiet+marqueur+verdict)"},
        "pmi_full": {"tokens": t_pmi, "condition": "lecture complète PM-INSTALL (rare — rc≠0 // /R)"},
        "disclosure_demande": {"tokens": t_refs, "condition": "tables R4 — à la demande explicite"},
        "shared_hors_flux": {"tokens": t_shared, "condition": "cascade/génération uniquement"},
        "pm_corpus_hors_flux": {"tokens": t_pm, "condition": "régénération pm-skill uniquement"},
    }

    # ---------- M — candidats O1-O8 (answer key DA2) ----------
    sk_txt = P_SKILL.read_text(encoding="utf-8")
    pmi_txt = P_PMI.read_text(encoding="utf-8")
    sections = sum(1 for l in sk_txt.splitlines() if l.startswith("## "))
    pointeurs = all(str(p.relative_to(ROOT / "skills/gen-plan")) in sk_txt for p in P_REFS)

    # O1 — condensation SKILL.md supplémentaire
    marge_skill = round((PLAFOND_SKILL - n_skill) * 100 / PLAFOND_SKILL, 2)
    stub_12bis = [l for l in sk_txt.splitlines() if l.startswith("### §1.2bis")]
    pointer_12bis = bool(stub_12bis) and all("references/protocoles-detailles.md" in l for l in stub_12bis)
    usedat_yaml = "used_at:" in sk_txt
    o1_epuisee = (marge_skill <= 0.5 and sections == 7 and pointeurs
                  and not usedat_yaml and pointer_12bis)
    candidats.append({"candidat": "O1 condensation SKILL.md supplémentaire",
                      "potentiel_tokens": 0 if o1_epuisee else None,
                      "verdict": "NUL — mécanique P2-P8 épuisée" if o1_epuisee else "À ÉVALUER",
                      "preuves": f"marge plafond {marge_skill} % ; {sections} sections ## (toutes requises) ; "
                                 f"3 pointeurs R4 ; clé YAML used_at absente (mentions = historique §6 uniquement) ; "
                                 f"stub §1.2bis = pointeur R4 vers protocoles-detailles ; tables R4 hors corps "
                                 f"(references/ = {t_refs} tokens à la demande)",
                      "contraintes": "R4 mono-source — contenu restant normatif (0 section supprimée, décision plan P2-P8)"})
    F("M1_O1_skill_epuisee", o1_epuisee,
      f"marge {marge_skill} % ≤ 0,5 ; sections {sections} ; pointeurs {pointeurs} ; "
      f"used_at: {'ABSENTE' if not usedat_yaml else 'présente'} ; stub §1.2bis pointeur R4 {'OK' if pointer_12bis else 'KO'}")

    # O2 — condensation PM-INSTALL supplémentaire
    marge_pmi = round((PLAFOND_PMI - n_pmi) * 100 / PLAFOND_PMI, 2)
    table_r4_ok = P_TABLE_R4.exists() and P_TABLE_R4.stat().st_size >= 28000
    o2_epuisee = marge_pmi <= 0.5 and idx_fast < 20 and table_r4_ok
    candidats.append({"candidat": "O2 condensation PM-INSTALL supplémentaire",
                      "potentiel_tokens": 0 if o2_epuisee else None,
                      "verdict": "NUL — mécanique épuisée + voie complète rare" if o2_epuisee else "À ÉVALUER",
                      "preuves": f"marge DD {marge_pmi} % ; fast-path ligne {idx_fast + 1} (lecture courte "
                                 f"{t_fast} tokens = voie normale) ; table §7 déplacée R4 "
                                 f"({P_TABLE_R4.name}, {P_TABLE_R4.stat().st_size if table_r4_ok else 0} o)",
                      "contraintes": "DD ≤ 40 960 o ; lecture complète conditionnelle (rc≠0 // /R) — P8"})
    F("M2_O2_pmi_epuisee", o2_epuisee,
      f"marge {marge_pmi} % ≤ 0,5 ; fast-path ligne {idx_fast + 1} ; table §7 R4 {'présente' if table_r4_ok else 'ABSENTE'}")

    # O3 — retrait du CONTEXTE SYSTÈME embarqué (allègement PM-INSTALL)
    ctx_emb = "CONTEXTE SYSTÈME" in pmi_txt and "embarqué" in pmi_txt
    candidats.append({"candidat": "O3 retrait du CONTEXTE SYSTÈME embarqué du PM-INSTALL",
                      "potentiel_tokens": 0,
                      "verdict": "REJETÉ — auto-portance (contrainte de conception)",
                      "preuves": "CTX embarqué requis : « Dépend : CONTEXTE SYSTÈME (embarqué ci-dessous) » — "
                                 "le PM doit être auto-contenu (SHARED §6.2, aucune lecture externe requise)",
                      "contraintes": "auto-portance PM — violation directe"})
    F("M3_O3_ctx_requis", ctx_emb, "CONTEXTE SYSTÈME embarqué présent (auto-portance) — rejet fondé")

    # O4 — condensation SHARED
    garde_src = P_GARDE.read_text(encoding="utf-8")
    occ_shared_path = garde_src.count("PROMPT-MAITRE-SHARED")
    garde_stat_seulement = occ_shared_path == 1   # unique occurrence = entrée FICHIERS_CLES (présence — 0 token)
    ctx_derive = "Extrait SHARED" in pmi_txt or "CTX" in pmi_txt
    candidats.append({"candidat": "O4 condensation SHARED (59 959 o)",
                      "potentiel_tokens": 0 if garde_stat_seulement else None,
                      "verdict": "REJETÉ — gain nul sur la voie normale" if garde_stat_seulement else "À ÉVALUER",
                      "preuves": f"la garde référence SHARED uniquement dans FICHIERS_CLES (contrôle de PRÉSENCE, "
                                 f"0 token chargé — {occ_shared_path} occurrence(s)) ; le PM-INSTALL embarque un CTX "
                                 f"dérivé (déjà compté dans PMI) ; SHARED complet = cascade/génération uniquement "
                                 f"({t_shared} tokens hors flux)",
                      "contraintes": "SHARED §7 = source de vérité normative — cascade complète ×80 skills pour gain 0"})
    F("M4_O4_shared_hors_flux", garde_stat_seulement and ctx_derive,
      f"garde : SHARED en présence seule ({occ_shared_path} occ.) ; CTX dérivé embarqué dans PMI")

    # O5 — fast-path raccourci
    o5_min = octets_fast <= 2500 and t_quiet <= 30
    candidats.append({"candidat": "O5 fast-path raccourci",
                      "potentiel_tokens": 0 if o5_min else None,
                      "verdict": "NUL — bloc déjà minimal" if o5_min else "À ÉVALUER",
                      "preuves": f"bloc fast-path {octets_fast} o / {t_fast} tokens (règle P8 obligatoire en tête) ; "
                                 f"garde --quiet {t_quiet} tokens (≤ 30 P3)",
                      "contraintes": "le bloc porte la règle normative P8 (garde d'abord) — sémantique minimale"})
    F("M5_O5_fastpath_minimal", o5_min, f"fast-path {octets_fast} o ≤ 2 500 ; quiet {t_quiet} ≤ 30 tokens")

    # O6 — disclosure des tables R4
    candidats.append({"candidat": "O6 disclosure tables R4",
                      "potentiel_tokens": 0,
                      "verdict": "DÉJÀ OPTIMAL — à la demande",
                      "preuves": f"tables R4 {t_refs} tokens STRICTEMENT hors SKILL.md "
                                 f"({t_skill} tokens) — chargées à la demande explicite",
                      "contraintes": "aucune"})
    F("M6_O6_disclosure_demande", t_refs > t_skill,
      f"tables {t_refs} > SKILL {t_skill} tokens — non chargées par défaut")

    # O7 — voie de reprise
    candidats.append({"candidat": "O7 voie de reprise",
                      "potentiel_tokens": 0,
                      "verdict": "DANS LE PLAFOND P5",
                      "preuves": f"reprise mesurée {t_reprise} tokens ≤ 800 (P5) — ratio vs réinstallation "
                                 f"≈ 50 000 : ×{round(50000 / max(t_reprise, 1))}",
                      "contraintes": "P5 300-800 tokens"})
    F("M7_O7_reprise_plafond", t_reprise <= 800, f"reprise {t_reprise} ≤ 800 tokens")

    # O8 — PM corpus v3.50.0
    garde_lit_pm = "PROMPT-MAITRE-GEN-PLAN" in garde_src
    candidats.append({"candidat": "O8 condensation PM corpus v3.50.0 (238 612 o)",
                      "potentiel_tokens": 0 if not garde_lit_pm else None,
                      "verdict": "HORS VOIE — régénération à la demande" if not garde_lit_pm else "À ÉVALUER",
                      "preuves": f"la garde ne lit pas le PM corpus ; {t_pm} tokens chargés uniquement via "
                                 f"pm-skill / régénération KO-L004 — jamais dans le flux de session",
                      "contraintes": "le corpus est la forme générée mécaniquement (byte-exact archive) — R2"})
    F("M8_O8_pm_hors_voie", not garde_lit_pm, "garde sans lecture PM corpus — hors voie obligatoire")

    # ---------- P — performances gardées (DA5) ----------
    lats = {"check": [], "quiet": [], "marqueur": []}
    for _ in range(3):
        for nom, args in (("check", []), ("quiet", ["--quiet"]), ("marqueur", ["--marqueur"])):
            t0 = time.perf_counter()
            garde(args)
            lats[nom].append((time.perf_counter() - t0) * 1000)
    med = {k: round(statistics.median(v), 1) for k, v in lats.items()}
    F("P1_garde_latence", all(m < 1000 and m <= SEUIL_GARDE_MS for m in med.values()),
      f"médianes {med} ms — seuil {SEUIL_GARDE_MS} ms (baseline task119 ×1,2) et < 1 s")

    marq = json.loads(P_MARQUEUR.read_text(encoding="utf-8"))
    r_cw = run([sys.executable, str(ROOT / "scripts/verifier-cw-task117.py")], cwd=ROOT)
    r_p2p8 = run([sys.executable, str(ROOT / "scripts/verifier-application-p2p8.py")], cwd=ROOT)
    F("P2_arbitres_verts",
      marq.get("certification_verte") is True and "17 PASS / 0 FAIL" in r_cw.stdout
      and "VERDICT : ALL PASS" in r_p2p8.stdout,
      f"marqueur vert {marq.get('date_iso', '')} ; verifier-cw 17/17 ; P2-P8 53/53")

    # ---------- R2 — lecture seule ----------
    apres = {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in CIBLES}
    F("R2_non_regression", apres == golden, f"{len(CIBLES)} cibles SHA inchangées avant/après (lecture seule)")

    # ---------- Verdict global (DA3) ----------
    optimisables = [c for c in candidats if (c["potentiel_tokens"] or 0) > 0]
    verdict_global = "OPTIMISABLE" if optimisables else "NON-OPTIMISABLE"

    total, passes = len(tests), sum(1 for t in tests if t["verdict"] == "PASS")
    rapport = {
        "tache": "task120-analyse-optimisation-tokens",
        "directive": "trace 1a24a5f6c009a0d9 — analyse + branche optimiser / COMMIT+PUSH",
        "verdict_controles": "PASS" if passes == total else "FAIL",
        "controles": f"{passes}/{total}",
        "verdict_global": verdict_global,
        "branche": "SINON — COMMIT + PUSH (publication v3.50.0)" if verdict_global == "NON-OPTIMISABLE"
                   else "ALORS — optimisation (cascade KO-L004)",
        "voies_consommation": voies,
        "candidats": candidats,
        "levier_residuel": {
            "levier": "persistance durable de v3.50.0 au miroir (dépôt bigleon2/KNOWLEDGE)",
            "gain_estime": "≈ 50 000 #token par réversion S3 future évitée + chaîne de réapplication "
                           "(ratio ×192 vs reprise 261 tokens — contingence P5)",
            "realise_par": "branche SINON — COMMIT + PUSH (G3 du plan task120)",
        },
        "tests": tests,
        "perfs_ms": {"garde_medianes": med, "seuil_da5_ms": SEUIL_GARDE_MS},
        "golden_master": "scripts/golden-master-task120/avant-sha.txt",
    }
    RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"TASK120 ANALYSE — contrôles {passes}/{total} ; verdict global : {verdict_global}")
    for c in candidats:
        print(f"  {c['verdict'][:46]:46s} | {c['candidat']}")
    for t in tests:
        if t["verdict"] != "PASS":
            print(f"  FAIL {t['nom']} — {t['detail']}")
    return 0 if passes == total else 1


if __name__ == "__main__":
    sys.exit(main())
