# RAPPORT — INTÉGRATION RECOMMANDATION N°2 + PM INSTALL ÉPINGLÉ + GEN-PLAN (STEP) — TASK 31

> **Date** : 2026-11-29 · **Trace directive** : 1a226547e6492c71 · **Skill mobilisé** : gen-plan (exécution de plan)
> **Objet** : « enchaine les deux actions suivantes : intègre la recommandation n°2 (phrase de garde mono-source au §0 du theme-template, optionnelle) ; effectue la directive 1a2261864690fd21 (PM INSTALL épinglé + gen-plan step) ».
> **Sources** : rapport d'analyse prompt négatif `download/analyse-idee-prompt-negatif-clone-chat-20261129.md` §6 (recommandation n°2, trace 1a2263f8002afc81) ; PM-INSTALL §3.2-c (bootstrap consolidé).

---

## VERDICT

**LES DEUX ACTIONS CLÔTURES — clone-chat v2.3.2 (PATCH, garde mono-source §0), batterie 77/77 PASS ×2, T4 70/70 maintenu (R2), intégrité 120/120, cohérence interactions 61/61 PASS STRICT, verify-correct-work 16/16, scan jetons rc=0, PM INSTALL pin 7fee8b22 VERDICT GLOBAL INSTALLE (certification 6/6 ALL PASS), gen-plan (step) G1+G2 exécuté, file d'attente VIDE.**

## 1. Action 1 — Recommandation n°2 : garde mono-source au §0 du theme-template

**Implémentation (v2.3.1 → v2.3.2, PATCH)** : phrase de garde ajoutée au §0 du gabarit `skills/clone-chat/références/theme-template.md`, immédiatement après le paragraphe d'auto-suffisance périmétrique :

> **Garde mono-source (v2.3.2)** : toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage — la présente garde dérive du §0 ci-dessus (auto-suffisance périmétrique), elle n'est jamais une seconde spécification.

Conformité à la recommandation : phrase conforme au libellé recommandé ; **mono-source** garantie par la clause de dérivation (R4 — le §0 demeure l'unique spécification du périmètre) ; **optionnelle** — l'analyse la qualifiait de levier facultatif, intégrée sur directive explicite du propriétaire.

**Cascade C6 (même commit 32478ebe)** :

| Artefact | Changement |
|---|---|
| `skills/clone-chat/références/theme-template.md` ×2 | + phrase de garde §0 (parité SHA hôte/dépôt) |
| `skills/clone-chat/SKILL.md` ×2 | v2.3.2 : frontmatter, description additive, note §1.12 (après §1.12.1), convention §6 |
| `skills/KNOWLEDGE.md` ×2 | Entrée KB `## clone-chat v2.3.2` + calibration Task 31 |
| `scripts/check-ecosysteme-integrity.py` ×2 | Invariant ECO_SKILLS clone-chat → 2.3.2 (KO-L004, même commit) |
| `download/mon-ecosysteme_archive.zip` ×2 | Rescellée (2 piliers divergents : KNOWLEDGE.md + arbitre intégrité), round-trip OK |
| `scripts/task31-reseal-archive.py` ×2 | Nouveau script de rescellement (idempotent) |
| `scripts/task27-tests-clone-chat.py` ×2 | Arbitre recalibré : version attendue 2.3.2, +1 check « garde mono-source présente au §0 du gabarit ×2 » |

## 2. Correctif intercalaire — défaut latent exposé par la certification

**Premier passage bootstrap §3.2-c : ECHEC 5/6** (arbitre 5 `test-coherence-interactions` 59/61). Cause racine : les accolades parasites « {clones} ∪ {index} » du commentaire KO-L004 de l'invariant clone-chat (introduites Task 29, commit abc6b808) cassaient la regex paresseuse `ECO_SKILLS\s*=\s*\{(.*?)\}` du test — 7/58 entrées capturées → checks 2 et 6 FAIL. Défaut latent jamais exposé depuis la Task 29 (aucune certification complète rejouée entre-temps).

**Correctif (commit 7fee8b22)** : accolades neutralisées (« garde union clones ∪ index », sémantique inchangée) ×2 parité ; manifeste régénéré. Re-jeux : intégrité 120/120, cohérence interactions **61/61 PASS STRICT**, batterie 77/77 ×2, verify-correct-work 16/16, scan jetons rc=0.

## 3. Action 2 — Directive 1a2261864690fd21 : PM INSTALL épinglé + gen-plan (step)

**Pin** : **7fee8b22** (= HEAD certifié au moment de l'installation). Le pin 673382bc de la directive d'origine (2026-11-29 matin) est remplacé : installer 673382bc aurait **rétrogradé** clone-chat 2.3.2 → 2.2.0 (violation R2) ; l'esprit « épinglé » (installation reproductible au commit exact) est préservé. La directive avait déjà été exécutée une première fois à la Task 25 (pin 673382bc, certification 6/6) ; la présente re-exécution porte le profil local à l'état certifié courant.

**Second passage bootstrap §3.2-c : VERDICT GLOBAL INSTALLE** — preflight PROPRE (0 porcelain), dry-run 0 divergence, installation 58 SHA 0 divergence, sweep §0 0 en-tête (tous alignés sur le SHARED vivant v1.7.47), **certification 6/6 ALL PASS** (verify-cross 174/174 ×2, verify-correct-work 16/16, intégrité 120/120, cohérence interactions 61/61, tool-routing 6/6), garde É1-INSTALL INSTALLE — 1,69 s, 1 commande, 1 tour.

**gen-plan (step)** :
- **G1 — relecture** : clone canonique 12ᵉ génération (`clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` §4/§5) — attendus vérifiés : HEAD 6453546d ou descendant ✓ (7fee8b22, parité réelle 0/0 ls-remote), suite suivante 182 → suites 183-187 exécutées depuis, bootstrap INSTALLE ✓, batterie PASS intégrale ×2 ✓ ; index thématique v2.3.1 (faits transverses §1.12.1) + fin de discussion (suites 183-186). Contexte restitué : 7 thèmes (6 CLÔTURÉ + git-pendances ACTIF), lignée 12 générations complètes, pendances n°1/n°4/n°5 propriétaire-seul.
- **G2 — continuation** : point d'arrêt = suite 186. **File d'attente VIDE** — toutes directives CLOS : 1a2261864690fd21 (Task 25 + re-exécution présente), 1a2262f6cc5e0b51 (tests, Task 27), 1a2263f8002afc81 (analyse prompt négatif, Task 28), 1a2264508bc0ffdd (recommandation T4, Task 29), 1a226547e6492c71 (présente). Prochaine étape exécutable : aucune en attente ; le cron 553419 poursuit la consignation minimale automatique.

## 4. Preuves mécaniques (re-jeux réels)

- Batterie Task 27 recalibrée : **77/77 PASS ×2** (76 + 1 check garde) ; **T4 70/70 COUVERTURE INTÉGRALE maintenu** — R2 non-régression prouvée (7 clones thématiques + index inchangés byte-à-byte, idempotence ×2 générateurs SHA ×8) ;
- Intégrité dépôt : **120/120 PASS** (manifeste `scripts/ecosysteme-integrity.json` régénéré) ;
- Cohérence interactions : **61/61 PASS STRICT** ; certification consolidée : **6/6 ALL PASS** ;
- verify-correct-work : **16/16 PASS** ; scan jetons : **rc=0, 0 jeton réel** (3 653 fichiers) ;
- Parités hôte/dépôt : SKILL.md, KNOWLEDGE.md, gabarit theme-template, arbitre intégrité, batterie, archive, manifeste — SHA identiques ;
- Dépôt : HEAD = origin/main = **7fee8b22** (commits 32478ebe + 7fee8b22), parité réelle 0/0 confirmée ls-remote + fetch, arbre propre.

## 5. Régularisation jointe

La consignation différée de la Task 30 (correct-work --bloc post-suite 184, verdict PASS 6/6, rapport `download/rapport-cw-task30-projet.md`) est régularisée ce tour (suite 185, commit 32478ebe) — précédent Task 28/29.

## 6. État de la file après ce tour

| Directive / pendance | Statut |
|---|---|
| 1a226547e6492c71 (recommandation n°2 + PM INSTALL + gen-plan step) | **CLOSE** (présent rapport) |
| 1a2261864690fd21, 1a2262f6cc5e0b51, 1a2263f8002afc81, 1a2264508bc0ffdd | TOUTES CLOSES (Tasks 25-29) |
| Recommandations analyse prompt négatif : n°1 (T4) ✓ Task 29 · n°2 (garde) ✓ présente · n°3 (protocole) ✓ permanent | **ÉTEINTES** |
| Pendances n°1 (révocation PATs — CRITIQUE), n°4 (lien partage), n°5 (GIF) | propriétaire-seul |
| Observations : @historique par-skill clone-chat en retard 2.1.0→2.3.2 ; PM corpus clone-chat v2.0.2 en retrait (R2) | propriétaire-seul |
