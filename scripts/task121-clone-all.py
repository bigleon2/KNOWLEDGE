#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 121 G5 — Validation des clones (clone-chat + clone-chat ALL).

9 contrôles × (1 clone complet + 6 thématiques + 1 index), ×2 idempotent.
Rapport : download/rapport-task121-clone-all.json.
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import json
import re
import sys
from pathlib import Path

MP = Path(__file__).resolve().parents[1]
DL = MP / "download"
DATE = "2026-12-06"
TRACE = "1a24a88856c78885"

CLONE_COMPLET = "mon-ecosysteme-task121-clone-2026-12-06.md"
THEMES = [
    "mon-ecosysteme-task121-clone-theme-bootstrap-certification-2026-12-06.md",
    "mon-ecosysteme-task121-clone-theme-flowith-install-2026-12-06.md",
    "mon-ecosysteme-task121-clone-theme-optimisation-gen-plan-2026-12-06.md",
    "mon-ecosysteme-task121-clone-theme-application-p2-p8-reapplication-2026-12-06.md",
    "mon-ecosysteme-task121-clone-theme-tests-economie-tokens-2026-12-06.md",
    "mon-ecosysteme-task121-clone-theme-publication-push-2026-12-06.md",
]
INDEX = "mon-ecosysteme-task121-clone-themes-index-2026-12-06.md"
INTERDITS = ["TODO", "XXX", "【", "undefined", "NaN", "____"]

RESULTATS = []


def check_clone(nom, thematique):
    t = []
    p = DL / nom
    if not p.exists():
        return [("existence", False, "fichier absent")]
    try:
        txt = p.read_text(encoding="utf-8")
        t.append(("c1_utf8_lisible", True, f"{len(txt.encode())} o"))
    except Exception as exc:
        return [("c1_utf8_lisible", False, str(exc)[:80])]
    o = len(txt.encode())
    bornes = (1500, 40000) if not thematique else (1200, 8000)
    t.append(("c2_taille_bornee", bornes[0] <= o <= bornes[1], f"{o} o ∈ [{bornes[0]}, {bornes[1]}]"))
    t.append(("c3_en_tete_clone", txt.startswith("# CLONE"), "titre # CLONE"))
    if thematique:
        t.append(("c4_garde_mono_source", "## §0 — Garde mono-source" in txt
                  and "clone complet" in txt, "§0 garde + renvoi parent"))
    else:
        t.append(("c4_regle_zero", "## §0 — RÈGLE ZÉRO" in txt, "§0 règle zéro"))
    Attendu = ["Faits clés", "Livrables persistés"] if thematique else ["§1 — CHRONOLOGIE", "§3 — DÉCISIONS", "§4", "§5 — AUTO-CLONAGE"]
    manq = [s for s in Attendu if s not in txt]
    t.append(("c5_sections_requises", not manq, "manquants : " + (",".join(manq) or "aucun")))
    t.append(("c6_date_presente", DATE in txt, DATE))
    interdits = [m for m in INTERDITS if m in txt]
    t.append(("c7_aucun_marqueur_interdit", not interdits, ",".join(interdits) or "aucun"))
    if not thematique:
        t.append(("c8_trace_directive", TRACE in txt, TRACE))
    else:
        t.append(("c8_parent_reference", CLONE_COMPLET in txt, "référence clone parent"))
    t.append(("c9_auto_contenance", "clone-chat" in txt or "Périmètre" in txt or "AUTO-CLONAGE" in txt,
              "mécanisme clonage référencé"))
    return t


def main():
    print("=== Task 121 G5 — validation clones (9 contrôles × 8 fichiers) ===")
    total_pass = 0
    total = 0
    # clone complet
    for nom, res in [(CLONE_COMPLET, check_clone(CLONE_COMPLET, False))]:
        n_pass = sum(1 for _, ok, _ in res if ok)
        total_pass += n_pass
        total += len(res)
        verdict = "PASS" if n_pass == len(res) else "FAIL"
        print(f"  {verdict} CLONE COMPLET {nom} — {n_pass}/{len(res)}")
        for c, ok, d in res:
            if not ok:
                print(f"      FAIL {c} — {d}")
        RESULTATS.append({"fichier": nom, "type": "complet", "verdict": verdict,
                          "controles": f"{n_pass}/{len(res)}", "details": res})
    # thématiques
    for nom in THEMES:
        res = check_clone(nom, True)
        n_pass = sum(1 for _, ok, _ in res if ok)
        total_pass += n_pass
        total += len(res)
        verdict = "PASS" if n_pass == len(res) else "FAIL"
        print(f"  {verdict} THÉMATIQUE {nom} — {n_pass}/{len(res)}")
        for c, ok, d in res:
            if not ok:
                print(f"      FAIL {c} — {d}")
        RESULTATS.append({"fichier": nom, "type": "thematique", "verdict": verdict,
                          "controles": f"{n_pass}/{len(res)}", "details": res})
    # index
    p = DL / INDEX
    idx_txt = p.read_text(encoding="utf-8") if p.exists() else ""
    idx_checks = [
        ("i1_existence", p.exists(), str(p)),
        ("i2_6_themes_listes", all(th in idx_txt for th in THEMES), "6 thèmes listés"),
        ("i3_faits_transverses", "Faits transverses" in idx_txt, "section faits transverses"),
        ("i4_clone_complet_reference", CLONE_COMPLET in idx_txt, "référence canonique"),
        ("i5_aucun_interdit", not [m for m in INTERDITS if m in idx_txt], "aucun marqueur"),
        ("i6_trace", TRACE in idx_txt, TRACE),
    ]
    n_pass = sum(1 for _, ok, _ in idx_checks if ok)
    total_pass += n_pass
    total += len(idx_checks)
    verdict = "PASS" if n_pass == len(idx_checks) else "FAIL"
    print(f"  {verdict} INDEX {INDEX} — {n_pass}/{len(idx_checks)}")
    for c, ok, d in idx_checks:
        if not ok:
            print(f"      FAIL {c} — {d}")
    RESULTATS.append({"fichier": INDEX, "type": "index", "verdict": verdict,
                      "controles": f"{n_pass}/{len(idx_checks)}", "details": idx_checks})

    verdict_global = "PASS" if total_pass == total else "FAIL"
    print(f"\nVERDICT : {verdict_global} ({total_pass}/{total} contrôles, 8 fichiers)")
    rap = {"tache": "task121-clone-all", "verdict": verdict_global,
           "controles": f"{total_pass}/{total}", "fichiers": RESULTATS}
    (DL / "rapport-task121-clone-all.json").write_text(json.dumps(rap, ensure_ascii=False, indent=2), encoding="utf-8")
    sys.exit(0 if verdict_global == "PASS" else 1)


if __name__ == "__main__":
    main()
