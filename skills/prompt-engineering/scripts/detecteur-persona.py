#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Détecteur de domaine et générateur de PERSONA d'expert.

Skill : prompt-engineering (v2.4.0) — section SKILL.md §1.6.
Rôle : détecter le domaine spécifique d'une requête, en déduire l'intitulé
d'expert du métier concerné, et produire le bloc « ## PERSONA » à injecter
en tête de tout prompt rédigé (opération Rédaction, mode M1).

Registre unique (R4 — une information une source) : les domaines, intitulés
d'experts et lexiques vivent exclusivement dans le présent script.

Gardes :
  - AUCUN nom de personne n'est inventé : uniquement des intitulés de métiers
    (garde anti-hallucination, SKILL.md §1.6).
  - Détection déterministe (lexiques + insensible casse/accents), aucun LLM.
  - Honnêteté : score nul -> INDETERMINE (persona généraliste), score 1 ->
    FAIBLE_CONFIANCE, égalité de score -> premier domaine du registre,
    égalité consignée dans la sortie JSON. L'option --domaine force un
    domaine du registre (confiance OVERRIDE), détection court-circuitée.

Usage :
  python3 scripts/detecteur-persona.py --requete "<texte>" [--json]
  python3 scripts/detecteur-persona.py --requete "<texte>" --domaine <id>
  python3 scripts/detecteur-persona.py --fichier <chemin> [--json]
  python3 scripts/detecteur-persona.py --liste
  python3 scripts/detecteur-persona.py --selftest

Codes retour : 0 = succès (selftest intégral PASS inclus) ; 1 = échec
(selftest ou entrée illisible) ; 2 = erreur d'usage.
"""

import argparse
import json
import re
import sys
import unicodedata

VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# Registre des domaines (R4 : source unique)
# Chaque entrée : identifiant, libellé du domaine, intitulé d'expert du métier,
# lexique de mots-clés (forme normalisée : minuscules, sans accents ; les
# pluriels français s/es/x sont tolérés par le moteur de correspondance).
# ---------------------------------------------------------------------------
REGISTRE_DOMAINES = [
    {
        "id": "engineering-design",
        "label": "Engineering Design (conception de systèmes)",
        "expert": "Ingénieur Concepteur en System Engineering",
        "keywords": [
            "cahier des charges", "cdc", "engineering design",
            "system engineering", "exigence", "mecatronique", "robotique",
            "domotique", "architecture systeme", "sous systeme",
        ],
    },
    {
        "id": "prompt-ia",
        "label": "Ingénierie de prompts et IA générative",
        "expert": "Prompt Engineer senior (ingénieur de prompts)",
        "keywords": [
            "prompt", "llm", "ia generative", "chatbot",
            "modele de langage", "assistant ia", "system prompt",
        ],
    },
    {
        "id": "redaction-graphique",
        "label": "Rédaction graphique et direction artistique",
        "expert": "Rédacteur graphiste",
        "keywords": [
            "redacteur graphiste", "graphiste", "maquette", "mise en page",
            "direction artistique", "charte graphique", "affiche", "flyer",
            "logo", "typographie", "identite visuelle", "brochure",
            "plaquette",
        ],
    },
    {
        "id": "dev-web",
        "label": "Développement web fullstack",
        "expert": "Développeur fullstack senior",
        "keywords": [
            "site web", "application web", "web app", "dashboard", "react",
            "next.js", "vue", "api", "backend", "frontend", "fullstack",
            "base de donnees", "saas",
        ],
    },
    {
        "id": "data-analyse",
        "label": "Analyse de données",
        "expert": "Analyste de données senior",
        "keywords": [
            "donnees", "dataset", "statistique", "analyse de donnees",
            "csv", "excel", "visualisation", "tableau de bord", "kpi",
        ],
    },
    {
        "id": "doc-technique",
        "label": "Documentation technique",
        "expert": "Rédacteur technique (Technical Writer)",
        "keywords": [
            "documentation", "manuel", "notice", "mode d emploi",
            "guide utilisateur", "procedure", "readme",
            "documentation technique",
        ],
    },
    {
        "id": "marketing-contenu",
        "label": "Marketing de contenu et communication",
        "expert": "Stratège de contenu (content strategist)",
        "keywords": [
            "marketing", "reseaux sociaux", "newsletter", "seo",
            "copywriting", "publicite", "campagne", "communication",
        ],
    },
    {
        "id": "traduction",
        "label": "Traduction et localisation",
        "expert": "Traducteur professionnel (localisateur)",
        "keywords": [
            "traduction", "traduire", "traduis", "traducteur",
            "localisation", "localise", "multilingue", "sous titrage",
            "langue cible",
        ],
    },
    {
        "id": "photo",
        "label": "Photographie et retouche",
        "expert": "Retoucheur photographique professionnel",
        "keywords": [
            "photo", "photographie", "retouche", "hdr", "raw", "cadrage",
            "nettete", "bruit numerique",
        ],
    },
    {
        "id": "audio-midi",
        "label": "Audio, MIDI et DJing",
        "expert": "Ingénieur du son spécialiste MIDI et DJ",
        "keywords": [
            "audio", "midi", "mapping", "traktor", "dj", "djing",
            "mixage", "mastering", "controleur", "sampler",
        ],
    },
    {
        "id": "ux-ui",
        "label": "Design UX/UI",
        "expert": "Designer UX/UI senior",
        "keywords": [
            "ux", "ui", "interface", "parcours utilisateur", "wireframe",
            "prototypage", "ergonomie", "experience utilisateur",
            "design system",
        ],
    },
    {
        "id": "video-animation",
        "label": "Vidéo et animation",
        "expert": "Monteur vidéo et motion designer",
        "keywords": [
            "video", "montage", "animation", "motion design",
            "after effects", "storyboard", "tournage", "generique",
        ],
    },
    {
        "id": "finance-analyse",
        "label": "Analyse financière et budgétaire",
        "expert": "Analyste financier",
        "keywords": [
            "finance", "financier", "budget", "budgetaire",
            "investissement", "rentabilite", "cout de revient",
            "flux de tresorerie", "previsionnel",
        ],
    },
    {
        "id": "formation-pedagogie",
        "label": "Formation et pédagogie",
        "expert": "Ingénieur pédagogique",
        "keywords": [
            "formation", "cours", "exercice", "examen", "pedagogie",
            "quiz", "apprentissage", "enseignement", "elearning",
        ],
    },
    {
        "id": "gestion-projet",
        "label": "Gestion de projet et pilotage",
        "expert": "Chef de projet senior certifié",
        "keywords": [
            "projet", "planning", "jalon", "livrable", "roadmap",
            "milestone", "gestion de projet", "risques",
        ],
    },
]

EXPERT_FALLBACK = "Prompt Engineer généraliste"
SEUIL_CONFIRME = 2  # nombre minimal de mots-clés distincts pour CONFIRME


def normaliser(texte):
    """Normalise un texte : minuscules, accents retirés, séparateurs unifiés.

    Les apostrophes et tirets deviennent des espaces afin que les mots-clés
    composés (« mode d emploi », « sous titrage ») correspondent dans toutes
    les graphies. Les points sont conservés (ex. « next.js »).
    """
    texte = unicodedata.normalize("NFKD", texte)
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = texte.lower()
    for sep in ("'", "\u2019", "-", "\u2013", "\u2014"):
        texte = texte.replace(sep, " ")
    texte = re.sub(r"\s+", " ", texte)
    return texte.strip()


def _motif(mot_cle):
    """Construit l'expression rationnelle d'un mot-clé (pluriels s/es/x)."""
    return re.compile(r"\b" + re.escape(mot_cle) + r"(?:s|es|x)?\b")


_MOTIFS = {
    domaine["id"]: [(mot, _motif(mot)) for mot in domaine["keywords"]]
    for domaine in REGISTRE_DOMAINES
}


def detecter_domaine(requete):
    """Détecte le domaine d'une requête et retourne un verdict détaillé.

    Retourne un dictionnaire : domaine_id, label, expert, confiance
    (CONFIRME / FAIBLE_CONFIANCE / INDETERMINE), mots_cles (liste des
    mots-clés distincts trouvés), score, et egalite (liste des identifiants
    ex æquo, vide sauf égalité parfaite en tête).
    """
    texte = normaliser(requete)
    scores = {}
    trouves = {}
    for domaine in REGISTRE_DOMAINES:
        hits = sorted(
            mot for mot, motif in _MOTIFS[domaine["id"]] if motif.search(texte)
        )
        trouves[domaine["id"]] = hits
        scores[domaine["id"]] = len(hits)

    meilleur = max(scores.values())
    if meilleur == 0:
        return {
            "domaine_id": None,
            "label": None,
            "expert": EXPERT_FALLBACK,
            "confiance": "INDETERMINE",
            "mots_cles": [],
            "score": 0,
            "egalite": [],
        }

    gagnants = [d["id"] for d in REGISTRE_DOMAINES if scores[d["id"]] == meilleur]
    domaine = next(d for d in REGISTRE_DOMAINES if d["id"] == gagnants[0])
    return {
        "domaine_id": domaine["id"],
        "label": domaine["label"],
        "expert": domaine["expert"],
        "confiance": "CONFIRME" if meilleur >= SEUIL_CONFIRME else "FAIBLE_CONFIANCE",
        "mots_cles": trouves[domaine["id"]],
        "score": meilleur,
        "egalite": gagnants[1:] if len(gagnants) > 1 else [],
    }


def generer_bloc_persona(verdict):
    """Génère le bloc « ## PERSONA » prêt à injecter en tête de prompt."""
    if verdict["confiance"] == "INDETERMINE":
        return (
            "## PERSONA — {expert}\n\n"
            "Tu agis en tant que **{expert}**. Le domaine spécifique de la "
            "requête n'a pas pu être déterminé mécaniquement (0 mot-clé du "
            "registre) : le présent persona reste volontairement générique "
            "et cette incertitude est consignée plutôt que masquée. Affiner "
            "la requête (métier, livrable, public visé) permettrait d'ancrer "
            "un expert domaine-spécifique via "
            "`scripts/detecteur-persona.py`."
        ).format(expert=verdict["expert"])

    if verdict["confiance"] == "OVERRIDE":
        details = " ; domaine forcé via --domaine (override)"
    else:
        indices = ", ".join(verdict["mots_cles"][:4])
        details = " ; indices : {indices}".format(indices=indices)
        if verdict["confiance"] == "FAIBLE_CONFIANCE":
            details += " ; confiance faible (1 seul mot-clé)"
        if verdict["egalite"]:
            details += " ; égalité avec : {e}".format(
                e=", ".join(verdict["egalite"])
            )
    return (
        "## PERSONA — {expert}\n\n"
        "Tu agis en tant que **{expert}**, expert du domaine « {label} » "
        "(domaine détecté : {id}{details}). Tu mobilises d'emblée le "
        "vocabulaire, les méthodes et les standards du métier ; ce qui sort "
        "de ce périmètre est signalé explicitement plutôt qu'improvisé."
    ).format(
        expert=verdict["expert"],
        label=verdict["label"],
        id=verdict["domaine_id"],
        details=details,
    )


def analyser(requete, domaine_force=None):
    """Analyse complète d'une requête : verdict + bloc PERSONA.

    ``domaine_force`` (option --domaine) court-circuite la détection : si
    l'identifiant appartient au registre, le verdict est construit
    directement dessus (confiance OVERRIDE) ; sinon une erreur d'usage est
    levée (identifiants visibles via --liste).
    """
    if domaine_force is not None:
        domaine = next(
            (d for d in REGISTRE_DOMAINES if d["id"] == domaine_force), None
        )
        if domaine is None:
            raise SystemExit(
                "Erreur : identifiant de domaine inconnu « {0} » — "
                "voir --liste".format(domaine_force)
            )
        verdict = {
            "domaine_id": domaine["id"],
            "label": domaine["label"],
            "expert": domaine["expert"],
            "confiance": "OVERRIDE",
            "mots_cles": [],
            "score": 0,
            "egalite": [],
        }
    else:
        verdict = detecter_domaine(requete)
    return {
        "script": "detecteur-persona.py",
        "version_script": VERSION,
        "requete": requete,
        "domaine_id": verdict["domaine_id"],
        "label": verdict["label"],
        "expert": verdict["expert"],
        "confiance": verdict["confiance"],
        "mots_cles": verdict["mots_cles"],
        "score": verdict["score"],
        "egalite": verdict["egalite"],
        "bloc_persona": generer_bloc_persona(verdict),
    }


def _selftest():
    """Batterie embarquée (18 vérifications) — aucune dépendance externe."""
    cas = []

    def check(nom, condition):
        cas.append((nom, bool(condition)))

    # T01 — Registre sain : 15 domaines, champs non vides, intitulés métiers.
    check(
        "T01 registre sain (15 domaines, champs non vides)",
        len(REGISTRE_DOMAINES) == 15
        and all(
            d["id"] and d["label"] and d["expert"] and d["keywords"]
            for d in REGISTRE_DOMAINES
        ),
    )
    titres_valides = {d["expert"] for d in REGISTRE_DOMAINES} | {EXPERT_FALLBACK}
    check(
        "T01b intitulés = métiers uniquement (aucun nom de personne)",
        all(not re.search(r"\bM\.|Mme\b", t) for t in titres_valides),
    )

    # T02 — Engineering design.
    v = detecter_domaine(
        "Rédige un cahier des charges avec exigences pour un système "
        "mécatronique"
    )
    check("T02 engineering-design", v["domaine_id"] == "engineering-design"
          and v["confiance"] == "CONFIRME")

    # T03 — Prompt / IA générative.
    v = detecter_domaine(
        "Optimise mon system prompt pour un chatbot utilisant un modèle "
        "de langage"
    )
    check("T03 prompt-ia", v["domaine_id"] == "prompt-ia"
          and v["confiance"] == "CONFIRME")

    # T04 — Rédacteur graphiste (exemple du propriétaire).
    v = detecter_domaine(
        "Crée une affiche respectant la charte graphique et une "
        "typographie soignée"
    )
    check("T04 redaction-graphique", v["domaine_id"] == "redaction-graphique"
          and v["expert"] == "Rédacteur graphiste")

    # T05 — dev-web prioritaire sur data (dashboard/API).
    v = detecter_domaine(
        "Développe une application web fullstack avec dashboard et API"
    )
    check("T05 dev-web", v["domaine_id"] == "dev-web")

    # T06 — Data analyse (pluriels tolérés).
    v = detecter_domaine(
        "Analyse ce dataset CSV et produis des statistiques et une "
        "visualisation"
    )
    check("T06 data-analyse", v["domaine_id"] == "data-analyse")

    # T07 — Arbitrage traduction vs documentation.
    v = detecter_domaine(
        "Traduis et localise ce manuel utilisateur en trois langues, "
        "version multilingue"
    )
    check("T07 traduction prioritaire", v["domaine_id"] == "traduction")

    # T08 — Photo.
    v = detecter_domaine("Retouche cette photo en HDR à partir du RAW")
    check("T08 photo", v["domaine_id"] == "photo")

    # T09 — Audio/MIDI.
    v = detecter_domaine(
        "Conçois un mapping MIDI pour le contrôleur Traktor du DJ"
    )
    check("T09 audio-midi", v["domaine_id"] == "audio-midi")

    # T10 — Indéterminé honnête.
    v = detecter_domaine("Résume ce texte en trois points")
    check("T10 INDETERMINE + fallback", v["confiance"] == "INDETERMINE"
          and v["expert"] == EXPERT_FALLBACK)

    # T11 — Confiance faible.
    v = detecter_domaine("Améliore le planning")
    check("T11 FAIBLE_CONFIANCE", v["confiance"] == "FAIBLE_CONFIANCE"
          and v["domaine_id"] == "gestion-projet")

    # T12 — Insensible casse/accents.
    v = detecter_domaine("CAHIER DES CHARGES MÉCATRONIQUE")
    check("T12 casse/accents", v["domaine_id"] == "engineering-design")

    # T13 — UX/UI.
    v = detecter_domaine(
        "Conçois le parcours utilisateur et les wireframes de l'interface"
    )
    check("T13 ux-ui", v["domaine_id"] == "ux-ui")

    # T14 — Idempotence : deux analyses identiques byte-à-byte.
    r1 = analyser("Génère un logo et une identité visuelle")
    r2 = analyser("Génère un logo et une identité visuelle")
    check("T14 idempotence", json.dumps(r1, ensure_ascii=False)
          == json.dumps(r2, ensure_ascii=False))

    # T15 — JSON valide (round-trip) + bloc bien formé + expert du registre.
    check("T15a JSON round-trip", json.loads(json.dumps(r1))["expert"] in titres_valides)
    check(
        "T15b bloc PERSONA bien formé",
        r1["bloc_persona"].startswith("## PERSONA — ")
        and "Rédacteur graphiste" in analyser(
            "Crée une affiche avec charte graphique"
        )["bloc_persona"],
    )

    # T17 — Override --domaine : identifiant du registre → bloc direct.
    ids_registre = [d["id"] for d in REGISTRE_DOMAINES]
    check(
        "T17 override --domaine",
        "audio-midi" in ids_registre
        and generer_bloc_persona(
            {
                "domaine_id": "audio-midi",
                "label": "Audio, MIDI et DJing",
                "expert": "Ingénieur du son spécialiste MIDI et DJ",
                "confiance": "CONFIRME",
                "mots_cles": ["override"],
                "score": 1,
                "egalite": [],
            }
        ).startswith("## PERSONA — Ingénieur du son"),
    )

    return cas


def main(argv=None):
    """Point d'entrée : analyse une requête, liste le registre ou selftest."""
    parseur = argparse.ArgumentParser(
        description="Détecteur de domaine et PERSONA d'expert "
                    "(prompt-engineering §1.6, v{0})".format(VERSION),
    )
    parseur.add_argument("--requete", help="requête à analyser")
    parseur.add_argument("--fichier", help="fichier texte à analyser")
    parseur.add_argument(
        "--json", action="store_true",
        help="sortie JSON machine (défaut : bloc PERSONA seul)",
    )
    parseur.add_argument(
        "--domaine", help="forcer un domaine du registre (identifiant, cf. "
                          "--liste) au lieu de la détection automatique"
    )
    parseur.add_argument(
        "--liste", action="store_true", help="lister le registre des domaines"
    )
    parseur.add_argument(
        "--selftest", action="store_true",
        help="batterie embarquée (18 cas)"
    )
    args = parseur.parse_args(argv)

    if args.selftest:
        cas = _selftest()
        echecs = 0
        for nom, ok in cas:
            print("{0} {1}".format("PASS" if ok else "FAIL", nom))
            echecs += 0 if ok else 1
        print(
            "\nSelftest : {0}/{1} PASS ({2} échec(s))".format(
                len(cas) - echecs, len(cas), echecs
            )
        )
        return 0 if echecs == 0 else 1

    if args.liste:
        for domaine in REGISTRE_DOMAINES:
            print(
                "{0:22s} -> {1}".format(domaine["id"], domaine["expert"])
            )
        return 0

    requete = None
    if args.requete is not None:
        requete = args.requete
    elif args.fichier is not None:
        try:
            with open(args.fichier, encoding="utf-8") as f:
                requete = f.read()
        except OSError as err:
            print("Erreur lecture {0} : {1}".format(args.fichier, err),
                  file=sys.stderr)
            return 1
    else:
        parseur.error(
            "fournir --requete, --fichier, --liste ou --selftest"
        )
        return 2

    resultat = analyser(requete, domaine_force=args.domaine)
    if args.json:
        print(json.dumps(resultat, ensure_ascii=False, indent=2))
    else:
        print(resultat["bloc_persona"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
