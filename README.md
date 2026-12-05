# Simulations de chimie

Simulations interactives pour les cours de chimie du Gymnase de Nyon (niveau gymnase), dans l'esprit de PhET. Chaque simulation est une page HTML autonome : elle s'ouvre dans n'importe quel navigateur, sans installation, et fonctionne hors ligne (seules les polices viennent d'internet).

**En ligne :** https://simulations.truan.ch/

## Simulations

| Dossier | Simulation | État |
|---|---|---|
| [`titrage-acide-base/`](titrage-acide-base/) | Titrage acide–base : montage, courbe pH = f(V), indicateurs, répartition des espèces, équations, mélanges | utilisable |

## Utilisation en classe

- **Lien direct** : `https://simulations.truan.ch/titrage-acide-base/` (à mettre dans Moodle).
- **Hors ligne / Moodle « Fichier »** : télécharger `titrage-acide-base/index.html` (un seul fichier) et l'ouvrir dans un navigateur.

## Branches

- `main` : version stable, publiée sur le site.
- `dev` : développement en cours ; fusionnée dans `main` quand elle est validée.

## Organisation du dépôt

```
index.html                 page d'accueil (liste des simulations)
titrage-acide-base/index.html  simulation de titrage (un seul fichier : HTML + CSS + JS + données)
titrage/index.html             redirection de l'ancienne adresse vers titrage-acide-base/
outils/                    scripts de préparation des données
  extraire_indicateurs.py  relève couleurs et zones de virage sur le tableau des indicateurs
  extraire_modele_excel.py prépare le modèle Excel de l'export (constante XLT)
  donnees/                 image source, résultat JSON, modèle Excel
docs/reprise.md            comment reprendre le travail (état, conventions, procédures)
docs/contexte.md           contexte pédagogique, choix faits et leurs raisons
CLAUDE.md                  consignes pour Claude
```

## Données

- pKa : table « Cste d'acidité de quelques couples acide–base à 25 °C » des *Tables pour examen de chimie* (version 2022). Les pKa absents de cette table sont marqués * dans la simulation (valeurs usuelles de la littérature, Harris, *Quantitative Chemical Analysis*) — à vérifier avant usage en évaluation.
- Indicateurs : zones de virage relevées sur `outils/donnees/indicateurs.gif` ; couleurs calculées à partir des spectres d'absorption (sources dans `docs/contexte.md`).
