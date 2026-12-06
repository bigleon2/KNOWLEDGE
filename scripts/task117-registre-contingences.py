#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
"""

# -*- coding: utf-8 -*-
"""Task 117 — Réapplication post-S3 : 2 FAILs finaux de l'arbitre P2-P8 (B1 verrouillé).

  1. Registre RETRAITS_SANCTIONNES (scripts/task21-f2-rebuild-archive.py) :
     inscription du retrait du PM GEN-PLAN v3.49.0 (cascade KO-L004 session P2-P8,
     précédent canonique des cascades v3.33.1/v3.34.0/v3.35.0/v3.40.0/v3.42.0/v3.47.0).
  2. Contingences P5 (references/grille-token.md) : reprise de session (garde rc=0)
     300-800 #token et réinstallation dirigée ≈ 50 000 #token (v3.50.0).

Idempotent ×2. Codes retour : 0 OK · 2 ABANDON verrouillé.
"""
import sys
from pathlib import Path

BASE = Path("/home/z/my-project")
abandons = []


def substituer(fichier: Path, ancien: str, nouveau: str, attendu: int, etiquette: str):
    t = fichier.read_text(encoding="utf-8")
    n = t.count(ancien)
    if n == attendu:
        fichier.write_text(t.replace(ancien, nouveau), encoding="utf-8")
        print(f"écrit  {etiquette}")
    elif n == 0 and nouveau in t:
        print(f"jà à jour — {etiquette} (idempotence)")
    else:
        abandons.append(f"{etiquette} : {n} occurrence(s), attendu {attendu}")


F_REGISTRE = BASE / "scripts/task21-f2-rebuild-archive.py"
F_GRILLE = BASE / "skills/gen-plan/references/grille-token.md"

# 1 — registre : retrait v3.49.0 (ancré sur l'entrée v3.47.0 la plus récente)
reg = F_REGISTRE.read_text(encoding="utf-8")
if 'RETRAITS_SANCTIONNES' in reg and '"PROMPT-MAITRE-GEN-PLAN-v3.49.0.md",' not in reg:
    bloc = '''    # Cascade P2-P8 (session web-543e5547, 2026-12-05) : PM GEN-PLAN v3.49.0 DÉPLACÉ
    # vers skills/@historique/prompts-maitres/gen-plan/ (R4 byte-identité, SHA
    # 51a07820fa0aa23e7fb0aba5b27299f76acaa5b3b3f00515bc0850a93c45d28f) au profit de
    # PROMPT-MAITRE-GEN-PLAN-v3.50.0.md (généré mécaniquement, invariant §11 1 841 L).
    "PROMPT-MAITRE-GEN-PLAN-v3.49.0.md",
'''
    ancres = ['    "PROMPT-MAITRE-GEN-PLAN-v3.47.0.md",', 'RETRAITS_SANCTIONNES = {']
    if all(reg.count(a) == 1 for a in ancres):
        reg = reg.replace('    "PROMPT-MAITRE-GEN-PLAN-v3.47.0.md",',
                          '    "PROMPT-MAITRE-GEN-PLAN-v3.47.0.md",\n' + bloc, 1)
        F_REGISTRE.write_text(reg, encoding="utf-8")
        print("écrit  registre RETRAITS_SANCTIONNES : retrait v3.49.0 inscrit")
    else:
        abandons.append("registre : ancre v3.47.0 non unique")
elif '"PROMPT-MAITRE-GEN-PLAN-v3.49.0.md",' in reg:
    print("jà à jour — registre (idempotence)")
else:
    abandons.append("registre : RETRAITS_SANCTIONNES introuvable")

# 2 — contingences grille : ancrage sur la contingence récupération externe (v3.28.2)
bloc_grille = ("- **Contingence reprise de session (garde rc=0) : 300-800 #token** (v3.50.0 — P5, "
               "validation propriétaire P2-P8) : une reprise de session se borne à la garde É1-INSTALL "
               "(`ensure-installed.py --check`, rc=0 → no-op ; jamais de réinstallation planifiée sans "
               "verdict rc≠0, P8) ; **contingence réinstallation dirigée : ≈ 50 000 #token** (v3.50.0 — P5) : "
               "réservée au cas prouvé rc≠0 (écosystème ABSENT/ENDOMMAGÉ), ×3-4 de la reprise — le coût "
               "est visible à E4 (preuve : analyse optimisation session 2026-12-05, ~52 000 réels vs 12 200 estimés)")
substituer(F_GRILLE, "- **Contingence réinstallation dirigée : ≈ 50 000 #token**",
           bloc_grille[:len("- **Contingence réinstallation dirigée : ≈ 50 000 #token**")], 0, "grille (déjà à jour)")
# première écriture : insertion après la contingence v3.28.2
g = F_GRILLE.read_text(encoding="utf-8")
if "Reprise de session (garde rc=0)" not in g:
    anc = "- **Contingence récupération externe bloquée ×3-4** (v3.28.2"
    if g.count(anc) == 1:
        idx = g.index(anc)
        fin_ligne = g.index("\n", idx) + 1
        g = g[:fin_ligne] + bloc_grille + "\n" + g[fin_ligne:]
        F_GRILLE.write_text(g, encoding="utf-8")
        print("écrit  grille contingences P5")
    else:
        abandons.append("grille : ancre v3.28.2 non unique")
else:
    print("jà à jour — grille (idempotence)")

if abandons:
    for a in abandons:
        print("ABANDON :", a)
    sys.exit(2)
print("VERDICT : 2 FAILs finaux corrigés")
