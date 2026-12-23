# Simulations de chimie

Simulations interactives pour les cours de chimie du Gymnase de Nyon (niveau gymnase), dans l'esprit de PhET. Chaque simulation est une page HTML autonome : elle s'ouvre dans n'importe quel navigateur, sans installation, et fonctionne hors ligne (seules les polices viennent d'internet).

**En ligne :** https://simulations.truan.ch/

## Simulations

| Dossier | Simulation | État |
|---|---|---|
| [`titrage-acide-base/`](titrage-acide-base/) | Titrage acide–base : montage, courbe pH = f(V), indicateurs, répartition des espèces, équations, mélanges | utilisable |
| [`dilution/`](dilution/) | Préparation d'une solution diluée : calcul c₁V₁ = c₂V₂, pipette et ballon jaugés, ménisque à la loupe, homogénéisation, contrôle | utilisable |
| [`savon/`](savon/) | Le savon : action lavante (surface, huile, micelles, émulsion, rinçage), eau dure (précipitation avec Ca²⁺/Mg²⁺), bulle de savon (double couche) | utilisable |
| [`chateau-eau/`](chateau-eau/) | Château d'eau : station de traitement et pompe à débit constant, demande réglable (constante ou journée type), niveau du réservoir, pression p = ρ·g·h aux robinets et au manomètre ; onglet réservoir en altitude (exemple de Nyon) | utilisable |
| [`tamisage/`](tamisage/) | Le tamisage : séparation d'un mélange de solides par la taille des grains, colonne de tamis (vue 3D orientable), agitation (gravier + sable, sel + sable, fer + soufre, terre) | utilisable |
| [`centrifugation/`](centrifugation/) | La centrifugation du sang : séparation par la masse volumique, plasma / couche leucocytaire / globules rouges, hématocrite, vitesse et durée, équilibrage du rotor, sérum et caillot | utilisable |
| [`distillation/`](distillation/) | La distillation : distillation simple, colonne de Vigreux, diagramme de distillation et diagramme eau / éthanol avec azéotrope (quatre onglets), courbe T en tête = f(volume distillé), fractions ; sulfate de cuivre (aq), vin, eau + éthanol, cyclohexane + toluène ; diagramme T-composition d'un mélange A / B relié étape par étape au montage | utilisable, en production |
| [`ebullition/`](ebullition/) | L'ébullition de l'eau : formation d'une bulle, du bécher aux molécules (évaporation, condensation, pression de vapeur, rayures du fond), air dissous, palier de température, pression extérieure | utilisable |
| [`dissolution/`](dissolution/) | La dissolution d'un sel : cristal ionique dans l'eau (coupe 2D, loupe 3D), choix du cation et de l'anion, liaisons ion-dipôle, ponts H, ions hydratés, loupe, sels peu solubles | utilisable |
| [`extraction/`](extraction/) | Extraction solide-liquide : mélange de solides (iode, sable, sel, sulfate de cuivre), solvant (eau, cyclohexane, éthanol), agitation, filtration, évaporation, extractions successives ; gros plan semi-micro de la dissolution | en développement |
| [`soxhlet/`](soxhlet/) | Extracteur de Soxhlet : arômes et colorants de pelures de citron, solvant (éthanol, cyclohexane), cycles de siphonnage, comparaison avec une macération, évaporation du solvant | utilisable |
| [`chromatographie/`](chromatographie/) | Chromatographie sur papier de stylos vert, violet, orange ou brun : éluants éthanol + eau, propan-1-ol + eau, eau salée, témoins, Rf ; vue micro avec les forces de cohésion papier–colorant et éluant–colorant | en développement |

## Utilisation en classe

- **Lien direct** : `https://simulations.truan.ch/titrage-acide-base/` (à mettre dans Moodle).
- **Hors ligne / Moodle « Fichier »** : bouton « Télécharger » de chaque simulation sur la page d'accueil (un seul fichier HTML) et l'ouvrir dans un navigateur.

## Branches

- `main` : version stable, publiée sur le site.
- `dev` : développement en cours ; fusionnée dans `main` quand elle est validée.

## Organisation du dépôt

```
index.html                     page d'accueil (liste des simulations)
<dossier>/index.html           une simulation (un seul fichier : HTML + CSS + JS + données)
titrage/index.html             redirection de l'ancienne adresse vers titrage-acide-base/
docs/reprise.md, contexte.md   partie commune : procédures, compatibilité, choix communs
docs/<dossier>/                reprise et contexte propres à chaque simulation
outils/<dossier>/              scripts et données de préparation propres à chaque simulation
CLAUDE.md                      consignes pour Claude
```

## Données (titrage acide–base)

- pKa : table « Cste d'acidité de quelques couples acide–base à 25 °C » des *Tables pour examen de chimie* (version 2022). Les pKa absents de cette table sont marqués * dans la simulation (valeurs usuelles de la littérature, Harris, *Quantitative Chemical Analysis*) — à vérifier avant usage en évaluation.
- Indicateurs : zones de virage relevées sur `outils/titrage-acide-base/donnees/indicateurs.gif` ; couleurs calculées à partir des spectres d'absorption (sources dans `docs/titrage-acide-base/contexte.md`).
