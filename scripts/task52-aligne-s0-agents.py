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
"""Task 52 G5 — alignement chirurgical des en-têtes §0 des agents installés
(faille F3 découverte par le harnais adversaire task52 : 4 fichiers .agent
portaient un bloc §0 générique d'ancienne génération — v1.7.36 / v1.7.17 —
que ni le sweep suite 213 (50 SKILL.md/.agent) ni le bootstrap (scope
sweep-entetes-shared.py = SKILL.md) n'alignaient ; SHARED §9 exige la lecture
du §0 par TOUT skill/agent/script exécuté — divergence d'harmonisation).

Méthode : le bloc §0 GÉNÉRIQUE (4 premières lignes '# §0'/'# Écosystème'/
'# Conventions'/'# Règle Zéro') est remplacé par le bloc canonique v1.7.50
extrait À L'EXÉCUTION d'un .agent aligné de référence (byte-exact) ; les
lignes SPÉCIFIQUES au fichier (Tandem/Enregistrement/Gardes) sont PRÉSERVÉES.
Le propagateur global propagate-context.py n'est PAS utilisé (il réécrit aussi
scripts/ — risque de divergence des golden masters task121/task122 qui
épinglent les verifiers, R2 prudence).

Idempotent ×2 (2e passage : aucun fichier divergent → 0 modification).
"""
import re
import sys
from pathlib import Path

MP = Path(__file__).resolve().parents[1]
SKILLS = MP / "skills"
REFERENCE = "v1.7.50"
RX_HEADER = re.compile(r"Contexte Système \(SHARED (v[\d.]+)\)")


def bloc_canonique() -> list:
    """Extrait le bloc §0 canonique d'un .agent aligné de référence."""
    for p in sorted(SKILLS.rglob("*.agent")):
        lignes = p.read_text(encoding="utf-8").splitlines()
        if any(RX_HEADER.search(l) and REFERENCE in l for l in lignes[:5]):
            i0 = next(i for i, l in enumerate(lignes) if l.startswith("## §0"))
            i1 = max(i for i, l in enumerate(lignes[:i0 + 12])
                     if l.startswith("> "))
            return lignes[i0:i1 + 1]
    raise SystemExit("aucun .agent de référence aligné v1.7.50")


def aligner(chemin: Path, canon: list) -> str:
    lignes = chemin.read_text(encoding="utf-8").splitlines()
    m = RX_HEADER.search(lignes[0]) if lignes else None
    if not m or m.group(1) == REFERENCE:
        return "NO-OP"
    # les 4 lignes génériques de l'ancien format : '# §0 …', '# Écosystème …',
    # '# Conventions …', '# Règle Zéro …' — les lignes spécifiques suivantes
    # (Tandem/Enregistrement/Gardes) sont conservées telles quelles.
    n_gen = 0
    for l in lignes[:6]:
        if l.startswith("# §0") or l.startswith("# Écosystème") \
           or l.startswith("# Conventions") or l.startswith("# Règle Zéro"):
            n_gen += 1
        else:
            break
    if n_gen == 0:
        return "FORMAT NON RECONNU (conservé)"
    nouvelles = canon + lignes[n_gen:]
    chemin.write_text("\n".join(nouvelles) + "\n", encoding="utf-8")
    return f"ALIGNÉ ({m.group(1)} → {REFERENCE})"


def main() -> int:
    canon = bloc_canonique()
    divergents = []
    for p in sorted(SKILLS.rglob("*.agent")):
        m = RX_HEADER.search(p.read_text(encoding="utf-8", errors="replace"))
        if m and m.group(1) != REFERENCE:
            divergents.append(p)
    rapport = {}
    for p in divergents:
        rapport[str(p.relative_to(MP))] = aligner(p, canon)
        print(f"{p.relative_to(MP)} : {rapport[str(p.relative_to(MP))]}")
    if not divergents:
        print("aucun .agent divergent — 0 modification")
    # contre-vérification : plus aucune divergence
    reste = []
    for p in sorted(SKILLS.rglob("*.agent")):
        m = RX_HEADER.search(p.read_text(encoding="utf-8", errors="replace"))
        if m and m.group(1) != REFERENCE:
            reste.append(str(p.relative_to(MP)))
    ok = not reste and len(canon) >= 7
    print(f"\nbloc canonique : {len(canon)} lignes · divergences restantes : {reste or 'aucune'}")
    print(f"VERDICT : {'ALL OK' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
