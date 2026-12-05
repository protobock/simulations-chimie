# Contexte et choix

## Public et usage
Élèves de gymnase (Gymnase de Nyon), projeté en classe ou utilisé sur ordinateur/tablette. L'enseignant veut pouvoir montrer l'expérience (montage) et/ou la courbe, faire avancer et reculer le titrage, et cacher ce qui n'a pas encore été « mesuré ».

## Choix et raisons
| Choix | Raison |
|---|---|
| pH calculé par électroneutralité exacte, avec dilution, activités = concentrations, 25 °C, Kw = 1,0·10⁻¹⁴ | Juste pour mono/poly-acides, mélanges, acides et bases faibles ou forts, sans cas particuliers. |
| Acides forts = couple de pKa −20 | Un seul modèle pour tous ; donne aussi les formes (HCℓ / Cℓ⁻) pour les équations. |
| pKa de la table de l'école ; autres valeurs marquées * (Harris) | Cohérence avec ce que les élèves ont à l'examen. Les valeurs * ont été reprises de mémoire : à vérifier. |
| Zones de virage relevées sur le tableau des indicateurs fourni (pas la littérature) | Cohérence avec le document des élèves (ex. phénolphtaléine 8,2–9,8 ; rouge de méthyle 4,7–6,0). |
| Couleurs des indicateurs calculées à partir de leurs spectres d'absorption (1.0.36), plus celles du tableau : bandes asymétriques (σ 55 nm côté bleu, 30 nm côté rouge sauf indication), absorbances additives, XYZ (CIE 1931 2°, D65) → sRGB ; proportions des formes calées sur les zones de virage du tableau (milieu = pKa, zone = 10 %→90 %). Mélanges = somme des absorbances sur tout le spectre. Détail et sources : section « Spectres des indicateurs ». | Demande de Pascal : utiliser les vraies absorbances. Les zones de virage restent celles du tableau. |
| Courbe théorique seulement jusqu'au volume versé | Ne pas dévoiler la suite (demande de Pascal). |
| Équivalences décochées par défaut | Même raison. |
| Volume et pH affichés à largeur fixe | Sinon le curseur se décalait et « clignotait » près des équivalences. |
| Mode clair forcé | Demande explicite. |
| Pas de liste déroulante native, panneau de choix en grille | Les listes déroulantes sont très lentes dans OpenBoard (TBI). |
| Blocs % analytiques, répartis selon les Ka | Montrer ce que dit l'équation (HCℓ = 100 % au départ) tout en respectant la compétition entre acides de pKa proches, qui réagissent simultanément. |
| Export Excel généré sans bibliothèque, d'après le modèle de Pascal | Respecter la règle « un seul fichier, pas de dépendance » ; le classeur a la même présentation que ceux du cours. |
| Un seul fichier HTML | Utilisable tel quel dans Moodle ou hors ligne. |
| Mélanges : réactions ordonnées par pKa croissant (acides) ou décroissant (bases) | Ordre chimique attendu ; les volumes d'équivalence s'additionnent. |
| Pas de précipitation ni de dégazage de CO₂ | Simplification assumée. |
| Bases fortes : les six hydroxydes restent dans les listes (retirés en 1.0.20, rétablis en 1.0.23) ; l'étiquette du graphique donne la forme moléculaire | Demande de Pascal. |
| Flèches des concentrations : pas de 0,01 mol/L (`min=0`, sinon le pas partirait de 0,001) ; une valeur à 0,001 près reste saisissable au clavier | Demande de Pascal (1.0.20). |
| Cases à cocher dessinées en CSS (`appearance:none`) : blanches à bord gris si non cochées, bleues avec coche blanche si cochées | Les cases natives paraissaient noires non cochées (1.0.20). |

## Sources fournies par Pascal
- *Tables pour examen de chimie – version 2022* (PDF, non versionné ici) : pKa p. 5.
- Tableau des indicateurs (`outils/donnees/indicateurs.gif`).

## Spectres des indicateurs (1.0.36)

λmax (nm) et absorbance relative des formes, de la plus acide à la plus basique. Rapports d'absorbance tirés des absorbances spécifiques A 1 %/1 cm des fiches produit (milieu des fourchettes). Valeurs marquées * : estimées faute de source. Absorbance au maximum de la forme la plus forte : 1,5 (0,9 pour la phénolphtaléine, rose pâle comme en titrage) *. Largeurs de bande * (non sourcées), choisies pour des teintes réalistes.

| Indicateur | Formes : λmax (absorbance relative) | Sources |
| --- | --- | --- |
| Violet de méthyle | jaune 420 (0,35*) ; vert 420 (0,35*) + 625 (0,55*) ; violet 590 (1) ; zone du tableau coupée en deux étapes * | [Crystal violet (Wikipedia)](https://en.wikipedia.org/wiki/Crystal_violet) |
| Bleu de thymol | rouge 545 (1) ; jaune 434 (0,38) ; bleu 596 (0,98) | [Merck 108176](https://www.merckmillipore.com/BR/en/product/Thymol-blue,MDA_CHEM-108176), [Thermo Q40102](https://assets.thermofisher.com/TFS-Assets/GC/Specification-Sheets/Q40102.pdf) |
| Rouge congo | bleu-violet 568 (1*) ; rouge 497 (1*, bande large) | [Merck 101340](https://merckmillipore.com/IE/en/product/Congo-red-C.I.-22120,MDA_CHEM-101340), [Molekula](https://molekula.com/specification/24120761.pdf) |
| Méthylorange | rouge 502 (1, bande large) ; jaune-orange 469 (0,73) | [Avantor AnalaR](https://www.avantorsciences.com/be/en/product/25211809/methyl-orange-ci-13025-analar-normapur-acs-reag-ph-eur-indicator) |
| Vert de bromocrésol | jaune 441 (0,48) ; bleu 616 (1) | [Merck 108121](https://merckmillipore.com/DK/en/product/Bromocresol-green,MDA_CHEM-108121) |
| Rouge de méthyle | rouge 524 (1) ; jaune 432 (0,53) | [Sigma 106076](https://www.sigmaaldrich.com/product/mm/106076) |
| Alizarine | jaune 421 (0,37) ; rouge 513 (0,41) ; violet 556 (1) — données de l'alizarine S * | [Merck 106278](https://www.merckmillipore.com/RO/en/product/mm/106278) |
| Bleu de bromothymol | jaune 433 (0,57) ; bleu 616 (1) | [Merck 103026](https://www.merckmillipore.com/INTL/en/product/Bromothymol-blue,MDA_CHEM-103026) |
| Rouge de phénol | jaune 432 (0,53) ; rouge 558 (1) | [Merck 107241](https://merckmillipore.com/BE/en/product/Phenol-red,MDA_CHEM-107241) |
| Phénolphtaléine | incolore ; rose 553 (1) | [Sigma 107233](https://sigmaaldrich.com/MA/en/product/mm/107233) |
| Thymolphtaléine | incolore ; bleu 594 (1) | [Merck 108175](https://merckmillipore.com/BE/en/product/Thymolphthalein,MDA_CHEM-108175) |
| Jaune d'alizarine | jaune 374 (0,8*, bande large) ; rouge 496 (1, bande large) | [Halochromism of alizarin yellow R (ScienceDirect)](https://www.sciencedirect.com/science/article/abs/pii/S2210271X25004530) |
| Carmin d'indigo | bleu 610 (1) ; jaune 451 (0,5*) | [Sigma 104724](https://www.sigmaaldrich.com/DE/en/product/mm/104724), [ResearchGate (pH élevé)](https://www.researchgate.net/figure/UV-vis-measurements-of-indigo-carmine-samples-at-adjusted-pH-levels-over-time-i-Samples_fig3_350860658) |

## Jus de chou rouge (1.0.38, recalé en 1.0.39)

Trois entrées dans la sous-rubrique « Jus de chou rouge » du choix des indicateurs ; les trois cochées = jus réel (affiché « Jus de chou rouge »). Les ~20 anthocyanes du chou rouge sont toutes des dérivés de la cyanidine-3-diglucoside-5-glucoside ; faute de spectres publiés accessibles molécule par molécule, elles sont regroupées en trois familles au comportement spectral distinct (non acylée, monoacylées, diacylées).

- Parts dans le chou frais : non acylée 17 %, monoacylées 35 %, diacylées 48 % (somme des teneurs du [Tableau 1, PMC11203313](https://pmc.ncbi.nlm.nih.gov/articles/PMC11203313/)).
- Formes et λmax de départ (littérature) : flavylium rouge 515–532 nm à pH < 3, base quinoïdale 575–580 nm vers pH 7, anion bleu 590–615 nm (jusqu'à 626–643 nm pour les diacylées) à pH > 7, chalcone jaune en milieu basique ([Ahmadiani et al., Food Chem. 2016, 197, 900](https://www.researchgate.net/publication/309957435_Spectral_and_Colorimetric_Characteristics_of_Metal_Chelates_of_Acylated_Cyanidin_Derivatives) ; [Wolf 1956](https://openurl.ebsco.com/EPDB:gcd:4:6442116/detailv2?crl=c&id=ebsco%3Agcd%3A15790904&link_origin=none&sid=ebsco%3Aplink%3Ascholar) ; [PMC13609543](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609543) ; [Moloney et al.](https://www.semanticscholar.org/paper/Red-cabbage-anthocyanins:-The-influence-of-d-glucose-acylation-by-acids-Moloney-Robbins/54fe02b657f033e1ceb54c430567f89b39fa38cc)).
- 1.0.39 : la version 1.0.38 (paramètres estimés) donnait du bleu jusqu'à pH 9 et le vert seulement vers 11, alors que l'expérience de Pascal (pH-mètre précis, photos de séries de tubes) montre bleu-gris à 7, bleu-vert à 8, vert à 9–10, jaune-vert à 11, jaune à 13. Les zones de passage, les intensités relatives des formes, la largeur de la bande bleue et la position de la chalcone ont été ajustées (moindres carrés dans l'espace CIELAB, poids 0,5 sur la clarté) sur les couleurs de ses tubes pH 3 à 11, ramenées au fond blanc : `outils/chou/ajuste_chou.py`. Écart moyen restant ≈ 13 unités Lab (la photo est plus sombre que le modèle ; l'intensité retenue, 0,92 × part, est un compromis avec la photo de la série pH 1–13). La chalcone commence à apparaître dès pH 6–8 (zone large 6–11), ce qui explique le vert dès pH 9.
- 1.0.40 : passage violet → bleu avancé de 0,8 unité de pH (zones 6,6–7,8 / 6,2–7,4 / 6,0–7,2) : à pH 7 le jus est franchement bleu (constat de Pascal), puis bleu-vert à 8, vert à 9.
- Valeurs dans `SPEC` (formes : rouge → mauve pâle → violet → bleu → jaune). Pas dans le tableau de l'école (*). Exclues des indicateurs proposés au PE.

