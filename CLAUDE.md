# Consignes pour Claude — Simulations-Chimie

Lire d'abord `docs/reprise.md` (état et procédures) puis `docs/contexte.md` (choix et raisons).

## Interlocuteur
Pascal Truan, enseignant de chimie au Gymnase de Nyon. Répondre en français, de façon concise et précise ; il vérifie les affirmations techniques. Quand il écrit « possible de… », il pose seulement la question : dire si c'est possible et comment, sans le faire.

## Règles du dépôt
- Chaque simulation est **un seul fichier** `<dossier>/index.html` autonome (pas de build, pas de dépendance hors polices Google). Il doit marcher ouvert en local (file://) et sur GitHub Pages.
- Mettre à jour `docs/reprise.md`, `docs/contexte.md` et `README.md` **dans le même commit** que le changement quand c'est nécessaire.
- Données chimiques : pKa de la table de l'école en priorité ; toute valeur hors table est marquée `*` dans son nom et sourcée.
- Mode clair uniquement (demande explicite).
- Après chaque modification : tester dans un navigateur headless (Playwright) — pas d'erreur JS, captures d'écran vérifiées — avant de committer.
- Si l'artefact claude.ai existe encore (voir `docs/reprise.md`), le republier avec le même fichier.
