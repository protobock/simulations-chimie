# Le tamisage — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (12 décembre 2026, version 1.0.10)
1.0.7 en production le 9 décembre 2026 (copie des fichiers de la simulation sur main).
Créée le 8.12.2026. Version 1.0.2 en production le 8 décembre 2026 (https://simulations.truan.ch/tamisage/). Aperçu : lien raw.githack figé du commit (pas d'artefact claude.ai).

### Fonctions
- 1.0.10 (Pascal : 3D plus réaliste) : inox brossé (`steel` : diffus + reflet, intérieur assombri vers la toile), bande de couleur à mi-hauteur, rebord roulé (`lip`), joints entre tamis, tranche de la paroi à la coupe, toile avec reflet et cerclage, fond en cuvette (dégradé radial), ombres de contact des grains, ombre de la colonne sur le plateau et du socle au sol, panneau avant du socle (minuterie, voyant, bouton), tiges de serrage (`rod3`) et, une fois versé, couvercle ouvert sur la coupe + barre de serrage.
- 1.0.9 (Pascal) : **vue de dessus et pesée des fractions supprimées** (bouton « Peser », `drawTop`, `weave`, `drawPe`, case « Vue de dessus », `S.weighed`). La colonne occupe toute la scène (`CX0` = 310, 3D centrée `V3.cx` = 500, zoom 1,25). Commandes sur 3 colonnes. Les mentions plus bas de la vue de dessus et de la pesée sont historiques.
- 1.0.8 (Pascal, 12.12.2026, disposition commune, voir docs/contexte.md) : carte « Commandes » (`section.card.cmd`) en tête du volet de gauche : ancienne carte Actions (Verser, Agiter, Peser, Vider) ; options du haut en interrupteurs (`label.tg`) ; cases du volet en interrupteurs (`label.tg.tgr`). Ids inchangés.
- 1.0.7 (Pascal) : les grains couvrent le fond de chaque tamis au lieu de former un tas : `layout` (coupe) essaie 8 places sur toute la largeur, `layout3` (3D) 9 places sur tout le disque, et garde la plus basse.
- 1.0.6 (Pascal) : **vue 3D orientable** (case « Vue 3D », cochée par défaut ; décochée = coupe 2D d'avant), dessinée à la main dans le canevas 2D (pas de WebGL ni de bibliothèque) : `prj` (perspective, lacet `V3.a`, inclinaison `V3.b`, zoom `V3.z`), tamis cylindriques `R3` = 118 avec ouverture de 103° tournée vers l'observateur (`wall`, paroi arrière intérieure, parois avant de part et d'autre, tranches, rebord, repère de couleur), toile en grille (`drawMesh3`), fond plein, plateau et socle (`box3`). Tas 3D par tamis : carte des hauteurs sur grille `G3` = 4 (`layout3`, appelée par `layout`), position (`u`,`v`) tirée des graines du grain et de `px` (le tas s'étale à l'agitation) ; grains agrandis `RS` = 1,5, triés par profondeur ; un grain en chute suit sa hauteur dans la coupe rapportée aux tamis 3D (`Y3`), et glisse en douceur vers sa nouvelle position (`U`,`V`). Glisser = tourner, molette ou pincement = zoom, clic sans glisser = choisir le tamis de la vue de dessus (`pick3`). Vue élève : angle de vue, `px`, `ty`, tamis de chaque grain et case 3D envoyés ; l'élève recalcule les tas 3D.
- 1.0.5 (Pascal) : plus de cadre autour du tamis sélectionné ; il est mis en évidence par son intérieur teinté de sa couleur et une flèche ➜ dans son étiquette. Toile de la colonne de nouveau en traits (style 1.0.3).
- 1.0.4 (Pascal : schémas plus réalistes) : tamis en inox vus en coupe (paroi intérieure, rebord en haut, jupe qui s'emboîte, repère de couleur), toile tissée en coupe (fils ronds + fil ondulé), fond en cuvette ; tiges, couvercle et barre de serrage une fois le mélange versé ; plateau vibrant et socle « Tamiseuse » (minuterie, voyant vert pendant l'agitation). Grains par forme (`k` du constituant : `peb` galet lissé, `ang` anguleux, `cub` cristal de sel, `sli` copeau de fer, `pow` poudre), éclairés en haut à gauche, contour foncé de leur couleur (`dk`). Vue de dessus : toile tissée ombrée (`weave`, dessus/dessous alterné), grains avec ombre portée. Bécher en verre qui bascule (bec, graduations, contenu qui baisse). Colonne : `CX0` = 60, `TW` = 380, `YBOT` = 574.
- 1.0.2 (Pascal) : une couleur par tamis (`SCOL` : 4 rouge, 2 orange, 1 vert, 0,5 bleu, 0,25 violet, fond gris) sur les parois, l'étiquette, le cadre de sélection, le titre et le cadre de la vue de dessus, les cases et la pesée. Vue élève : bouton « Vue élève ↗ » (`#bel`) → fenêtre `#eleve` (`ELEVE`, classe `.eleve` : actions, options et boutons masqués, rien de cliquable), synchro 25 fois par seconde (40 ms, `elState` / `elApply`) : la fenêtre élève recrée les mêmes grains (même mélange, mêmes tamis, graine fixe) et ne reçoit que positions, répartition par tamis, état et texte Observation ; pointeur du maître (`PTR`, point rouge `#eptr`) sur la scène ou les cartes ; « ⛶ Plein écran élève » (`#belp`), « ❄ Figer » (`#belf`).
- 1.0.1 (Pascal) : vue de dessus à échelle fixe.
- Mélanges (`MIXES`, panneau de boutons) : constituants avec diamètres `d0`–`d1` (mm, tirage log-uniforme) et masse (g). Grains tirés jusqu'à couvrir `AREA` px² ; masse de chaque grain ∝ d³.
- Tamis 4 / 2 / 1 / 0,5 / 0,25 mm (cases `s<m>`, `SEL`), empilés en colonne posée en bas (`S.trays`, dernier = fond). Cases bloquées une fois le mélange versé (« Vider »).
- Tas de grains : carte des hauteurs par tamis (`layout`), positions cibles `tx`,`ty` ; chute libre puis glissement (`step`).
- « Verser » : grains lâchés en 70 images au-dessus du tamis du haut. « Agiter » : `SHAKE` = 300 images ; la colonne oscille ; ségrégation (petits grains échangés vers le bas) ; un grain passe s'il est plus petit que l'ouverture et proche de la toile, probabilité 0,08·√(1−(d/m)²) par image ; le tas s'étale.
- Vue de dessus (option, clic sur un tamis de la colonne, `S.sel`) : toile à l'échelle, **échelle fixe** `TVK` = 25 px/mm pour tous les tamis (1.0.1, demande de Pascal ; fenêtre de 12 mm), jusqu'à 160 grains à l'échelle, poussière (rayon < 1,2 px) en points de sa couleur, barre d'échelle.
- Pesée (canevas, `drawPe`) : masse et % par fraction, barres empilées par constituant (échelle = plus grande fraction), total.
- Observation (`obsText`) : % de chaque constituant par fraction ; verdict séparés (≥ 99,5 %), presque séparés (≥ 95 %), pas séparés / incomplet + autre méthode (`hint`) ; « agitez encore » si > 1 % de la masse peut encore passer.
- Test : `window.__S()` renvoie l'état.

### Contrôles de référence
Gravier + sable, tamis 4 mm, une agitation : 120 g / 80 g, « séparés ». Fer + soufre, tamis 0,25, deux agitations : « presque séparés ». Sel + sable : « pas séparés ».

Depuis 1.0.3 (9.12.2026, en production le 9.12) : écriture à la main « ✎ Écrire » comme le titrage (bloc commun et `INKZ` : voir `docs/reprise.md`, Écriture à la main), aussi dans la vue élève.

## Idées / à faire
- Retours de Pascal sur la 1.0.0.

