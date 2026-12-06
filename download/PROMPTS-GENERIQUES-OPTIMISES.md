# Prompts génériques optimisés — démarrage et reprise de session

> Correction des prompts du fichier `GITHUB INSTALL.txt` dans l'objectif d'économiser les tokens.
> Principe directeur : **la garde É1-INSTALL remplace l'ordre d'installation** (gen-plan v3.49.0 contient déjà ce mécanisme — rc=0 → no-op, rc≠0 → réinstallation canonique de fermeture minimale).
> Conventions : le PM INSTALL est désigné par « PM INSTALL /1 » (URL définie une seule fois en /1) ; $FACON = « de façon cohérente, optimisée et fonctionnelle » (alias natif, glossaire §A gen-plan).

---

## /1 — Référence (URLs — à coller en tête de votre fichier de prompts)

```text
@MON-ECOSYSTEME — dépôt bigleon2/KNOWLEDGE (branche main)

- Racine skills (navigation, page arbre) : https://github.com/bigleon2/KNOWLEDGE/tree/main/skills/
- PM INSTALL (fichier, fetch direct raw — réinstallation canonique, à n'utiliser QUE si l'écosystème est absent ou cassé) :
  https://raw.githubusercontent.com/bigleon2/KNOWLEDGE/main/skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md
```

Corrections vs ancien /1 : l'URL du FICHIER est donnée en raw (fetch direct du contenu, pas de page HTML à convertir) ; l'URL de l'ARBRE (navigation seule) reste une page github.com — raw ne sert pas les listings de répertoires ; commit épinglé remplacé par la branche main (le bootstrap réaligne déjà sur main après vérification d'ancêtre — correctif C4 v1.10.7) ; rôle du PM INSTALL qualifié (« seulement si absent ou cassé ») pour décourager son exécution systématique.

## /2 — Garde quotidienne (remplace l'ancien /2 « installe mon écosystème… »)

```text
Garde écosystème : exécute la garde É1-INSTALL (ensure-installed.py --check). rc=0 → écosystème opérationnel : ne réinstalle rien, réponds « écosystème prêt ». rc≠0 → réinstallation canonique via le PM INSTALL (/1), fermeture MINIMALE adaptée au plan, verdict INSTALLE-POUR-PLAN.
```

Corrections : l'ordre « installe mon écosystème personnel en tant que mon écosystème personnel sur mon profil local » (16 800 + 14 600 tokens de lecture + pipeline ≈ 50 000 tokens réels) devient une garde (~200 tokens, < 1 s) ; suppression du qualificatif redondant ; URL blob → définie une fois en /1.

## /3 — Nouveau projet compact (remplace l'ancien /3)

```text
gen-plan (step) : "{
- garde É1-INSTALL (réinstalle via le PM INSTALL /1 seulement si rc≠0 — jamais sinon) ;
- <énoncé des tâches du projet> ;
- mobilise $FACON autant de disciplines d'ingénierie que le routage É5-ROUTAGE l'exige ;
- exécute la chaîne : correct-work(groupe) après chaque groupe, correct-work(projet) en fin.
}"
```

Corrections vs ancien /3 : imbrication à 3 niveaux de blocs cités aplatie à 1 ; double invocation de gen-plan (« prends en compte mon skill gen-plan fraichement installé… ET gen-plan (step) ») réduite à la seule syntaxe déclencheur ; « fraichement installé » supprimé (faux dès la deuxième session) ; installation → garde.

## /4 — Gabarit projet complet (remplace l'ancien /4)

```text
gen-plan (step) : "{
- garde É1-INSTALL (réinstalle via le PM INSTALL /1 seulement si rc≠0 — jamais sinon) ;
- analyse la discussion « <URL de la discussion> » pour générer le projet actuel, qui doit être idempotent au sein ;
- étudie le cahier des charges et conçois ce projet ;
- développe le projet $FACON, livrable $FACON2 ;
- génère une batterie de tests fonctionnels sur les éléments indispensables aux performances du système.
}"
```

Corrections vs ancien /4 : même aplatissement ; « de façon cohérente, optimisée et fonctionnelle » (répété 2 fois, 11 mots) remplacé par les alias natifs $FACON/$FACON2 ; le préambule d'installation et la double mention de gen-plan supprimés ; la chaîne correct-work(groupe)/(projet) est explicite (elle est le comportement du mode step — la nommer évite toute hésitation).

## /5 — Reprise après interruption de quota (remplace l'ancien /5 « install après quota »)

```text
gen-plan (step) : "{
- garde É1-INSTALL (réinstalle via le PM INSTALL /1 seulement si rc≠0 — jamais sinon) ;
- relis le dernier clone (download/*-clone-*.md le plus récent) et la fin de cette discussion, pour comprendre le contexte et les livrables ;
- continue le plan d'actions là où il s'était arrêté (état dérivé du disque : worklog, verdicts, livrables — jamais de mémoire supposée) ;
- correct-work(projet) en fin de chaîne.
}"
```

Corrections vs ancien /5 : le scénario « après quota » n'a BESOIN d'aucune installation (l'écosystème est présent sur le profil ; la garde le vérifie en 1 commande) — l'ordre d'installation intégral est supprimé ; la reprise suit la règle d'or n°7 (mémoire complète : relire clones/sauvegardes avant re-génération) ; imbrication aplatie.

## /R — Réinstallation explicite (cas rare : profil perdu, écosystème cassé)

```text
Réinstalle mon écosystème personnel sur mon profil local via le PM INSTALL (/1), puis exécute la garde É1-INSTALL et rends le verdict final.
```

Usage : uniquement quand vous SAVEZ que le profil a été effacé (nouvel hôte, wipe) — l'ancien /2 reste disponible ici pour ce cas réel.

---

## Récapitulatif des gains (par session de démarrage/reprise)

| Prompt | Ancien coût dominant | Nouveau coût dominant | Gain |
|---|---|---|---|
| /2 garde quotidienne | ≈ 50 000 tokens (PM-INSTALL + PM-SHARED + pipeline + certification) | ≈ 200 tokens (garde rc=0, < 1 s) | **~99,6 %** |
| /3, /4 nouveau projet | idem + plan | garde + plan (le plan est le vrai travail) | installation éliminée |
| /5 reprise après quota | idem + relecture clone | garde + relecture clone | installation éliminée |
| Conversion URL (tous) | 1-3 tours perdus (blob → HTML → raw) | 0 (raw direct) | latence + tokens |
| Sémantique | qualificatifs répétés, 3 niveaux d'imbrication | 1 niveau, alias $FACON natifs | lisibilité + interprétation |

## Règles de style appliquées (réutilisables pour vos futurs prompts)

1. **Garde, jamais installation** — sauf preuve d'absence (rc≠0) ou décision explicite (/R).
2. **URL raw pour les fichiers, arbre pour la navigation** — l'URL du PM INSTALL définie une fois (/1) en raw ; jamais d'URL blob pour un fichier à télécharger.
3. **Un seul niveau d'imbrication** — la syntaxe `gen-plan (step) : "{ … }"` suffit ; jamais de bloc cité dans un bloc cité.
4. **Une seule invocation du déclencheur** — la syntaxe §A remplace toute phrase « prends en compte mon skill gen-plan… ».
5. **Alias natifs** — $FACON/$FACON2 au lieu de répéter les qualificatifs (glossaire §A gen-plan).
6. **Pas de présupposé faux** — supprimer « fraichement installé » et tout état non vérifiable (KO-L003).
