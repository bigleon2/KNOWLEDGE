# CLONE THÉMATIQUE — Plan Flowith : installation en pendance login (session 2)

> **Clone parent** : mon-ecosysteme-task121-clone-2026-12-06.md (clone n°4 — source canonique multi-thèmes)
> **Périmètre** : session 2 (2026-12-05) — plan d'installation de Flowith dans l'agent Z.ai ; PENDANCE propriétaire toujours ouverte.

## §0 — Garde mono-source

Ce clone couvre UNIQUEMENT le thème « flowith-install ». Toute demande hors périmètre → clone complet (clone parent). Les pendances de ce thème exigent la PRÉSENCE du propriétaire dans le flux navigateur — jamais de relance autonome aveugle.

## Faits clés du thème

- **Objectif** : installer Flowith (https://flowith.io/agent) dans l'agent Z.ai — `npx -y https://edge.flowith.io/cw/canvas-cowork-2.3.3.tgz login --agent 'Z.ai'` ; workarounds validés : shim `/tmp/bin/xdg-open`, lancement détaché `setsid nohup … & disown`.
- **Plan** : `download/plan-actions-flowith-install.md` — 4 groupes/10 tâches, G1 exécuté ; answer key D001-D008 (D001 verified, **D002 failed**, D003-D008 pending).
- **État login** : 4 sessions échouées — login1 (nohup tué par shell), login2 (crash sans navigateur), login3 LOGIN_TIMEOUT (2,5 min sans approbation), login4 LOGIN_TIMEOUT (2e timeout consécutif — **ré-émission 1/1 restante**, max ×2). Logs `/tmp/flowith-login{1..4}.log` NON PERSISTANTS (tmp effacé au recyclage).
- **Verdict honnête** : D002 failed (R2 — statut jamais fantôme) ; la ré-émission exige le propriétaire dans le navigateur pendant la fenêtre de 2,5 min — contingence présence propriétaire consignée au journal-fails (2 entrées ouvertes).
- **Commande de relance (propriétaire prêt)** : détacher une session login fraîche (pattern task117/plan T2.1-T2.1.1), extraire le lien d'autorisation du log, sondage borné KO-L001 2,5 min ; puis `scripts/verifier-login-session.py` (D002) et `scripts/verifier-flowith-auth.py` (D003 — artefacts d'identifiants sous $HOME) ; annonce « prêt à l'emploi » au worklog avec marqueur FLOWITH-READY (D004).

## Livrables persistés (disque)

`download/plan-actions-flowith-install.md`, `scripts/verifier-answer-key-flowith.py`, `scripts/verifier-flowith-auth.py`, `scripts/verifier-login-session.py`, `journal-fails.md` (entrées Flowith).
