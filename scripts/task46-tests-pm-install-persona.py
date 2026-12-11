#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 46 G1 — Harnais tests fonctionnels PM-INSTALL + PERSONA prompt-engineering.

Directive propriétaire (trace 1a26607db96d3735, précision 1a2660a8e76ee41d) :
générer et exécuter des tests fonctionnels pour savoir si :
  (a) le fichier PM-INSTALL est vraiment optimisé pour l'économie des tokens
      tout en restant performant ;
  (b) le PERSONA D'INGÉNIERIE DES PROMPTS (= prompt-engineering PERSONA,
      SKILL.md §1.6 + scripts/detecteur-persona.py) est fonctionnel, optimisé
      et économe en tokens.

Cibles :
  - PM-INSTALL    : skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md
                    (v1.10.10, forme canonique du dépôt)
  - baseline      : /home/z/my-project/ecosysteme-install/PROMPT-MAITRE-INSTALL-
                    ECOSYSTEME.md (v1.10.0, copie hôte antérieure à l'optimisation)
  - PERSONA       : skills/prompt-engineering/ (SKILL.md v2.4.0 §1.6 +
                    scripts/detecteur-persona.py v1.0.0)

Batterie $FACON2 : 17 tests mécaniques stdlib (PMI1-PMI9, PSA1-PSA8),
zéro LLM, idempotent ×2 (verdicts stables ; latences mesurées exclues de la
comparaison). Estimation tokens : heuristique 4 caractères/token
(convention Task 122).

Sortie : scripts/task46-tests-pm-install-persona.json
Codes retour : 0 = tous PASS ; 1 = au moins un FAIL ; 2 = erreur d'exécution.
"""

import json
import re
import subprocess
import sys
import time
from pathlib import Path

MP = Path("/home/z/my-project")
DEPOT = MP / "KNOWLEDGE-repo"
PMI = DEPOT / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"
PMI_BASELINE = MP / "ecosysteme-install/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"
SKILL_PE = DEPOT / "skills/prompt-engineering/SKILL.md"
DET = DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"
EVALS = DEPOT / "skills/prompt-engineering/evals/evals.json"
OUT = DEPOT / "scripts/task46-tests-pm-install-persona.json"

TRACE = "1a26607db96d3735"
TRACE_PRECIS = "1a2660a8e76ee41d"

RESULTATS = []


def est_tokens(texte):
    """Heuristique d'estimation de tokens (4 caractères/token, conv. Task 122)."""
    return max(1, (len(texte) + 3) // 4)


def test(groupe, tid, nom, condition, mesures=None):
    RESULTATS.append({
        "groupe": groupe, "id": tid, "nom": nom,
        "verdict": "PASS" if condition else "FAIL",
        "mesures": mesures or {},
    })
    marqueur = "PASS" if condition else "FAIL"
    print(f"[{marqueur}] {tid} — {nom}")


def run(cmd, cwd=DEPOT, timeout=90):
    t0 = time.perf_counter()
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr, time.perf_counter() - t0


# ===========================================================================
# GROUPE A — PM-INSTALL : optimisé pour l'économie des tokens, performant
# ===========================================================================
def groupe_pm_install():
    texte = PMI.read_text(encoding="utf-8")
    lignes = texte.splitlines()
    taille = len(texte.encode("utf-8"))
    n_lignes = len(lignes)
    tokens = est_tokens(texte)

    # PMI1 — forme canonique et version (pin recalé v1.10.11 — Task 47 / suite 210,
    # montée résorption S4 PMI9, directive trace 1a266174098631f1)
    test("pm_install", "PMI1", "forme canonique : PM-INSTALL v1.10.11 présent au dépôt",
         "Version : 1.10.11" in texte and "PROMPT MAÎTRE — Pipeline d'installation" in texte,
         {"octets": taille, "lignes": n_lignes, "tokens_estimes": tokens})

    # PMI2 — fast-path en tête (P1+P8) : le lecteur est libéré AVANT de payer le coût complet
    idx_fast = next((i for i, l in enumerate(lignes) if "FAST-PATH" in l), None)
    ligne_fast = lignes[idx_fast] if idx_fast is not None else ""
    ratio_fast = est_tokens(texte) / max(1, est_tokens(ligne_fast))
    test("pm_install", "PMI2", "fast-path P1+P8 en tête (~30 tokens) : ratio tokens intégral/fast-path",
         idx_fast is not None and idx_fast < 15
         and "~30 tokens" in ligne_fast
         and "ensure-installed.py --check" in ligne_fast
         and ratio_fast > 50,
         {"ligne_fast_path": idx_fast if idx_fast is not None else -1,
          "tokens_fast_path": est_tokens(ligne_fast),
          "tokens_integraux": tokens,
          "ratio": round(ratio_fast, 1)})

    # PMI3 — CTX embarqué UNIQUE (pas de duplication du bloc §0 SHARED)
    n_ctx = texte.count("CONTEXTE SYSTÈME (Extrait SHARED")
    n_ctx_s0 = texte.count("## §0 — Règle zéro (Contexte commun)")
    n_corps_s0 = texte.count("## §0 — Objet et règle zéro")
    non_vides = [l.strip() for l in lignes if len(l.strip()) > 40]
    dup = sum(1 for l in set(non_vides) if non_vides.count(l) > 1)
    ratio_dup = dup / max(1, len(non_vides))
    test("pm_install", "PMI3", "CTX embarqué UNIQUE (1 bloc §0 SHARED, 0 duplication de lignes)",
         n_ctx == 1 and n_ctx_s0 == 1 and n_corps_s0 == 1 and ratio_dup < 0.10,
         {"occurrences_ctx": n_ctx, "s0_ctx": n_ctx_s0, "s0_corps": n_corps_s0,
          "ratio_lignes_dupliquees": round(ratio_dup, 4)})

    # PMI4 — gain historique : v1.10.0 (pré-optimisation, copie hôte) vs v1.10.10
    base = PMI_BASELINE.read_text(encoding="utf-8") if PMI_BASELINE.exists() else ""
    oct_base = len(base.encode("utf-8"))
    gain_oct = 1 - taille / oct_base if oct_base else 0.0
    marqueurs = ["## §2 — Le pipeline en 11 étapes", "### §3.2 Étapes 3-6",
                 "## §2ter", "### §A.3 Registre KB cible"]
    perdue = [m for m in marqueurs if m not in texte]
    test("pm_install", "PMI4", "gain historique v1.10.0 → v1.10.10 : réduction d'octets sans perte fonctionnelle",
         oct_base > 0 and gain_oct >= 0.25 and not perdue,
         {"octets_v1_10_0": oct_base, "octets_v1_10_10": taille,
          "tokens_v1_10_0": est_tokens(base), "tokens_v1_10_10": tokens,
          "gain_octets_pct": round(gain_oct * 100, 1),
          "marqueurs_perdus": perdue})

    # PMI5 — performance préservée : garde É1-INSTALL no-op rapide + shim AMORÇABLE (C1)
    rc, out, err, lat = run(["python3", "skills/gen-plan/scripts/ensure-installed.py", "--check"])
    try:
        v = json.loads(out)
        verdict_check = v.get("verdict", "?")
    except Exception:
        verdict_check = "INDéchiffrable"
    test("pm_install", "PMI5", "performance : garde --check rc=0 verdict INSTALLE en < 2 s + shim AMORÇABLE",
         rc == 0 and verdict_check == "INSTALLE" and lat < 2.0
         and (DEPOT / "scripts/ensure-installed.py").exists(),
         {"rc": rc, "verdict": verdict_check, "latence_s": round(lat, 3),
          "shim": "scripts/ensure-installed.py"})

    # PMI6 — historique §7 compacté (pré-compaction P6) : mesure relative à l'original verbatim archivé
    idx_s7 = next((i for i, l in enumerate(lignes) if l.startswith("## §7 — Historique")), None)
    idx_sa = next((i for i, l in enumerate(lignes) if l.startswith("## §A —")), None)
    tab_s7 = [l for l in lignes[idx_s7:idx_sa]] if idx_s7 is not None else []
    lignes_versions = sum(1 for l in tab_s7 if re.match(r"^\| v\d+\.\d+\.\d+ ", l.strip()))
    octets_s7 = sum(len(l.encode("utf-8")) + 1 for l in tab_s7)
    verbatim = "historiques-par-skill/install-ecosysteme.md" in texte
    origine_verbatim = DEPOT / "skills/@historique/historiques-par-skill/install-ecosysteme.md"
    oct_s7_orig, n_v_orig = 0, 0
    if origine_verbatim.exists():
        t_orig = origine_verbatim.read_text(encoding="utf-8")
        m_orig = re.search(r"## §7 — Historique.*?(?=## §A —|## §\d|\Z)", t_orig, re.S)
        bloc_orig = m_orig.group(0) if m_orig else ""
        oct_s7_orig = len(bloc_orig.encode("utf-8"))
        n_v_orig = len(re.findall(r"^\| v\d+\.\d+\.\d+ ", bloc_orig, re.M))
    ratio_s7 = octets_s7 / oct_s7_orig if oct_s7_orig else 1.0
    test("pm_install", "PMI6", "historique §7 compacté P6 : ≤ 50 % des octets de l'original verbatim archivé + pointeur R4",
         verbatim and oct_s7_orig > 0 and ratio_s7 <= 0.50,
         {"octets_s7_courant": octets_s7, "octets_s7_original_verbatim": oct_s7_orig,
          "versions_courant": lignes_versions, "versions_original": n_v_orig,
          "ratio_octets": round(ratio_s7, 3), "pointeur_verbatim": verbatim})

    # PMI7 — mécanique à jour : génération PM cohérente 4/4 + en-tête CTX du PM-INSTALL aligné SHARED
    rc, out, err, lat = run(["python3", "scripts/generer-pm-skill.py", "--check"])
    coherents = out.count("[COHERENT]")
    rc2, out2, err2, lat2 = run(["python3", "scripts/sweep-entetes-shared.py", "--dry-run", "--json"])
    try:
        sweep = json.loads(out2)
        drifts_pmi = [d for d in sweep.get("drifts", [])
                      if "PROMPT-MAITRE-INSTALL-ECOSYSTEME" in str(d.get("fichier", ""))]
        n_drifts_total = len(sweep.get("drifts", []))
    except Exception:
        drifts_pmi, n_drifts_total = ["sweep_indéchiffrable"], -1
    test("pm_install", "PMI7", "mécanique : generer-pm-skill --check 4/4 COHERENT + CTX du PM-INSTALL aligné SHARED (0 dérive)",
         rc == 0 and coherents == 4 and rc2 == 0 and len(drifts_pmi) == 0,
         {"generer_pm_coherents": coherents, "generer_pm_rc": rc,
          "derives_pmi": len(drifts_pmi), "derives_autres_fichiers": n_drifts_total,
          "latence_s": round(lat2, 3)})

    # PMI8 — références vivantes : les exécuteurs cités par le PM existent sur disque
    # (scripts/ vivant OU scripts/_archive/ — l'existence mécanique prime, la dérive de
    # chemin est mesurée séparément par PMI9)
    execiteurs = ["scripts/eco_install_pipeline.py", "scripts/bootstrap-ecosysteme.py",
                  "scripts/ensure-installed.py", "scripts/sweep-entetes-shared.py",
                  "scripts/task23-install-minimale.py", "scripts/generer-pm-skill.py",
                  "scripts/check-ecosysteme-integrity.py", "scripts/verify-cross.py",
                  "scripts/certification-complete.py"]
    absents = [e for e in execiteurs
               if not (DEPOT / e).exists() and not (DEPOT / "scripts/_archive" / Path(e).name).exists()]
    en_archive = [e for e in execiteurs
                  if not (DEPOT / e).exists() and (DEPOT / "scripts/_archive" / Path(e).name).exists()]
    cites = sum(1 for e in ["eco_install_pipeline.py", "bootstrap-ecosysteme.py",
                            "sweep-entetes-shared.py", "task23-install-minimale.py"]
                if e in texte)
    test("pm_install", "PMI8", "références vivantes : 9 exécuteurs présents sur disque (scripts/ ou _archive/), 4 cités dans le PM",
         not absents and cites == 4,
         {"absents": absents, "en_archive": en_archive,
          "cites_dans_pm": cites, "total_execiteurs": len(execiteurs)})

    # PMI9 — 0 référence morte : tout chemin scripts/ cité par le PM-INSTALL existe au chemin cité
    chemins_cites = sorted(set(re.findall(r"`scripts/[A-Za-z0-9._-]+\.py`", texte)))
    mortes = []
    for c in chemins_cites:
        chemin = c.strip("`")
        if not (DEPOT / chemin).exists():
            mortes.append(chemin)
    test("pm_install", "PMI9", "0 référence morte : tout chemin `scripts/*.py` cité par le PM existe au chemin cité",
         len(chemins_cites) > 0 and not mortes,
         {"chemins_cites": len(chemins_cites), "references_mortes": mortes,
          "derive_s4": "task23-install-minimale.py cité à scripts/, présent seulement à scripts/_archive/" if mortes else None})

    return {"octets": taille, "lignes": n_lignes, "tokens": tokens}


# ===========================================================================
# GROUPE B — PERSONA prompt-engineering : fonctionnel, optimisé, économe
# ===========================================================================
def groupe_persona():
    # PSA1 — batterie embarquée ×2
    ok1, pass1 = True, ""
    for i, tag in enumerate(("passe1", "passe2")):
        rc, out, err, lat = run(["python3", str(DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"),
                                 "--selftest"])
        m = re.search(r"(\d+)/(\d+) PASS", out + err)
        pass1 = f"{m.group(1)}/{m.group(2)}" if m else f"rc={rc}"
        ok1 = ok1 and rc == 0 and m and m.group(1) == m.group(2) == "18"
    test("persona", "PSA1", "batterie embarquée detecteur-persona --selftest 18/18 PASS ×2",
         ok1, {"selftest": pass1, "passes": 2})

    # PSA2 — détection fonctionnelle : domaine prompt-ia (PERSONA d'ingénierie des prompts)
    req = "optimise mon system prompt de chatbot LLM"
    rc, out, err, lat = run(["python3", str(DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"),
                             "--requete", req, "--json"])
    try:
        d = json.loads(out)
    except Exception:
        d = {}
    bloc = d.get("bloc_persona", "")
    test("persona", "PSA2", "détection fonctionnelle : requête prompt-ia → Prompt Engineer senior, bloc ## PERSONA",
         rc == 0 and d.get("domaine_id") == "prompt-ia"
         and str(d.get("expert", "")).startswith("Prompt Engineer senior")
         and d.get("confiance") == "CONFIRME"
         and bloc.startswith("## PERSONA"),
         {"domaine_id": d.get("domaine_id"), "expert": d.get("expert"),
          "confiance": d.get("confiance"), "score": d.get("score"),
          "mots_cles": d.get("mots_cles")})

    # PSA3 — coût tokens du bloc PERSONA : préambule compact (grille Task 33 ~4 lignes)
    bloc = d.get("bloc_persona", "")
    lignes_bloc = [l for l in bloc.splitlines() if l.strip()]
    tokens_bloc = est_tokens(bloc)
    test("persona", "PSA3", "économie : bloc PERSONA ≤ 6 lignes et < 150 tokens estimés",
         len(lignes_bloc) <= 6 and tokens_bloc < 150,
         {"lignes_bloc": len(lignes_bloc), "octets_bloc": len(bloc.encode("utf-8")),
          "tokens_bloc_estimes": tokens_bloc})

    # PSA4 — règles d'honnêteté : INDETERMINE (score 0) + FAIBLE_CONFIANCE (score 1)
    rc, out, err, lat = run(["python3", str(DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"),
                             "--requete", "résumer ce texte au kilomètre", "--json"])
    try:
        d0 = json.loads(out)
    except Exception:
        d0 = {}
    rc, out, err, lat = run(["python3", str(DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"),
                             "--requete", "un prompt", "--json"])
    try:
        d1 = json.loads(out)
    except Exception:
        d1 = {}
    test("persona", "PSA4", "honnêteté : hors registre → INDETERMINE généraliste ; 1 mot-clé → FAIBLE_CONFIANCE score 1",
         d0.get("confiance") == "INDETERMINE" and "généraliste" in str(d0.get("expert"))
         and d1.get("confiance") == "FAIBLE_CONFIANCE" and d1.get("score") == 1,
         {"hors_registre": {"confiance": d0.get("confiance"), "expert": d0.get("expert")},
          "mot_unique": {"confiance": d1.get("confiance"), "score": d1.get("score")}})

    # PSA5 — override --domaine : confiance OVERRIDE, détection court-circuitée
    rc, out, err, lat = run(["python3", str(DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"),
                             "--requete", "résumer ce texte au kilomètre", "--domaine", "prompt-ia", "--json"])
    try:
        d2 = json.loads(out)
    except Exception:
        d2 = {}
    test("persona", "PSA5", "override --domaine prompt-ia → confiance OVERRIDE",
         rc == 0 and d2.get("domaine_id") == "prompt-ia" and d2.get("confiance") == "OVERRIDE",
         {"confiance": d2.get("confiance"), "domaine_id": d2.get("domaine_id")})

    # PSA6 — déterminisme ×2 : sortie byte-identique (zéro LLM, zéro réseau)
    cmd = ["python3", str(DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"),
           "--requete", req, "--json"]
    rc, out1, err, lat1 = run(cmd)
    rc, out2, err, lat2 = run(cmd)
    test("persona", "PSA6", "déterminisme : 2 exécutions de la même requête → sorties byte-identiques",
         out1 == out2 and rc == 0, {"identiques": out1 == out2,
                                    "latences_ms": [round(lat1 * 1000, 1), round(lat2 * 1000, 1)]})

    # PSA7 — intégration skill : SKILL.md v2.4.0 §1.6 + description + §2 + éval APE-persona-domaine
    sk = SKILL_PE.read_text(encoding="utf-8")
    ev = EVALS.read_text(encoding="utf-8") if EVALS.exists() else ""
    test("persona", "PSA7", "intégration : SKILL.md v2.4.0 §1.6 + description + §2 détecteur + éval APE-persona-domaine",
         "version: 2.4.0" in sk and "### §1.6 PERSONA d'expert" in sk
         and "PERSONA" in sk.split("description:")[1].split("dependencies:")[0]
         and "detecteur-persona.py" in sk
         and "APE-persona-domaine" in ev,
         {"sk_version": "2.4.0", "section_1_6": True,
          "eval_presente": "APE-persona-domaine" in ev})

    # PSA8 — registre économe : 15 domaines (R4 script seul), stdlib, détection < 500 ms
    rc, out, err, lat = run(["python3", str(DEPOT / "skills/prompt-engineering/scripts/detecteur-persona.py"), "--liste"])
    n_domaines = sum(1 for l in out.splitlines() if "->" in l)
    src = DET.read_text(encoding="utf-8")
    imports = re.findall(r"^import (\w+)|^from (\w+)", src, re.M)
    stdlib = {"argparse", "json", "re", "sys", "unicodedata", "pathlib", "time"}
    hors_stdlib = [a or b for a, b in imports if (a or b) not in stdlib]
    test("persona", "PSA8", "registre économe : 15 domaines R4, imports stdlib uniquement, détection < 500 ms",
         n_domaines == 15 and not hors_stdlib and lat < 0.5,
         {"domaines": n_domaines, "hors_stdlib": hors_stdlib,
          "octets_script": len(src.encode("utf-8")),
          "latence_detection_ms": round(lat * 1000, 1)})


# ===========================================================================
def main():
    print("=== Task 46 G1 — tests PM-INSTALL + PERSONA prompt-engineering ($FACON2) ===")
    pm = groupe_pm_install()
    groupe_persona()
    n_pass = sum(1 for r in RESULTATS if r["verdict"] == "PASS")
    n_fail = len(RESULTATS) - n_pass
    rapport = {
        "tache": "Task 46 G1 — tests fonctionnels PM-INSTALL + PERSONA prompt-engineering",
        "directive_trace": TRACE,
        "precision_trace": TRACE_PRECIS,
        "date": "2026-12-12",
        "questions": {
            "a": "PM-INSTALL vraiment optimisé pour l'économie des tokens tout en restant performant ?",
            "b": "PERSONA d'ingénierie des prompts (prompt-engineering PERSONA) fonctionnel, optimisé, économe en tokens ?",
        },
        "cibles": {
            "pm_install": "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md v1.10.10",
            "baseline_prenoptimisation": "ecosysteme-install/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md v1.10.0 (hôte)",
            "persona": "skills/prompt-engineering/SKILL.md v2.4.0 §1.6 + scripts/detecteur-persona.py v1.0.0",
        },
        "pm_install_mesures": pm,
        "tests": RESULTATS,
        "verdict_global": f"{n_pass}/{len(RESULTATS)} PASS" if n_fail == 0 else f"{n_pass}/{len(RESULTATS)} PASS, {n_fail} FAIL",
        "rc": 0 if n_fail == 0 else 1,
    }
    OUT.write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\nVERDICT GLOBAL : {rapport['verdict_global']}")
    print(f"Rapport : {OUT}")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
