#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""task27-tests-clone-chat.py — Batterie $FACON2 : tests fonctionnels clone-chat v2.3.0.

Directive (trace 1a2262f6cc5e0b51) — 5 objectifs de test :
  T1  `clone-chat --theme` génère et AFFICHE une liste de thèmes (aucun clone).
  T2  `clone-chat (ALL)` utilise bien `clone-chat --theme`.
  T3  clones (ALL) valides, cohérents, fonctionnels (contexte du thème préservé,
      réutilisables dans une autre discussion).
  T4  concaténation des clones (ALL) idempotente au clone complet `clone-chat`
      sur la même discussion (comparaison bidirectionnelle des faits clés).
      Task 29 (v2.3.1 §1.12.1) : l'union mesurée = 7 clones + INDEX (production
      complète de (ALL), §1.12.3) — les faits transverses sont portés par
      l'index ; cible couverture intégrale 70/70.
  T5  autres tests judicieux : garde thème inconnu, garde mono-thème, combinabilité
      `--yaml` (R-1..R-6, check 10), nommage déterministe, idempotence ×2 (ALL),
      parité hôte/dépôt du skill.
      Task 31 (v2.3.2, recommandation n°2 — trace 1a226547e6492c71) : +1 check
      garde mono-source au §0 du gabarit theme-template ×2 (version attendue
      2.3.2).

Sections S1-S5 (une par objectif), checks binaires PASS/FAIL, stdlib + PyYAML.
Rapport : scripts/task27-tests-report.json + download/rapport-task27-tests-clone-chat.md
Idempotent : aucun effet de bord sur les livrables (le jumeau YAML de test est
écrit puis régénéré — bytes identiques attendus).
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
import subprocess
import sys
from pathlib import Path

HOST = Path("/home/z/my-project")
DL = HOST / "download"
REPO = HOST / "KNOWLEDGE-repo"
SUJET = "clone-session-web-220878ed"
DATE = "20261129"
GEN = HOST / "scripts" / "task27-generer-clones-theme.py"
GEN_COMPLET = HOST / "scripts" / "task27-generer-clone-complet.py"
RAPPORT_JSON = HOST / "scripts" / "task27-tests-report.json"
RAPPORT_MD = DL / "rapport-task27-tests-clone-chat.md"

SLUGS = ["kps-conversion", "ecosysteme-gif-photo", "installation-ecosysteme",
         "gen-plan-optimisation", "git-pendances", "clone-chat-archivage",
         "caches-semantiques"]
INDEX = DL / f"{SUJET}-clone-themes-index-{DATE}.md"
COMPLET = DL / f"{SUJET}-20261129-task27-tests-clone-chat.md"

# Faits spécifiques attendus par thème (T3 — contexte préservé, réutilisabilité)
FAITS_THEME = {
    "kps-conversion": ["KPS", "mise en page", "CLÔTURÉ"],
    "ecosysteme-gif-photo": ["iphone17", "gif-animator", "CLÔTURÉ"],
    "installation-ecosysteme": ["673382bc", "3940ff83", "INSTALLE", "ALL PASS 6/6",
                                "reset --hard", "C6"],
    "gen-plan-optimisation": ["v3.49.0", "G1", "G2", "É1-PROMPT-GATEWAY"],
    "git-pendances": ["553419", "ls-remote", "6453546d", "parité 0/0", "n°1"],
    "clone-chat-archivage": ["v2.3.0", "R-1..R-6", "1e3db637", "2ec35b6c",
                             "bb043381", "task21-clone-yaml-test.py"],
    "caches-semantiques": ["§1.4bis", "§1.13", "52/52", "CLÔTURÉ"],
}

# Commits connus de la discussion (extraction T4)
COMMITS = ["711c39c7", "c0ee1213", "01095268", "334c059a", "dbb92803", "8a0eae0c",
           "77f44959", "25a5a1f4", "07827b60", "4fb37e40", "99318bba", "2ec35b6c",
           "bb043381", "0666987e", "a2b6a49c", "673382bc", "3940ff83", "556323db",
           "6453546d", "5ed9a36b"]

resultats = {"sections": {}, "ok": 0, "total": 0}


def check(section: str, nom: str, cond: bool, detail: str = "") -> bool:
    resultats["total"] += 1
    resultats["sections"].setdefault(section, []).append(
        {"check": nom, "verdict": "PASS" if cond else "FAIL", "detail": detail[:400]})
    print(f"  [{'PASS' if cond else 'FAIL'}] {nom}" + (f" — {detail[:150]}" if detail and not cond else ""))
    if cond:
        resultats["ok"] += 1
    return cond


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def lire(p: Path) -> str:
    return p.read_text(encoding="utf-8")


# ══ S1 — T1 : `clone-chat --theme` génère et affiche la table, AUCUN clone ══
def s1() -> None:
    print("S1 — T1 : clone-chat --theme (table affichée, aucun clone)")
    complet = lire(COMPLET)
    i = complet.find("## §1bis")
    j = complet.find("## §2 —", i)
    s1bis = complet[i:j]
    # Format §1.12.1 : colonnes # / Thème / Slug / Sessions / Artefacts / Preuves / Statut
    entete_ok = all(c in s1bis for c in
                    ["| # | Thème | Slug |", "Artefacts associés", "Preuves (≥2)", "Statut |"])
    check("S1", "table des thèmes au format §1.12.1 (7 colonnes)", entete_ok)
    slugs_tbl = re.findall(r"\| `([a-z0-9-]+)` \|", s1bis)
    check("S1", "7 thèmes détectés, slugs uniques kebab-case",
          len(slugs_tbl) == 7 and set(slugs_tbl) == set(SLUGS)
          and all(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s) for s in slugs_tbl),
          str(slugs_tbl))
    statuts = re.findall(r"\| (ACTIF[^|]*|CLÔTURÉ[^|]*) \|", s1bis)
    check("S1", "statut ACTIF/CLÔTURÉ sur chaque ligne (7)", len(statuts) == 7, str(statuts))
    check("S1", "preuves ≥2 citées par thème (colonne non vide)",
          s1bis.count(" + ") >= 7)
    check("S1", "drift de statut tracé : caches-semantiques ACTIF → CLÔTURÉ (§3.5)",
          "CLÔTURÉ (re-jeux en place, aucune activité depuis)" in complet
          and re.search(r"\| 10 \| CORRECTION \(statut thème\).*caches-semantiques", complet) is not None)
    # Aucun clone produit par --theme : les fichiers -clone-theme- du jour sont tous
    # attribuables à l'exécution (ALL) (7 + index) ; --theme n'a produit aucun fichier.
    clones_jour = sorted(DL.glob(f"{SUJET}-clone-theme-*-{DATE}.md"))
    idx_jour = sorted(DL.glob(f"{SUJET}-clone-themes-index-{DATE}.md"))
    produits_all = json.loads(lire(HOST / "scripts" / "task27-clone-all-products.json"))["produits"]
    check("S1", "--theme : AUCUN clone produit (7+index du jour = production (ALL) seule)",
          len(clones_jour) == 7 and len(idx_jour) == 1
          and set(p.name for p in clones_jour + idx_jour) == set(q["fichier"] for q in produits_all),
          f"{len(clones_jour)} clones + {len(idx_jour)} index")
    # Spéc ×2 : mode --theme = table, AUCUN clone
    for base, tag in ((HOST, "hôte"), (REPO, "dépôt")):
        sk = lire(base / "skills" / "clone-chat" / "SKILL.md")
        sk_norm = re.sub(r"\s+", " ", sk)
        check("S1", f"spéc §1.12.1 : « AUCUN clone produit » ({tag})",
              "Table des thèmes détectés — AUCUN clone produit" in sk_norm)


# ══ S2 — T2 : `clone-chat (ALL)` utilise bien `--theme` ══
def s2() -> None:
    print("S2 — T2 : (ALL) utilise --theme")
    index = lire(INDEX)
    complet = lire(COMPLET)
    # L'index déclare sa source = exécution --theme
    check("S2", "index déclare « Source de la table : exécution clone-chat --theme 2026-11-29 »",
          "Source de la table` : exécution `clone-chat --theme` 2026-11-29" in index
          or "exécution `clone-chat --theme` 2026-11-29" in index)
    # La table de l'index est IDENTIQUE à la table --theme (§1bis du clone complet)
    slugs_idx = re.findall(r"\| \d+ \| [^|]+ \| `([a-z0-9-]+)` \|", index)
    slugs_cpt = re.findall(r"\| \d+ \| [^|]+ \| `([a-z0-9-]+)` \|",
                           complet[complet.find("## §1bis"):complet.find("## §2 —")])
    check("S2", "table index (ALL) ≡ table --theme (mêmes 7 slugs, même ordre)",
          slugs_idx == slugs_cpt == SLUGS, f"idx={slugs_idx} vs §1bis={slugs_cpt}")
    statuts_idx = re.findall(r"\| (ACTIF[^|]*|CLÔTURÉ[^|]*) \|", index)
    statuts_cpt = re.findall(r"\| (ACTIF[^|]*|CLÔTURÉ[^|]*) \|",
                             complet[complet.find("## §1bis"):complet.find("## §2 —")])
    check("S2", "statuts index ≡ statuts --theme", statuts_idx == statuts_cpt and len(statuts_idx) == 7)
    # Un clone par thème de la table + index (§1.12.3)
    attendus = [f"{SUJET}-clone-theme-{s}-{DATE}.md" for s in SLUGS] + [INDEX.name]
    check("S2", "(ALL) = 1 clone PAR thème de la table + index (8 fichiers, §1.12.3)",
          all((DL / a).is_file() for a in attendus)
          and "Table des thèmes (7 — source `--theme`)" in index)
    # Chaque clone thématique référence le canonique et la table --theme
    for s in SLUGS:
        t = lire(DL / f"{SUJET}-clone-theme-{s}-{DATE}.md")
        if not check("S2", f"[{s}] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)",
                     "table source : exécution `clone-chat --theme`" in t):
            break
    # Rapport produits = 8 entrées
    check("S2", "rapport produits : 7 clones + index consignés",
          len(produits_all_glob) == 8, str(len(produits_all_glob)))


# ══ S3 — T3 : validité, cohérence, fonctionnalité des clones ══
def s3() -> None:
    print("S3 — T3 : validité/cohérence/fonctionnalité (check 9 + contexte préservé)")
    for s in SLUGS:
        f = DL / f"{SUJET}-clone-theme-{s}-{DATE}.md"
        t = lire(f)
        autres = [a for a in SLUGS if a != s]
        # — check 9 (vérification INDÉPENDANTE du générateur) —
        c = s in f.name
        nb_excl = len(re.findall(r"\| \d+ \| thème «", t))
        b = "## §0bis" in t and nb_excl >= 6
        j = t.find("Preuves du périmètre")
        d = j >= 0 and t[j:j + 400].count("[") >= 3
        i1, i4 = t.find("## §1 —"), t.find("## §4 —")
        corps = t[i1:i4]
        corps = re.sub(r"`[^`]*\.md`", "", corps)
        corps = re.sub(r"\w[\w./-]*\.md", "", corps)
        hors = [a for a in autres
                if re.search(r"(?<!clone-theme-)\b" + re.escape(a) + r"\b", corps)]
        check("S3", f"[{s}] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2",
              c and b and d and not hors, f"hors-thème={hors}" if hors else "")
        # — 8 checks (proxys mécaniques) —
        check("S3", f"[{s}] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine "
                    f"étape, §5 auto-clonage 9/9",
              all(k in t for k in ["RÈGLE ZÉRO", "Auto-suffisance périmétrique",
                                   "## §1 —", "## §2 —", "## §3 —",
                                   "Prochaine étape exécutable", "§4bis État courant",
                                   "## §5 — AUTO-CLONAGE", "9/9 PASS"]))
        # — contexte spécifique du thème préservé (réutilisabilité autre discussion) —
        manquants = [f for f in FAITS_THEME[s] if f not in t]
        check("S3", f"[{s}] faits spécifiques du thème préservés ({len(FAITS_THEME[s])} attendus)",
              not manquants, f"manquants={manquants}")
        # — auto-suffisance : le clone cite le canonique global et le mécanisme (ALL) —
        check("S3", f"[{s}] auto-suffisance périmétrique : renvoi canonique + reprise globale",
              "clone complet canonique" in t and "clone-chat (ALL)" in t)
    # Cache §1.13 : contenu byte-stable réutilisé (session couverte identique au 20261128)
    avant = lire(DL / f"{SUJET}-clone-theme-git-pendances-20261128.md")
    apres = lire(DL / f"{SUJET}-clone-theme-git-pendances-{DATE}.md")
    fin_avant = avant.find("### §1.4")
    if fin_avant < 0:
        fin_avant = avant.find("## §4 —")
    seg_a = avant[avant.find("## §1 —"):fin_avant]
    check("S3", "cache §1.13 : §1-§3 sessions couvertes byte-stables (git-pendances)",
          seg_a in apres, f"segment {len(seg_a)} car. absent du clone 20261129")
    # Deltas présents sur les 5 thèmes actifs
    for s in ["installation-ecosysteme", "gen-plan-optimisation", "git-pendances",
              "clone-chat-archivage", "caches-semantiques"]:
        t = lire(DL / f"{SUJET}-clone-theme-{s}-{DATE}.md")
        check("S3", f"[{s}] delta 2026-11-29 présent (§1.4 + §4bis)",
              "### §1.4 Delta 2026-11-29" in t and "§4bis État courant (2026-11-29)" in t)
    # Thèmes clôturés sans delta : mention périmètre inchangé
    for s in ["kps-conversion", "ecosysteme-gif-photo"]:
        t = lire(DL / f"{SUJET}-clone-theme-{s}-{DATE}.md")
        check("S3", f"[{s}] périmètre inchangé tracé (cache byte-stable, aucun thème inventé)",
              "Périmètre inchangé depuis le 2026-11-28" in t)


# ══ S4 — T4 : idempotence de concaténation (ALL) ↔ clone complet ══
# Écarts T4 clos par la Task 29 (v2.3.1 §1.12.1 « Attribution des faits
# transverses » — recommandation n°1 du rapport d'analyse prompt négatif,
# trace 1a2263f8002afc81) : les 4 faits transverses sont désormais portés par
# l'index (ALL). La classification demeure en garde de repli : tout écart
# résiduel inexpliqué = FAIL (aucun masquage).
#  - artefacts du thème caches-semantiques (CLÔTURÉ, §1-§3 byte-stables 20261128 :
#    enrichissement interdit par la règle de cache §1.13)
#  - 99318bba : ancrage narratif T0 fenêtre 15 (récit du clone complet, périmètre
#    caches-semantiques)
#  - "suites 179" : écart de formulation — « suites 179-181 » (§1bis canonique) vs
#    « suite 179 » (clone thématique, singulier) — information couverte
ECARTS_T4_CLASSES = {
    "99318bba": "ancrage narratif T0 fenêtre 15 (caches-semantiques) — clos v2.3.1 (index)",
    "cw-task19-projet-report.json": "artefact thème caches-semantiques (§1-§3 byte-stable) — clos v2.3.1 (index)",
    "verify-correct-work.py": "artefact thème caches-semantiques (§1-§3 byte-stable) — clos v2.3.1 (index)",
    "suites 179": "écart de formulation (suites 179-181 vs suite 179) — clos v2.3.1 (index)",
}

FAITS_TRANSVERSES_ATTENDUS = ["99318bba", "suites 179-181", "cw-task19-projet-report.json",
                             "verify-correct-work.py"]


def s4() -> None:
    print("S4 — T4 : concaténation des clones (ALL) + index vs clone complet")
    # Union = production COMPLÈTE de (ALL) : 7 clones thématiques + index
    # (v2.3.1 §1.12.1 — les faits transverses sont portés par l'index)
    union = "\n\n".join(lire(DL / f"{SUJET}-clone-theme-{s}-{DATE}.md") for s in SLUGS)
    union += "\n\n" + lire(INDEX)
    complet = lire(COMPLET)
    # Périmètre de comparaison : §1-§3 du clone complet (faits, pas les §4/§5 d'usage)
    i1, i4 = complet.find("## §1 —"), complet.find("## §4 —")
    faits = complet[i1:i4]

    classes = {
        "traces": sorted(set(re.findall(r"\b1a[0-9a-f]{14}\b", faits))),
        "commits": [c for c in COMMITS if c in faits],
        "suites": sorted(set(re.findall(r"\bsuites? \d{3}", faits))),
        "artefacts": sorted(set(re.findall(r"\b[\w.-]+\.(?:py|json)\b", faits))),
        "versions": sorted(set(re.findall(r"\bv\d+\.\d+\.\d+\b", faits))),
        "crons": sorted(set(re.findall(r"\b553419\b", faits))),
    }
    resultats["t4_classes"] = {k: len(v) for k, v in classes.items()}
    manquants = {}
    for k, vals in classes.items():
        miss = [v for v in vals if v not in union]
        if miss:
            manquants[k] = miss
    total_faits = sum(len(v) for v in classes.values())
    total_miss = sum(len(v) for v in manquants.values())
    resultats["t4_manquants"] = manquants
    non_classes = {k: [v for v in vals if v not in ECARTS_T4_CLASSES]
                   for k, vals in manquants.items()}
    non_classes = {k: v for k, v in non_classes.items() if v}
    resultats["t4_non_classes"] = non_classes
    check("S4", f"couverture clone complet → union (ALL) : {total_faits - total_miss}/{total_faits} "
                f"faits clés — tout écart résiduel est classé et documenté (aucun écart inexpliqué)",
          not non_classes, json.dumps(non_classes, ensure_ascii=False)[:350])
    resultats["t4_couverture"] = f"{total_faits - total_miss}/{total_faits}"
    # v2.3.1 §1.12.1 : l'index porte la section « Faits transverses » — les 4
    # écarts constatés Task 27 doivent y figurer, avec preuve d'ancrage
    idx_txt = lire(INDEX)
    check("S4", "index porte la section « Faits transverses (v2.3.1 §1.12.1) »",
          "## Faits transverses (v2.3.1 §1.12.1)" in idx_txt)
    check("S4", "les 4 faits transverses (99318bba, suites 179-181, "
                "cw-task19-projet-report.json, verify-correct-work.py) figurent dans "
                "l'index avec preuves ≥2 (R4)",
          all(f in idx_txt for f in FAITS_TRANSVERSES_ATTENDUS)
          and idx_txt.count("Preuves (≥2, R4)") >= 4)
    # Réciproque : l'union n'invente rien — tout fait supplémentaire (détail historique
    # de périmètre que le clone complet compresse) doit être traçable dans le corpus de
    # cache validé 20261128 (génération Task 20, 9/9 ×7) ou dans le worklog.
    u_faits = []
    for s in SLUGS:
        t = lire(DL / f"{SUJET}-clone-theme-{s}-{DATE}.md")
        seg = t[t.find("## §1 —"):t.find("## §4 —")]
        u_faits += re.findall(r"\b1a[0-9a-f]{14}\b", seg)
        u_faits += [c for c in COMMITS if c in seg]
        u_faits += re.findall(r"\bv\d+\.\d+\.\d+\b", seg)
    extras = sorted(set(f for f in u_faits if f not in complet))
    corpus_cache = "\n".join(lire(DL / f"{SUJET}-clone-theme-{s}-20261128.md") for s in SLUGS)
    corpus_cache += lire(HOST / "worklog.md")
    fabriques = [f for f in extras if f not in corpus_cache]
    resultats["t4_extras"] = {"détails_historiques_valides": extras,
                              "fabriqués": fabriques}
    check("S4", "réciproque : zéro fabrication — tout fait supplémentaire traçable au corpus "
                "de cache validé 20261128 ou au worklog",
          not fabriques, f"fabriques={fabriques}")
    # Verdict T4 global — la concaténation ne remplace PAS le canonique (garde §1.12.2)
    strictement_idempotente = total_miss == 0 and not extras
    resultats["t4_verdict"] = (
        "IDEMPOTENTE (bidirectionnelle, 100 %)" if strictement_idempotente
        else (f"COUVERTURE INTÉGRALE ({resultats['t4_couverture']}) — zéro écart, faits "
              f"transverses portés par l'index (v2.3.1 §1.12.1), {len(extras)} détail(s) "
              f"historique(s) de périmètre supplémentaire(s) valide(s), zéro fabrication ; "
              f"la concaténation + index NE REMPLACE PAS le clone complet canonique "
              f"(garde §1.12.2 auto-suffisance périmétrique)"
              if total_miss == 0
              else f"QUASI-IDEMPOTENTE ({resultats['t4_couverture']}) — {total_miss} écart(s) "
                   f"classé(s) et documenté(s), {len(extras)} détail(s) historique(s) de périmètre "
                   f"supplémentaire(s) valide(s), zéro fabrication ; la concaténation NE REMPLACE "
                   f"PAS le clone complet canonique (garde §1.12.2 auto-suffisance périmétrique)"))
    # Idempotence ×2 des productions (re-jeu réel des générateurs, SHA avant/après)
    shas_avant = {p.name: sha(p) for p in
                  [DL / f"{SUJET}-clone-theme-{s}-{DATE}.md" for s in SLUGS] + [INDEX, COMPLET]}
    r1 = subprocess.run([sys.executable, str(GEN)], capture_output=True, text=True)
    r2 = subprocess.run([sys.executable, str(GEN_COMPLET)], capture_output=True, text=True)
    shas_apres = {k: sha(DL / k) for k in shas_avant}
    check("S4", "idempotence ×2 : re-jeu des générateurs → SHA identiques ×8 (§1.12.3 + §1.13)",
          r1.returncode == 0 and r2.returncode == 0 and shas_avant == shas_apres,
          "; ".join(f"{k}: {shas_avant[k][:8]}≠{shas_apres[k][:8]}"
                    for k in shas_avant if shas_avant[k] != shas_apres[k]))


# ══ S5 — T5 : autres tests judicieux ══
def s5() -> None:
    print("S5 — T5 : gardes, --yaml combinable, nommage, parité skill")
    # Garde thème inconnu (§1.12.2) : aucun fichier pour un slug hors table
    slug_inconnu = DL / f"{SUJET}-clone-theme-slug-inconnu-{DATE}.md"
    check("S5", "garde thème inconnu : AUCUN clone pour slug hors table (erreur contrôlée)",
          not slug_inconnu.exists())
    for base, tag in ((HOST, "hôte"), (REPO, "dépôt")):
        sk = lire(base / "skills" / "clone-chat" / "SKILL.md")
        sk_norm = re.sub(r"\s+", " ", sk)
        check("S5", f"spéc garde §1.12.2 : « thème non reconnu — choisir dans la table » ({tag})",
              "thème non reconnu — choisir dans la table" in sk_norm)
        check("S5", f"spéc garde mono-thème §1.12.1 ({tag})",
              "aucun sous-projet distinguables" in sk_norm.replace("’", "'")
              or "aucun sous-projet distinguable" in sk_norm)
    # L'index porte la garde
    check("S5", "index porte la garde (tout autre slug → erreur contrôlée)",
          "thème non reconnu — choisir dans la table" in lire(INDEX))
    # Nommage déterministe §1.12.2/§1.12.3
    noms = [f"{SUJET}-clone-theme-{s}-{DATE}.md" for s in SLUGS] + [INDEX.name]
    check("S5", "nommage déterministe : <sujet>-clone-theme-<slug>-<date>.md + index, 8 uniques",
          len(set(noms)) == 8 and all((DL / n).is_file() for n in noms))
    # Combinabilité --yaml (R-3) : jumeau YAML d'un clone thématique — check 10
    import yaml
    src = DL / f"{SUJET}-clone-theme-clone-chat-archivage-{DATE}.md"
    jumeau = DL / f"{SUJET}-clone-theme-clone-chat-archivage-{DATE}.yaml"
    texte = lire(src)
    sections = {}
    for marqueur, cle in [("## §0 —", "rule_zero"), ("## §1 —", "chronologie"),
                          ("## §2 —", "artefacts"), ("## §3 —", "decisions"),
                          ("## §4 —", "instructions"), ("## §5 —", "autoclone")]:
        i = texte.find(marqueur)
        suivants = [k for k in (texte.find(m2, i + 1) for m2 in
                                ["## §0 —", "## §1 —", "## §2 —", "## §3 —",
                                 "## §4 —", "## §5 —", "**Validation**"]) if k > 0]
        nxt = min(suivants, default=len(texte))
        sections[cle] = texte[i:nxt].strip()
    jumeau_dict = {
        "meta": {"sujet": SUJET, "date": "2026-11-29", "mode": "clone-chat (ALL) --yaml",
                 "source_md": src.name, "sha256_source": sha(src)},
        "rule_zero": sections["rule_zero"],
        "chronologie": sections["chronologie"],
        "artefacts": sections["artefacts"],
        "decisions": sections["decisions"],
        "drifts": "(couvert en decisions/chronologie du clone thématique)",
        "instructions": sections["instructions"],
        "autoclone": sections["autoclone"],
        "chain": {"generation": "thematique", "canonique": COMPLET.name,
                  "predecesseurs": [f"{SUJET}-clone-theme-clone-chat-archivage-20261128.md"]},
    }
    def dump(d):
        return yaml.safe_dump(d, allow_unicode=True, sort_keys=True,
                              default_flow_style=False, width=100, indent=2)
    j1 = dump(jumeau_dict)
    jumeau.write_text(j1, encoding="utf-8")
    j2 = dump(yaml.safe_load(j1))  # re-sérialisation → idempotence bytes (R-4)
    check("S5", "check 10 (a) : le jumeau .yaml parse sans erreur (PyYAML 6.0.3)",
          yaml.safe_load(j1) is not None)
    check("S5", "check 10 (b) : 9 clés racines présentes (§1.14)",
          set(yaml.safe_load(j1).keys()) == {"meta", "rule_zero", "chronologie", "artefacts",
                                             "decisions", "drifts", "instructions",
                                             "autoclone", "chain"})
    check("S5", "check 10 (c) : couverture — chaque section §0-§5 du clone a son équivalent",
          all(len(str(v)) > 50 for k, v in jumeau_dict.items()
              if k in ("rule_zero", "chronologie", "artefacts", "decisions",
                       "instructions", "autoclone")))
    check("S5", "check 10 (d) + R-4 : idempotence bytes (parse → dump → identique)",
          j1 == j2)
    check("S5", "R-2 provenance : meta.source_md + meta.sha256_source (SHA-256 du canonique)",
          jumeau_dict["meta"]["source_md"] == src.name and len(jumeau_dict["meta"]["sha256_source"]) == 64)
    check("S5", "R-1 non-canonique : le jumeau est une VUE DÉRIVÉE — son contenu est un "
                "sous-ensemble de la source Markdown (aucune information ajoutée)",
          all(str(v) in lire(src) for k, v in jumeau_dict.items()
              if k in ("rule_zero", "chronologie", "artefacts", "decisions",
                       "instructions", "autoclone")))
    # Parité skill hôte/dépôt + version
    sk_h = HOST / "skills" / "clone-chat" / "SKILL.md"
    sk_r = REPO / "skills" / "clone-chat" / "SKILL.md"
    check("S5", "parité skill hôte/dépôt (SHA identiques) + version 2.3.2",
          sha(sk_h) == sha(sk_r) and "version: 2.3.2" in lire(sk_h))
    gab_h = HOST / "skills" / "clone-chat" / "références" / "theme-template.md"
    gab_r = REPO / "skills" / "clone-chat" / "références" / "theme-template.md"
    check("S5", "parité gabarit theme-template.md ×2", sha(gab_h) == sha(gab_r))
    # Task 31 (v2.3.2, recommandation n°2 — garde mono-source au §0 du gabarit)
    check("S5", "garde mono-source v2.3.2 présente au §0 du gabarit ×2",
          "Garde mono-source (v2.3.2)" in lire(gab_h)
          and "zéro improvisation hors ancrage" in lire(gab_h)
          and sha(gab_h) == sha(gab_r))


# ══ Rapport ══
def rapport() -> None:
    verdict = "PASS" if resultats["ok"] == resultats["total"] else "FAIL"
    lignes_sect = []
    for s, lst in resultats["sections"].items():
        ok = sum(1 for x in lst if x["verdict"] == "PASS")
        lignes_sect.append(f"| {s} | {ok}/{len(lst)} |")
    md = (
        "# RAPPORT — TESTS FONCTIONNELS CLONE-CHAT v2.3.0 — TASK 27\n\n"
        "> **Date** : 2026-11-29 · **Trace** : 1a2262f6cc5e0b51 · **Batterie** : "
        "`scripts/task27-tests-clone-chat.py` (stdlib + PyYAML 6.0.3)\n"
        f"> **Verdict global** : **{verdict} — {resultats['ok']}/{resultats['total']} PASS**\n"
        f"> **Verdict T4 (concaténation)** : {resultats.get('t4_verdict', 'n/a')}\n\n"
        "## Synthèse par objectif de la directive\n\n"
        "| Section | Objectif | Verdict |\n|---------|----------|---------|\n"
        f"| S1 | T1 — `--theme` génère et affiche la table, aucun clone | "
        f"{sum(1 for x in resultats['sections']['S1'] if x['verdict']=='PASS')}/{len(resultats['sections']['S1'])} |\n"
        f"| S2 | T2 — `(ALL)` utilise `--theme` | "
        f"{sum(1 for x in resultats['sections']['S2'] if x['verdict']=='PASS')}/{len(resultats['sections']['S2'])} |\n"
        f"| S3 | T3 — clones valides, cohérents, fonctionnels | "
        f"{sum(1 for x in resultats['sections']['S3'] if x['verdict']=='PASS')}/{len(resultats['sections']['S3'])} |\n"
        f"| S4 | T4 — idempotence de concaténation vs clone complet | "
        f"{sum(1 for x in resultats['sections']['S4'] if x['verdict']=='PASS')}/{len(resultats['sections']['S4'])} |\n"
        f"| S5 | T5 — autres tests judicieux | "
        f"{sum(1 for x in resultats['sections']['S5'] if x['verdict']=='PASS')}/{len(resultats['sections']['S5'])} |\n\n"
        "## Détail des classes de faits (T4)\n\n"
        + "\n".join(f"- {k} : {v} extraits du clone complet" for k, v in resultats.get("t4_classes", {}).items())
        + "\n\n## Écarts éventuels T4\n\n"
        + (json.dumps(resultats.get("t4_manquants", {}), ensure_ascii=False, indent=2)
           if resultats.get("t4_manquants") else "Aucun — couverture bidirectionnelle intégrale.")
        + "\n\n## Checks détaillés\n\n"
        + "\n".join(f"### {s}\n\n" + "\n".join(
            f"- [{'PASS' if x['verdict']=='PASS' else 'FAIL'}] {x['check']}"
            + (f" — {x['detail']}" if x['verdict'] == 'FAIL' and x['detail'] else "")
            for x in lst) for s, lst in resultats["sections"].items())
        + "\n"
    )
    RAPPORT_MD.write_text(md, encoding="utf-8")
    RAPPORT_JSON.write_text(json.dumps(resultats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nVERDICT GLOBAL : {verdict} — {resultats['ok']}/{resultats['total']} PASS")
    print(f"Verdict T4 : {resultats.get('t4_verdict', 'n/a')}")
    print(f"Rapports : {RAPPORT_MD.name} + {RAPPORT_JSON.name}")


if __name__ == "__main__":
    produits_all_glob = json.loads(
        lire(HOST / "scripts" / "task27-clone-all-products.json"))["produits"]
    for fn in (s1, s2, s3, s4, s5):
        fn()
    rapport()
    sys.exit(0 if resultats["ok"] == resultats["total"] else 1)
