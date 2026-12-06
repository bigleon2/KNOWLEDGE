#!/usr/bin/env python3
"""Arbitre correct-work — projet optimisation gen-plan (session 2026-12-05).
Contrôles mécaniques P1-P6 sur les livrables download/ de la session.
Sortie : verdict JSON, rc 0 si PASS, 1 si FAIL, 2 si erreur."""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import json, os, re, sys, urllib.request

R = "/home/z/my-project"
LIVRABLES = {
    "plan": f"{R}/download/plan-actions-optimisation-gen-plan.md",
    "analyse": f"{R}/download/ANALYSE-GEN-PLAN-OPTIMISATION.md",
    "prompts": f"{R}/download/PROMPTS-GENERIQUES-OPTIMISES.md",
}
ECOS = f"{R}/skills"
URLS_RAW = [
    "https://raw.githubusercontent.com/bigleon2/KNOWLEDGE/main/skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md",
]
URL_TREE = "https://github.com/bigleon2/KNOWLEDGE/tree/main/skills/"
PLACEHOLDERS = ["【", "XXX", "TODO_", "undefined", "NaN", "待补充", "____"]

def p1_existence():
    miss = [k for k, p in LIVRABLES.items() if not (os.path.isfile(p) and os.path.getsize(p) > 500)]
    return not miss, f"manquants: {miss or 'aucun'}"

def p2_placeholders():
    fails = []
    for k, p in LIVRABLES.items():
        t = open(p, encoding="utf-8").read()
        for ph in PLACEHOLDERS:
            if ph in t:
                fails.append(f"{k}:{ph}")
    return not fails, f"placeholders: {fails or 'aucun'}"

def p3_chiffres():
    t = open(LIVRABLES["analyse"], encoding="utf-8").read()
    reels = {
        "46 841": os.path.getsize(f"{ECOS}/gen-plan/SKILL.md"),
        "67 352": os.path.getsize(f"{ECOS}/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"),
        "238 304": os.path.getsize(f"{ECOS}/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md"),
        "58 292": os.path.getsize(f"{ECOS}/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md"),
    }
    refs = f"{ECOS}/gen-plan/references"
    reels["181 683"] = sum(os.path.getsize(os.path.join(refs, f)) for f in os.listdir(refs)
                           if os.path.isfile(os.path.join(refs, f)))
    bad = [lbl for lbl, real in reels.items() if lbl not in t or int(lbl.replace(" ", "")) != real]
    g = open(f"{ECOS}/gen-plan/references/grille-token.md", encoding="utf-8").read()
    grille_ok = ("12200" in g or "12 200" in g) and ("52 000" in t or "52000" in t)
    return (not bad) and grille_ok, f"chiffres erronés: {bad or 'aucun'}; grille row12 citée: {grille_ok}"

def p4_urls():
    res = []
    for u in URLS_RAW:
        try:
            req = urllib.request.Request(u, method="GET", headers={"Range": "bytes=0-64", "User-Agent": "correct-work/2.12"})
            with urllib.request.urlopen(req, timeout=20) as r:
                res.append(f"raw fichier: HTTP {r.status}")
        except Exception as e:
            res.append(f"raw fichier: ECHEC {e}")
    # l'URL arbre doit être une page github.com de navigation (format), jamais raw (404 sur les répertoires)
    t = open(LIVRABLES["prompts"], encoding="utf-8").read()
    tree_ok = URL_TREE in t and "raw.githubusercontent.com/bigleon2/KNOWLEDGE/main/skills/\n" not in t
    res.append(f"URL arbre navigation: {'OK' if tree_ok else 'KO'}")
    return all((": HTTP 2" in x) or (": OK" in x) for x in res), "; ".join(res)

def p5_structure_prompts():
    t = open(LIVRABLES["prompts"], encoding="utf-8").read()
    sections = [s for s in ["/1", "/2", "/3", "/4", "/5", "/R"] if f"## {s} " in t]
    fences = t.count("```") % 2 == 0
    # aucune URL blob github utilisable dans les blocs de prompt
    blocs = re.findall(r"```text\n(.*?)```", t, re.S)
    blob = [i for i, b in enumerate(blocs) if "github.com" in b and "/blob/" in b]
    return (len(sections) == 6 and fences and not blob), (
        f"sections: {len(sections)}/6; fences paires: {fences}; blob URLs dans blocs: {len(blob)}")

def p6_non_regression_skills():
    # D2 : aucune mutation des formes installées (git status du profil)
    import subprocess
    r = subprocess.run(["git", "-C", R, "status", "--porcelain"], capture_output=True, text=True)
    mut = [l for l in r.stdout.splitlines() if l.strip() and "skills/" in l and "?? skills/tool-results" not in l]
    # tool-results n'est pas une forme installée ; download/ et worklog attendus comme modifiés
    return not mut, f"mutations skills/: {mut or 'aucune'}"

CHECKS = [("P1 existence", p1_existence), ("P2 placeholders", p2_placeholders),
          ("P3 chiffres", p3_chiffres), ("P4 URLs raw", p4_urls),
          ("P5 structure prompts", p5_structure_prompts), ("P6 non-régression skills", p6_non_regression_skills)]

def main():
    out, ok = {}, True
    for name, fn in CHECKS:
        try:
            v, msg = fn()
        except Exception as e:
            v, msg = False, f"erreur: {e}"
        out[name] = {"verdict": "PASS" if v else "FAIL", "detail": msg}
        ok = ok and v
    out["verdict_global"] = "PASS" if ok else "FAIL"
    print(json.dumps(out, ensure_ascii=False, indent=1))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
