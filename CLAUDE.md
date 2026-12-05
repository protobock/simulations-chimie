# Consignes pour Claude — Simulations-Chimie

Lire d'abord `docs/reprise.md` (partie commune : état, procédures) et `docs/contexte.md` (choix communs), puis les docs de la simulation concernée : `docs/<dossier>/reprise.md` et `docs/<dossier>/contexte.md`.

Une conversation par simulation (projet claude.ai « Simulations de chimie »). Ne modifier que la simulation de la conversation, sauf demande explicite.

## Interlocuteur
Pascal Truan, enseignant de chimie au Gymnase de Nyon. Répondre en français, de façon concise et précise ; il vérifie les affirmations techniques. Quand il écrit « possible de… », il pose seulement la question : dire si c'est possible et comment, sans le faire.

## Branches
- `main` = version utilisée par les collègues : publiée automatiquement sur https://simulations.truan.ch (GitHub Pages). On n'y committe pas directement.
- `dev` = développement : toutes les modifications s'y font. Aperçu pour Pascal : la page claude.ai de la simulation (voir `docs/<dossier>/reprise.md`), republiée à chaque changement depuis `dev`.
- **Une version à chaque modification d'une simulation** : incrémenter `VERSION` dans son fichier (affichée dans la simulation), committer et pousser sur `dev`, republier sa page claude.ai, puis donner à Pascal le lien figé du commit : `https://raw.githack.com/protobock/simulations-chimie/<sha complet>/<dossier>/index.html` (le lien `/dev/` de githack reste en cache quelques minutes).
- Mise en production seulement quand Pascal le demande (« commit prod ») : fusion `dev` → `main` (fast-forward), puis push.
- Plusieurs conversations peuvent pousser sur `dev` : toujours `git pull --rebase` avant de commencer et avant de pousser.

## Règles du dépôt
- Chaque simulation est **un seul fichier** `<dossier>/index.html` autonome (pas de build, pas de dépendance hors polices Google). Il doit marcher ouvert en local (file://), sur GitHub Pages et dans OpenBoard (voir `docs/reprise.md`, Compatibilité).
- Mettre à jour les docs (communes et/ou de la simulation) et `README.md` **dans le même commit** que le changement quand c'est nécessaire.
- Données chimiques : tables de l'école (*Tables pour examen de chimie*, version 2022) en priorité ; toute valeur hors table est marquée `*` dans son nom et sourcée.
- Mode clair uniquement (demande explicite).
- Après chaque modification : tester dans un navigateur headless (Playwright) — pas d'erreur JS, captures d'écran vérifiées — avant de committer.
- Ne jamais committer de fichiers privés (photos de Pascal, PDF des tables) : le dépôt est public.
