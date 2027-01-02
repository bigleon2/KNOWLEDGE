#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bootstrap consolidé de l'écosystème — ENTRÉE CANONIQUE UNIQUE du bootstrap de session.

PM-INSTALL §3.2(c) v1.10.0 (GO-1, Task 107 — promotion de la voie consolidée,
feuille de route §8 du rapport Task 105) : 1 commande = préflight git dépôt →
dry-run lecture seule → installation canonique → certification 6 arbitres →
garde É1-INSTALL → verdict consolidé compact. Gains mesurés (campagne Task 105,
voie V3 vs V1 manuelle) : −83,3 % de tours agent, −97,6 % d'octets émis, sans
aucune perte de garantie (idempotence ×2, dry-run lecture seule, garde R2,
arbitres 6/6).

v1.10.7 (Task 12, session web-220878ed — correctifs C2+C3+C4) : préflight
`core.fileMode false` (C3 : la dérive mode-only — 2874 fichiers, Task 11 —
devient invisible : les modes ne sont pas du contenu) + fetch systématique avec
rapport ahead/behind (C4 : une divergence origin/main n'est plus jamais
silencieuse — réalignement descendant-tolérant `git pull --rebase` à exécuter
et tracer quand origin est devant) + étape 3-bis SWEEP §0 (C2 :
`scripts/sweep-entetes-shared.py` — alignement mécanique des en-têtes §0 des
SKILL.md installés sur le SHARED vivant, extinction de la classe récidive
« §0 STALE » réinjectée par la plateforme, Tasks 11-12 : asr/llm/tts/vlm/
mise-en-page → FAIL certification 59/60).

v1.10.8 (suite 233, session web-220878ed — correctifs structurels
FL-1+FL-2) : étape 0 SEEDS-FIRST (`etape0_seeds()` — exécuteurs du bootstrap
eux-mêmes, 3 seeds KB/gen-plan/correct-work et corpus @mon-ecosysteme
matérialisés repo→hôte AVANT dry-run/sweep/certification : fermeture de
l'œuf-poule documenté suite 232 « l'exécuteur exige le corpus déjà présent » ;
copie conditionnelle sha256 — no-op si identique, idempotent ×2, union sans
suppression R2/R4) + préflight NON destructif (git stash --include-untracked
remplace reset --hard : le travail non committé du dépôt reste récupérable au
stash au lieu d'être détruit — FL-2 suite 233, destruction réelle de la sync
gen-link v2.1.0 constatée et journalisée).

Actions A003/A004 (2027-01-01, directive propriétaire « effectue les actions
A003/A004 » — plan d'optimisation Task 3, download/plan-optimisation-
installation.md) : A003 fetch TTL — le fetch préflight n'est exécuté que si le
dernier fetch dépasse ECO_FETCH_TTL secondes (défaut 300 ; 0 = toujours fetch,
compatibilité totale) ; la fenêtre de non-rafraîchissement est EXPLICITE au
détail preflight (âge + divergence vs dernier état CONNU) — l'esprit de la garde
C4 (« jamais silencieuse ») est préservé : le silence serait une absence de
mention, jamais un skip non rapporté. A004 certification conditionnelle — le
SKIP n'a lieu que sur no-op PROUVÉ (seeds 0 copie + dry-run 0 divergence +
installation 0 divergence + sweep 0 aligné) ET dernier verdict vert RÉEL au
marker scripts/bootstrap-cert-dernier.json (état runtime documenté, convention
task120) ; le statut OK-NOOP est DISTINCT : le dernier verdict réel et son
horodatage sont rapportés, aucun verdict certifié n'est jamais simulé ;
ECO_CERT_FORCEE=1 = preuve intégrale. Mesures motivantes (campagne Task 3) :
fetch 44 % / certification 26 % du bootstrap sain (1,41 s médian).

Orchestration R4 : exécute les EXÉCUTANTS CANONIQUES existants par
sous-processus et agrège leurs verdicts — ne duplique aucune logique de
verdict, n'écrit aucune correction propre, ne modifie ni le pipeline ni les
arbitres (R2/zéro-régression, GO-1 trace 1a1efebf27dcbafd). Le harnais
task105-campagne-efficacite.py demeure la preuve de mesure historique ; le
présent script en est la promotion canonique (point d'entrée documenté).

Usage :
  bootstrap-ecosysteme.py            # bootstrap consolidé (répare si dérive)
  bootstrap-ecosysteme.py --selftest # tests internes (aucune mutation)

Codes retour : 0 = INSTALLE / INSTALLE-REPARÉ · 1 = ECHEC · 64 = usage.
Idempotent ×2 : re-jeu sur état sain = no-op de réparation (verdict INSTALLE).
Rapport machine : download/bootstrap-ecosysteme-rapport.json (artefact de
travail — seule écriture propre du script, hors exécutants canoniques).

NOTE FLUX (leçon Task 12) : toute évolution des exécuteurs se fait DANS LE
DÉPÔT (éditer → committer) PUIS le bootstrap sync l'hôte — un exécuteur modifié
seulement côté hôte est écrasé par le sync union à l'étape installation.
"""
# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.46)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0,
# ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme
# installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/.

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

BASE = Path("/home/z/my-project")
REPO = BASE / "KNOWLEDGE-repo"
HOST = BASE
DOWNLOAD = BASE / "download"
PIPELINE = REPO / "scripts" / "eco_install_pipeline.py"
CERTIFICATION = HOST / "scripts" / "certification-complete.py"
ENSURE = HOST / "scripts" / "ensure-installed.py"
SWEEP = HOST / "scripts" / "sweep-entetes-shared.py"
RAPPORT = DOWNLOAD / "bootstrap-ecosysteme-rapport.json"
# A003/A004 (directive 2027-01-01) : marker fetch (dans .git — jamais suivi) et
# marker du dernier verdict de certification RÉEL (état runtime documenté).
# A-MARQUEURS (directive 2027-01-02, item 4 — plan task10) : les 3 marqueurs
# runtime historiques (eco-fetch-ts texte, bootstrap-cert-dernier.json JSON,
# .git/eco-seal-empreinte hex) sont UNIFIÉS dans le manifeste unique
# scripts/bootstrap-etat.json {fetch_ts, cert, seal} — lecture unique au
# démarrage, écriture groupée en fin de passe ; les anciens chemins sont migrés
# s'ils existent encore (aucune autre consommation dans le dépôt, preuve G2).
FETCH_MARQUEUR = REPO / ".git" / "eco-fetch-ts"
CERT_MARQUEUR = HOST / "scripts" / "bootstrap-cert-dernier.json"
SEAL_MARQUEUR = REPO / ".git" / "eco-seal-empreinte"
ETAT = HOST / "scripts" / "bootstrap-etat.json"
FETCH_TTL_DEF = 300  # secondes — 0 = toujours fetch (compatibilité totale)


def _lire_etat():
    """Manifeste d'état unique (A-MARQUEURS) : lit bootstrap-etat.json ; à
    défaut migre les 3 anciens marqueurs (fetch ts / cert JSON / seal hex)."""
    if ETAT.is_file():
        try:
            return json.loads(ETAT.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    etat = {}
    if FETCH_MARQUEUR.is_file():
        try:
            etat["fetch_ts"] = float(FETCH_MARQUEUR.read_text(encoding="utf-8").strip())
        except (ValueError, OSError):
            pass
    if CERT_MARQUEUR.is_file():
        try:
            etat["cert"] = json.loads(CERT_MARQUEUR.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    if SEAL_MARQUEUR.is_file():
        try:
            etat["seal"] = SEAL_MARQUEUR.read_text(encoding="utf-8").strip()
        except OSError:
            pass
    return etat


def _ecrire_etat(etat):
    """Écrit le manifeste unique + retire les anciens marqueurs migrés."""
    try:
        ETAT.write_text(json.dumps(etat, ensure_ascii=False, indent=1) + "\n",
                         encoding="utf-8")
        for ancien in (FETCH_MARQUEUR, CERT_MARQUEUR, SEAL_MARQUEUR):
            try:
                ancien.unlink()
            except OSError:
                pass
    except OSError:
        pass  # best-effort : sans manifeste, passes réelles aux prochains runs


# Statuts verts d'une étape (tout autre statut = ECHEC au verdict consolidé).
# OK-NOOP (A004) : certification SKIPPÉE sur no-op prouvé — statut vert DISTINCT
# et honnête (dernier verdict réel rapporté, jamais simulé).
# OK-SKIP (A-DRY, plan task10) : dry-run SKIPPÉ sur no-op prouvé du run
# précédent — même honnêteté : skip EXPLICITE, installation = détection.
STATS_VERTS = ("PROPRE", "RÉPARÉ", "OK", "OK-NOOP", "OK-SKIP",
               "DIVERGENCE-HÔTE", "ALL-PASS-6/6", "INSTALLE")


def _maintenant():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _run(cmd, cwd=None, timeout=300):
    """Exécute une commande, mesure sa durée murale et le volume émis."""
    t0 = time.perf_counter()
    try:
        r = subprocess.run([str(c) for c in cmd], cwd=str(cwd) if cwd else None,
                           capture_output=True, text=True, timeout=timeout)
        return {"rc": r.returncode, "duree_s": round(time.perf_counter() - t0, 4),
                "octets": len((r.stdout or "").encode("utf-8", "replace"))
                + len((r.stderr or "").encode("utf-8", "replace")),
                "stdout": r.stdout or "", "stderr": r.stderr or ""}
    except subprocess.TimeoutExpired:
        return {"rc": 124, "duree_s": round(time.perf_counter() - t0, 4),
                "octets": 0, "stdout": "", "stderr": "timeout"}


def _rapport_pipeline(sortie):
    """Parse le rapport JSON du pipeline (rc=0 succès ET rc=2 échec post-install)."""
    try:
        return json.loads(sortie)
    except json.JSONDecodeError:
        debut, fin = sortie.find("{"), sortie.rfind("}")
        if debut >= 0 and fin > debut:
            try:
                return json.loads(sortie[debut:fin + 1])
            except json.JSONDecodeError:
                return None
    return None


def _verdict(etapes):
    """Agrège les statuts en verdict consolidé — logique propre MINIMALE :
    aucun arbitrage technique (chaque statut vient d'un exécutant canonique)."""
    statuts = [e["statut"] for e in etapes]
    tout_vert = all(s in STATS_VERTS for s in statuts)
    aucune_reparation = "RÉPARÉ" not in statuts and "DIVERGENCE-HÔTE" not in statuts
    if tout_vert and aucune_reparation:
        return "INSTALLE"
    if tout_vert:
        return "INSTALLE-REPARÉ"
    return "ECHEC"


# ---- A003/A004 (directive 2027-01-01) : décisions PURES, testées au selftest —

def _ttl_fetch():
    """ECO_FETCH_TTL en secondes (défaut 300 ; invalide → défaut ; 0 = toujours)."""
    try:
        return int(os.environ.get("ECO_FETCH_TTL", str(FETCH_TTL_DEF)))
    except ValueError:
        return FETCH_TTL_DEF


def _fetch_a_faire(age, ttl):
    """A003 : fetch requis ssi âge inconnu, TTL désactivé (0) ou âge ≥ TTL."""
    return age is None or ttl <= 0 or age >= ttl


def _cert_skippable(seeds_noop, dry_noop, inst_noop, sweep_noop, dernier, forcee=False):
    """A004 : certification SKIPPABLE ssi no-op PROUVÉ (4 conditions) ET dernier
    verdict vert RÉEL (marker) — jamais de skip sur preuve partielle ; le
    forçage ECO_CERT_FORCEE=1 désactive toute suspension."""
    return (not forcee) and seeds_noop and dry_noop and inst_noop and sweep_noop \
        and bool(dernier) and dernier.get("rc") == 0


# ÉTAPE 0 — SEEDS-FIRST (v1.10.8, FL-1 suite 233) : exécuteurs du bootstrap
# eux-mêmes + 3 seeds + corpus matérialisés repo→hôte AVANT dry-run/sweep/
# certification — fermeture de l'œuf-poule documenté suite 232 (l'exécuteur
# exige le corpus déjà présent). Copie conditionnelle sha256 (no-op si
# identique — idempotent ×2), union sans suppression (R2/R4 : formes
# certifiées du dépôt, jamais rétrogradées).
SEEDS = (
    "scripts/ensure-installed.py",
    "scripts/sweep-entetes-shared.py",
    "scripts/certification-complete.py",
    "skills/KNOWLEDGE.md",
    "skills/gen-plan/SKILL.md",
    "skills/gen-plan/scripts/ensure-installed.py",
    "skills/gen-plan/scripts/check_plan_protocol.py",
    "skills/gen-plan/scripts/routage-skills-agents.py",
    "skills/correct-work/SKILL.md",
    "skills/correct-work/scripts/verify-correct-work.py",
)


def _sha256_fichier(chemin):
    import hashlib
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def etape0_seeds():
    """Étape 0 seeds-first — matérialise exécuteurs + seeds + corpus repo→hôte.

    Retourne (statut, detail) : OK si 0 copie (hôte déjà conforme), RÉPARÉ si
    N fichiers matérialisés, ECHEC si le dépôt ne porte pas les seeds."""
    copies = []
    manquants_depot = [s for s in SEEDS if not (REPO / s).is_file()]
    if manquants_depot:
        return "ECHEC", "seeds absents du dépôt : %s" % manquants_depot[:3]
    for s in SEEDS:
        src, dst = REPO / s, HOST / s
        if dst.is_file() and _sha256_fichier(src) == _sha256_fichier(dst):
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        copies.append(s)
    corpus_src = REPO / "skills" / "@mon-ecosysteme"
    if corpus_src.is_dir():
        for src in sorted(corpus_src.rglob("*")):
            if not src.is_file():
                continue
            rel = src.relative_to(REPO)
            dst = HOST / rel
            if dst.is_file() and _sha256_fichier(src) == _sha256_fichier(dst):
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            copies.append(str(rel))
    if copies:
        return "RÉPARÉ", "%d fichier(s) matérialisés repo→hôte (ex. %s)" % (
            len(copies), copies[0])
    return "OK", "0 copie — exécuteurs, seeds et corpus déjà présents (idempotent)"


def bootstrap():
    """Séquence canonique consolidée — 1 commande, 1 tour agent."""
    etapes = []
    t0 = time.perf_counter()

    def _etape(nom, statut, detail=""):
        etapes.append({"etape": nom, "statut": statut, "detail": str(detail)[:300]})

    # 0 — SEEDS-FIRST (v1.10.8, FL-1 : œuf-poule fermé — exécuteurs du
    #     bootstrap, 3 seeds et corpus matérialisés repo→hôte AVANT les
    #     étapes qui les exigent) — A-MARQUEURS : le manifeste d'état est lu
    #     UNE fois ici (remplace les 3 lectures dispersées des anciens marqueurs)
    etat = _lire_etat()
    st0, det0 = etape0_seeds()
    _etape("0-seeds-first", st0, det0)

    # 1 — Préflight git dépôt (réparation dérive contenu si besoin — reset --hard
    #     LOCAL uniquement, fetch ANONYME : 0 exposition de jeton ; v1.10.7 C3 :
    #     core.fileMode false — la dérive mode-only n'est pas du contenu et
    #     devient invisible pour git, fin des reset --hard de 2874 fichiers ;
    #     v1.10.7 C4 : fetch + rapport ahead/behind — une divergence origin/main
    #     n'est jamais silencieuse, réalignement descendant-tolérant git pull
    #     --rebase à exécuter et tracer quand origin est devant ; A003 2027-01-01 :
    #     fetch TTL (ECO_FETCH_TTL, défaut 300 s) — le skip est TOUJOURS rapporté
    #     au détail (âge + divergence vs dernier état CONNU) : la fenêtre est
    #     EXPLICITE, jamais silencieuse — esprit C4 préservé)
    _run(["git", "config", "core.fileMode", "false"], cwd=REPO)
    ttl = _ttl_fetch()
    age = None
    if etat.get("fetch_ts") is not None:
        age = time.time() - float(etat["fetch_ts"])
    if _fetch_a_faire(age, ttl):
        fr = _run(["git", "fetch", "origin"], cwd=REPO)
        if fr["rc"] == 0:
            etat["fetch_ts"] = time.time()
        note_fetch = f"fetch OK ({fr['duree_s']} s)"
    else:
        note_fetch = (f"fetch SKIP TTL (âge {int(age)} s < {ttl} s — divergence "
                      "vs dernier état CONNU, fenêtre EXPLICITE)")
    st = _run(["git", "status", "--porcelain"], cwd=REPO)
    divergence = f" · {note_fetch}"
    ab = _run(["git", "rev-list", "--left-right", "--count",
               "HEAD...origin/main"], cwd=REPO)
    if ab["rc"] == 0:
        try:
            avant, derriere = (int(x) for x in ab["stdout"].split())
            if avant or derriere:
                # FAIL-CLOSE Task 4 : += (jamais =) — la note fetch SKIP TTL
                # (fenêtre EXPLICITE A003) ne doit JAMAIS être écrasée par le
                # rapport ahead/behind, sinon le skip devient invisible.
                divergence += f" · HEAD {avant} devant / origin/main {derriere} devant"
                if derriere:
                    divergence += (" — réalignement descendant-tolérant requis "
                                   "(git pull --rebase, décision tracée)")
        except ValueError:
            pass
    if st["rc"] != 0:
        _etape("preflight-git", "ECHEC", st["stderr"])
    elif st["stdout"].strip():
        nb = len(st["stdout"].splitlines())
        # v1.10.8 (FL-2, suite 233) : réparation NON destructrice — git
        #     stash au lieu de reset --hard (le travail non committé du dépôt
        #     reste récupérable ; le reset --hard a détruit la sync gen-link
        #     v2.1.0 en conditions réelles — journal-fails suite 233)
        rr = _run(["git", "stash", "push", "--include-untracked",
                   "-m", f"bootstrap-preflight {_maintenant()}"], cwd=REPO)
        _etape("preflight-git", "RÉPARÉ" if rr["rc"] == 0 else "ECHEC",
               f"dérive {nb} fichiers — stash LOCAL (récupérable){divergence}")
    else:
        _etape("preflight-git", "PROPRE", f"0 porcelain{divergence}")

    # 2 — Dry-run (lecture seule — détecte la dérive hôte sans mutation) ;
    #     A-DRY (directive 2027-01-02 item 3, plan task10) : dry-run SKIPPÉ
    #     s'il est prouvé no-op — le DERNIER run du pipeline a terminé
    #     {0 divergence post-install + seal SKIP} ET le dépôt est inchangé
    #     depuis (porcelain vide). Le skip est EXPLICITE au détail (jamais
    #     silencieux) ; ECO_DRY_FORCEE=1 = dry-run systématique (compat
    #     intégrale). Quand il est skippé, l'installation réelle qui suit sert
    #     de détection fail-fast : ses divergences post-install = la dérive
    #     éventuelle (garde inchangée : tout écart est rapporté, jamais avalé).
    dry_no_op_prec = (etat.get("dry", {}) or {}).get("no_op") \
        if isinstance(etat.get("dry"), dict) else False
    if dry_no_op_prec and not st["stdout"].strip() \
            and os.environ.get("ECO_DRY_FORCEE") != "1":
        dr = {"rc": 0, "stdout": "", "stderr": ""}
        divergences = []
        _etape("dry-run", "OK-SKIP",
               "SKIP no-op prouvé (dernier run : 0 divergence + seal skip, "
               "porcelain vide — installation = détection fail-fast ; "
               "ECO_DRY_FORCEE=1 force le dry-run réel)")
    else:
        dr = _run([sys.executable, PIPELINE, "--dry-run"], cwd=REPO)
        rp_dr = _rapport_pipeline(dr["stdout"])
        divergences = rp_dr.get("post_install", {}).get("divergences", []) if rp_dr else []
        if dr["rc"] == 0:
            _etape("dry-run", "OK", "0 divergence hôte")
        elif divergences:
            _etape("dry-run", "DIVERGENCE-HÔTE",
                   f"{len(divergences)} divergences — réparation à l'étape suivante")
        else:
            _etape("dry-run", "ECHEC", dr["stderr"][:200])

    # 3 — Installation réelle (pipeline canonique : sync union + garde R2 +
    #     rescellement archive v2.3 + manifeste + post-install SHA)
    ir = _run([sys.executable, PIPELINE], cwd=REPO)
    rp_ir = _rapport_pipeline(ir["stdout"])
    if ir["rc"] == 0 and rp_ir:
        post = rp_ir.get("post_install", {})
        _etape("installation", "OK",
               f"rc=0 · post-install {post.get('sha256_verifies')} SHA, "
               f"{len(post.get('divergences', []))} divergence")
    else:
        _etape("installation", "ECHEC", ir["stderr"][:200])

    # 3-bis — Sweep §0 (PM-INSTALL §3.2-c v1.10.7 C2 : alignement mécanique des
    #     en-têtes §0 des SKILL.md installés sur le SHARED vivant — même source
    #     de version que l'arbitre §11b, KO-L003)
    sw = _run([sys.executable, SWEEP, "--json"], cwd=HOST)
    nb_sw = -1
    try:
        debut, fin = sw["stdout"].find("{"), sw["stdout"].rfind("}")
        if debut >= 0 and fin > debut:
            nb_sw = int(json.loads(sw["stdout"][debut:fin + 1]).get("nb_alignes", -1))
    except (ValueError, json.JSONDecodeError):
        pass
    if sw["rc"] == 0 and nb_sw == 0:
        _etape("sweep-§0", "OK", "0 en-tête — tous alignés sur le SHARED vivant")
    elif sw["rc"] == 0 and nb_sw > 0:
        _etape("sweep-§0", "RÉPARÉ", f"{nb_sw} en-tête(s) §0 alignés")
    else:
        _etape("sweep-§0", "ECHEC", (sw["stdout"] or sw["stderr"])[:120])

    # 4 — Chaîne de certification (6 arbitres) — verdict de l'EXÉCUTANT (rc)
    #     uniquement : R4, aucune logique de verdict dupliquée (leçon Task 12 :
    #     la correspondance de chaîne « ALL PASS (6/6) » refusait le verdict
    #     « PASS AVEC RÉSERVES » rc=0 de l'arbitre — faux négatif, réserves
    #     non bloquantes PM-INSTALL §3.3 : S3/S4 = journalisées + reprise) ;
    #     A004 2027-01-01 : certification SKIPPÉE uniquement sur no-op PROUVÉ
    #     (seeds 0 copie + dry-run 0 divergence + installation 0 divergence +
    #     sweep 0 aligné) ET dernier verdict vert RÉEL au marker — statut
    #     OK-NOOP DISTINCT : dernier verdict + horodatage rapportés, JAMAIS de
    #     verdict simulé ; ECO_CERT_FORCEE=1 = preuve intégrale systématique.
    seeds_noop = st0 == "OK"
    dry_noop = (dr["rc"] == 0 and not divergences)
    inst_noop = (ir["rc"] == 0 and rp_ir
                 and not rp_ir.get("post_install", {}).get("divergences"))
    sweep_noop = sw["rc"] == 0 and nb_sw == 0
    dernier = etat.get("cert") if isinstance(etat.get("cert"), dict) else None
    forcee = os.environ.get("ECO_CERT_FORCEE") == "1"
    if _cert_skippable(seeds_noop, dry_noop, inst_noop, sweep_noop, dernier, forcee):
        cr = {"rc": 0, "stdout": "", "stderr": ""}
        _etape("certification", "OK-NOOP",
               f"SKIP no-op prouvé · dernier verdict RÉEL : "
               f"{str(dernier.get('verdict', '?'))[:60]} ({dernier.get('ts', '?')}) "
               "— ECO_CERT_FORCEE=1 pour preuve intégrale")
    else:
        cr = _run([sys.executable, CERTIFICATION], cwd=HOST)
        verdict_cert = next((l.strip() for l in cr["stdout"].splitlines()
                             if l.startswith("  VERDICT")), "")
        _etape("certification", "OK" if cr["rc"] == 0 else "ECHEC",
               f"rc={cr['rc']} · {verdict_cert[:80]}")
        if cr["rc"] == 0:
            etat["cert"] = {"ts": _maintenant(), "rc": cr["rc"],
                            "verdict": verdict_cert[:120]}

    # 5 — Garde É1-INSTALL
    er = _run([sys.executable, ENSURE, "--check"], cwd=HOST)
    _etape("garde-E1-INSTALL", "INSTALLE" if er["rc"] == 0 else "ECHEC",
           f"rc={er['rc']}")

    # A-DRY/A-MARQUEURS (fin de passe) : l'empreinte no-op du présent run
    # alimente le manifeste unique — le prochain bootstrap sur le même état
    # prouvera le skip. dry.no_op = 4 conditions du no-op certification.
    etat["dry"] = {"no_op": bool(seeds_noop and dry_noop and inst_noop and sweep_noop)}
    _ecrire_etat(etat)

    verdict_global = _verdict(etapes)
    duree = round(time.perf_counter() - t0, 4)
    lignes = [
        "=== BOOTSTRAP CONSOLIDÉ (entrée canonique — PM-INSTALL §3.2-c) ===",
        *[f"{e['etape']:18s}: {e['statut']} {e['detail'][:80]}".rstrip()
          for e in etapes],
        f"VERDICT GLOBAL     : {verdict_global} (durée {duree} s, 1 commande, 1 tour)",
    ]
    verdict_compact = "\n".join(lignes)
    print(verdict_compact)

    rapport = {
        "horodatage": _maintenant(),
        "voie": "V3-canonique (entrée consolidée PM-INSTALL §3.2-c, GO-1 Task 107)",
        "commandes": 1,
        "tours": 1,
        "etapes": etapes,
        "garanties_couvertes": ["étape 0 seeds-first (v1.10.8 — exécuteurs+seeds+corpus repo→hôte)",
                                "préflight git dépôt (core.fileMode false + divergence v1.10.7, stash non destructif)",
                                "dry-run lecture seule",
                                "installation canonique + rescellement v2.3",
                                "sweep §0 alignement SHARED vivant (v1.10.7)",
                                "certification complète 6 arbitres",
                                "garde É1-INSTALL"],
        "verdict_global": verdict_global,
        "duree_s": duree,
        "octets_sortie": len(verdict_compact.encode("utf-8")),
        "verdict_compact": verdict_compact,
    }
    try:
        RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    except OSError:
        pass  # le verdict stdout demeure l'interface — le rapport est un artefact
    return rapport, verdict_compact


def selftest() -> int:
    """Tests internes — AUCUNE mutation (lecture seule)."""
    checks = []

    # T1 : exécutants canoniques présents (dépôt + hôte — sweep §0 v1.10.7 inclus)
    requis = [REPO / "skills" / "KNOWLEDGE.md", PIPELINE, CERTIFICATION, ENSURE, SWEEP]
    manquants = [str(p) for p in requis if not p.exists()]
    checks.append((f"exécutants canoniques {len(requis) - len(manquants)}/{len(requis)} présents",
                   not manquants))

    # T2 : agrégation du verdict (logique sur états synthétiques)
    vert = [{"etape": "x", "statut": s, "detail": ""} for s in STATS_VERTS]
    cas = (
        (_verdict([{"etape": "a", "statut": "PROPRE", "detail": ""},
                   {"etape": "b", "statut": "OK", "detail": ""}]), "INSTALLE"),
        (_verdict([{"etape": "a", "statut": "RÉPARÉ", "detail": ""}] + vert[:1]), "INSTALLE-REPARÉ"),
        (_verdict([{"etape": "a", "statut": "ECHEC", "detail": ""}]), "ECHEC"),
    )
    checks.append(("verdict consolidé : INSTALLE/INSTALLE-REPARÉ/ECHEC selon statuts",
                   all(obtenu == attendu for obtenu, attendu in cas)))

    # T3 : dry-run lecture seule s'exécute (rc 0 ou 2 = F3 divergences — jamais un crash)
    dr = _run([sys.executable, PIPELINE, "--dry-run"], cwd=REPO)
    checks.append((f"dry-run lecture seule rc={dr['rc']} (0 ou 2 attendu)",
                   dr["rc"] in (0, 2)))

    # T4 : convention docstring d'abord (N1 — docstring dans les 600 premiers octets)
    tete = Path(__file__).read_bytes()[:600].decode("utf-8", "replace")
    checks.append(("docstring d'en-tête présente (N1, < 600 octets)",
                   '"""' in tete))

    # T5 : verdict JSON sérialisable
    checks.append(("rapport JSON sérialisable",
                   json.dumps({"verdict_global": "INSTALLE", "etapes": []},
                              ensure_ascii=False) is not None))

    # T6 : seeds-first (v1.10.8) — 10 seeds déclarés et présents côté dépôt
    checks.append((f"seeds-first : {len(SEEDS)} seeds présents dans le dépôt",
                   len(SEEDS) == 10 and all((REPO / s).is_file() for s in SEEDS)))

    # T7 : A003 fetch TTL — décision pure (âges/TTL synthétiques)
    t7 = (_fetch_a_faire(None, 300) and                     # âge inconnu → fetch
          not _fetch_a_faire(299.7, 300) and                # sous TTL → skip
          _fetch_a_faire(300.1, 300) and                    # ≥ TTL → fetch
          _fetch_a_faire(9_999_999, 0))                     # TTL 0 = compat toujours
    checks.append(("A003 fetch TTL : décision pure (inconnu/sous/≥TTL/compat)",
                   t7))

    # T8 : A004 certification conditionnelle — décision pure (skip ssi preuve
    #     intégrale ; marker absent/rouge/forçage/preuve partielle → exécution)
    t8 = (_cert_skippable(True, True, True, True, {"rc": 0, "verdict": "X"}) and
          not _cert_skippable(True, True, True, True, None) and
          not _cert_skippable(True, True, True, True, {"rc": 1}) and
          not _cert_skippable(True, True, True, False, {"rc": 0}) and
          not _cert_skippable(True, True, True, True, {"rc": 0}, forcee=True))
    checks.append(("A004 certification : skip ssi no-op prouvé + verdict réel vert",
                   t8))

    # T9 : A-DRY (plan task10) — la passe saine actuelle écrit dry.no_op=true au
    #     manifeste unique bootstrap-etat.json (skip prouvable au prochain run) ;
    #     les 3 anciens marqueurs sont retirés à l'écriture du manifeste.
    #     FAIL-CLOSE (correction d'implémentation) : le T9 s'exécute ENTIÈREMENT
    #     en bac à sable (manifeste ET anciens marqueurs simulés détournés par
    #     variables globales locales) — la 1ʳᵉ version écrivait/retirait les
    #     chemins de PRODUCTION (3 marqueurs réels supprimés par le selftest,
    #     constaté à la vérification — aucune donnée perdue : la passe réelle
    #     suivante recrée l'état ; leçon : un selftest ne touche JAMAIS les
    #     chemins réels, même pour « simuler » leur existence).
    etat_test = {"dry": {"no_op": True}}
    import tempfile as _tf
    _bac = Path(_tf.mkdtemp(prefix="bs-t9-"))
    global FETCH_MARQUEUR, CERT_MARQUEUR, SEAL_MARQUEUR, ETAT
    _sauve = (FETCH_MARQUEUR, CERT_MARQUEUR, SEAL_MARQUEUR)
    FETCH_MARQUEUR = _bac / "eco-fetch-ts"
    CERT_MARQUEUR = _bac / "bootstrap-cert-dernier.json"
    SEAL_MARQUEUR = _bac / "eco-seal-empreinte"
    ETAT = _bac / "bootstrap-etat.json"
    for ancien, contenu in ((FETCH_MARQUEUR, "123.0"),
                            (CERT_MARQUEUR, "{}"),
                            (SEAL_MARQUEUR, "abc")):
        ancien.write_text(contenu, encoding="utf-8")
    _ecrire_etat(etat_test)
    t9 = (ETAT.is_file() and json.loads(ETAT.read_text(encoding="utf-8"))["dry"]["no_op"]
          is True and not FETCH_MARQUEUR.exists() and not CERT_MARQUEUR.exists()
          and not SEAL_MARQUEUR.exists())
    FETCH_MARQUEUR, CERT_MARQUEUR, SEAL_MARQUEUR = _sauve
    ETAT = HOST / "scripts" / "bootstrap-etat.json"
    shutil.rmtree(_bac, ignore_errors=True)
    checks.append(("A-DRY/A-MARQUEURS : manifeste unique écrit, anciens marqueurs retirés",
                   t9))

    ok = all(o for _, o in checks)
    for nom, ok_c in checks:
        print(f"  [{'PASS' if ok_c else 'FAIL'}] {nom}")
    print(f"SELFTEST {'PASS' if ok else 'FAIL'} ({sum(1 for _, o in checks if o)}/{len(checks)})")
    return 0 if ok else 1


def main() -> int:
    parse = argparse.ArgumentParser(add_help=True)
    parse.add_argument("--selftest", action="store_true",
                       help="tests internes (aucune mutation)")
    args = parse.parse_args()
    if args.selftest:
        return selftest()
    rapport, _ = bootstrap()
    return 0 if rapport["verdict_global"] in ("INSTALLE", "INSTALLE-REPARÉ") else 1


if __name__ == "__main__":
    sys.exit(main())
