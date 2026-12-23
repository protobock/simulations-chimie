# Dissolution d'un sel — reprise

Fichier : `dissolution/index.html` (un seul fichier). Version 1.0.13, en production depuis le 12.12.2026.

## Organisation du code
- Données : `CAT`, `ANI` (formule, charge, rayon *, nom, nombre d'hydratation *, couleur), `SOLT` (solubilité, tables p. 4) ; `salt()` construit formule, nom, étiquettes et stœchiométrie.
- Géométrie à l'échelle : `PM` (unités par pm, O = 140 pm = 11), `RO`, `RH`, `LOH`, `HA` ; écarts agrandis `GI` (ion–eau liée), `OO` (pont H). Monde `W`×`H` = 1000×712, boîte `B2`.
- Modèle 2D `M` : `newModel`, `addCrystal` (réseau `DIMS`, motif `latt()` : (i+j+k) mod n ; un ajout déplace l'eau gênante au lieu de la supprimer, pour garder les indices), `step` (eau libre : Langevin, angle `a` = direction O → milieu des H, ponts H ; le cristal oriente l'eau qui le touche ; ion libre : Langevin lent + poussée hors du cristal ; eau liée : place `k` de la couche `io.sl`, position `shT`, orientation `shO`, mise en place `lk` en 0,4 s puis rigide ; recrutement place par place ; départ des ions : taux `R2` selon `nbCount`, `wNear`, électroneutralité, cap des sels peu solubles).
- Dessin : `analyse` (eau visible, liaisons ion-dipôle entre voisins), `hbonds`, `drawWorld` (H puis O puis ions, traits noirs transparents, `scaleBar`), `header`.
- Loupe 3D : `lTarget` (ion le plus proche du centre, sinon eau), `build3` (atomes `at`, molécules `wl`, liaisons `ln`), `drawLoupe` (projection perspective, orientation `LYAW`/`LPIT` à la souris dans l'encart `LI`, atomes ×`LA`, bâtonnets O–H, repère pointillé de la zone visée, légende, barre 200 pm).
- Vue élève : envoi à chaque image (demande de Pascal), état compact (ions, eau, cristaux complets pour la loupe) ; pointeur `PTR`.
- Écriture à la main : bloc commun en fin de script (`INKZ.sc().k = ''`).

## Contrôles de référence (Playwright, 1280×800)
- Pas d'erreur JS ; NaCℓ : ~9 ions partis en 40 s à ×1, chaque ion libre a ses 6 places occupées ; AgCℓ : 1 Ag⁺ + 1 Cℓ⁻ en solution.
- Loupe sur Na⁺ hydraté : octaèdre, O vers l'ion ; sur Cℓ⁻ : un H vers l'ion.
- Tests : `__M()` modèle, `__step(n)` pas de 1/120 s.

## Historique
- 1.0.16 (23.12.2026, demande de Pascal) : barre du bas marche / pause, Temps, Vitesse (bloc commun `DRL` / `tlTick` / `tlGo`, `docs/contexte.md`), synchronisée avec la carte Commandes ; reculer met en pause, relancer recalcule la suite ; temps = `M.t` − `S.t0`.
- 1.0.15 (23.12.2026, demande de Pascal) : bouton marche / pause commun (`.ri`, `docs/contexte.md`) : vert, triangle clignotant, « En marche » ; orange, deux traits, « Pause » au lieu de « ▶ Démarrer / ⏸ Pause ».
- 1.0.14 (12.12.2026, demande de Pascal) : loupe active, un clic sur la scène hors du cercle visé et hors de la vue 3D désactive la loupe (avant : la zone visée y sautait).
- 1.0.13 (12.12.2026, correction de Pascal, en production le 12.12) : les commandes passent dans une carte « Commandes » (`section.card.cmd`) en tête du volet de gauche (lignes `.cr` : Démarrer/Pause + 1 image ; Vitesse (`.cseg`) ; Loupe (`label.ct`) + Touiller + Cristal ; Recommencer), cachée dans la vue élève. Plus de volet de droite.
- 1.0.12 (12.12.2026, demande de Pascal, prototype de la disposition commune) : options d'affichage en haut sous forme d'interrupteurs (`label.tg` : case cachée + `span` stylé par `:checked+span`, ids inchangés) ; commandes dans un volet de droite `aside.rail` (Animation : Démarrer/Pause, 1 image ; Vitesse ; Outils : Loupe (`label.rt`), Touiller, + Cristal ; Départ : Recommencer), caché dans la vue élève.
- 1.0.11 (11.12.2026, demande de Pascal) : option « Eau bloquée par les ions hydratés » (`oBl`, décochée par défaut) : l'eau libre est repoussée par les ions hydratés (à dSh + 2·RO − 3) et par l'eau liée, au lieu de passer derrière.
- 1.0.10 (11.12.2026, demande de Pascal) : H dessinés en petites boules complètes par-dessus l'O (`RHD` = 5,6, centre à `LOHD` = LOH + RH − RHD : bord extérieur des H inchangé, donc même encombrement) ; le modèle (`hp`, `RH`, `LOH`) ne change pas, seul le dessin (`hpd`) et la loupe utilisent RHD / LOHD.
- 1.0.9 (11.12.2026, demande de Pascal) : une molécule d'eau qui arrive sur une face libre d'un ion du cristal s'y lie définitivement (`w.b` = ion du cristal, `w.cd` = direction de la face, orientée comme dans une couche d'hydratation) ; au départ de l'ion, elle prend la place la plus proche de sa couche. `wNear` compte aussi l'eau liée.
- 1.0.8 (10.12.2026, demande de Pascal) : « ↺ Recommencer » (remet en pause) et « ▶| 1 image » (0,1 s, met en pause) dans la zone des grands boutons, sous Démarrer / Touiller.
- 1.0.7 (10.12.2026, demandes de Pascal) : s'ouvre en pause ; grands boutons « ▶ Démarrer / ⏸ Pause » (`bplay`) et « 🥄 Touiller » (`bstir`, foncé quand actif) dans la carte Sel, qui pilotent les cases cachées `oPa` et `oSt` (synchro élève inchangée).
- 1.0.6 (10.12.2026, demande de Pascal) : les ions hydratés passent « derrière » le cristal (plus de répulsion avec les ions du cristal ; dessin : eau libre, ions hydratés et leur eau, cristal, liaisons ion-dipôle du cristal).
- 1.0.5 (10.12.2026, demandes de Pascal) : « Touiller » (`oSt`, remplace « Agiter ») : écoulement `flow` (fonction de courant à 3 modes qui varient lentement, nulle sur les parois, A = 130) qui transporte directement l'eau libre et les ions hydratés (ajouté à la position, pas à la vitesse : sinon effet centrifuge qui vide le centre) ; le cristal reste en place, départ des ions ×1,6. Défauts : liaisons ion-dipôle et eau libre estompée cochées.
- 1.0.4 (10.12.2026, demandes de Pascal) : monde 1000×712 (tout plus petit à l'écran, plus d'eau) ; ions hydratés poussés plus vite hors du cristal (110 + 70 au départ) ; loupe : molécule d'eau dessinée d'un bloc (H derrière, O, puis H devant en fondu selon la profondeur) pour supprimer les sauts des H en tournant ; température et effet thermique supprimés (eau à 20 °C, `DH` retiré).
- 1.0.3 (10.12.2026, demandes de Pascal) : l'eau libre passe « derrière » les ions hydratés (pas de répulsion avec eux ni avec leur eau liée, dessinée avant eux ; ponts H seulement entre molécules libres) ; option « Eau libre » supprimée ; loupe en modèle compact (`LA` = 1, plus de bâtonnets), liaisons ion-dipôle triées en profondeur avec les atomes, vue centrée et cadrée sur l'ensemble des atomes.
- 1.0.2 (10.12.2026, demandes de Pascal) : vue élève synchro à chaque image (exception à la règle des 25 images/s) ; eau libre attirée vers le cristal (à moins de 160 unités de sa surface, force 70) ; option « Eau libre estompée » (`oWf`, opacité 0,22 sauf eau liée ou au contact du cristal) ; loupe : petite zone visée `LP` (rayon `LR` = 36, à glisser ou cliquer ailleurs) + grand encart 3D 330×330 (`LI`, côté opposé, traits de rappel) sans animation, orienté en glissant dedans (`LYAW`, `LPIT`, envoyés à la vue élève).
- 1.0.1 (10.12.2026, demandes de Pascal) : onglet 3D supprimé ; loupe = vue 3D de la zone visée ; couche d'hydratation rigide et orientée ; ion-dipôle seulement entre voisins ; tailles à l'échelle et barre d'échelle ; ions hydratés qui s'éloignent plus vite du cristal.
- 1.0.0 (10.12.2026) : première version (2D et 3D).
