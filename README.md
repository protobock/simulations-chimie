# Simulations de chimie

Simulations interactives pour les cours de chimie du Gymnase de Nyon (niveau gymnase), dans l'esprit de PhET. Chaque simulation est une page HTML autonome : elle s'ouvre dans n'importe quel navigateur, sans installation, et fonctionne hors ligne (seules les polices viennent d'internet).

**En ligne :** https://protobock.github.io/simulations-chimie/

## Simulations

| Dossier | Simulation | État |
|---|---|---|
| [`titrage/`](titrage/) | Titrage acide–base : montage, courbe pH = f(V), indicateurs, répartition des espèces, équations, mélanges | utilisable |

## Utilisation en classe

- **Lien direct** : `https://protobock.github.io/simulations-chimie/titrage/` (à mettre dans Moodle).
- **Hors ligne / Moodle « Fichier »** : télécharger `titrage/index.html` (un seul fichier) et l'ouvrir dans un navigateur.

## Organisation du dépôt

```
index.html                 page d'accueil (liste des simulations)
titrage/index.html         simulation de titrage (un seul fichier : HTML + CSS + JS + données)
outils/                    scripts de préparation des données
  extraire_indicateurs.py  relève couleurs et zones de virage sur le tableau des indicateurs
  donnees/                 image source et résultat JSON
docs/reprise.md            comment reprendre le travail (état, conventions, procédures)
docs/contexte.md           contexte pédagogique, choix faits et leurs raisons
CLAUDE.md                  consignes pour Claude
```

## Données

- pKa : table « Cste d'acidité de quelques couples acide–base à 25 °C » des *Tables pour examen de chimie* (version 2022). Les pKa absents de cette table sont marqués * dans la simulation (valeurs usuelles de la littérature, Harris, *Quantitative Chemical Analysis*) — à vérifier avant usage en évaluation.
- Indicateurs : couleurs et zones de virage relevées pixel par pixel sur `outils/donnees/indicateurs.gif`.
