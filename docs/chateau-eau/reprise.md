# Château d'eau — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (9 décembre 2026, version 1.0.13)
Production du 9 décembre 2026 : toutes les simulations sauf la distillation (copie des fichiers sur main, puis main fusionné dans dev).

Version 1.0.13 de `chateau-eau/index.html` en production (9 décembre 2026) (https://simulations.truan.ch/chateau-eau/).

### Fonctions
- 1.0.16 (23.12.2026, demande de Pascal) : barre du bas marche / pause, Temps, Vitesse (bloc commun `DRL` / `tlTick` / `tlGo`, `docs/contexte.md`), synchronisée avec la carte Commandes ; reculer met en pause, relancer recalcule la suite ; une chronologie par onglet, les réglages de la pompe et de la demande reviennent avec l'instant choisi ; interrupteur « Graphique » (`oG`, `#cvg`, `gfx()`), graphique masqué par défaut, aussi en vue élève ; historique gardé jusqu'à 300 h (`S.hist` 3000 points, 260 envoyés à la vue élève).
- 1.0.15 (23.12.2026, demande de Pascal) : bouton marche / pause commun (`.ri`, `docs/contexte.md`) : vert, triangle clignotant, « En marche » ; orange, deux traits, « Pause » ; la case « Pompe en marche » reste.
- 1.0.14 (Pascal, 12.12.2026, disposition commune, voir docs/contexte.md) : carte « Commandes » (`section.card.cmd`) en tête du volet de gauche : Pause, Recommencer, vitesse (1 s = …) ; options du haut en interrupteurs (`label.tg`) ; cases du volet en interrupteurs (`label.tg.tgr`). Ids inchangés.
- 1.0.13 (Pascal : en journée type, les tirets vers les consommateurs changeaient de sens et de vitesse) : la phase des tirets n'est plus `S.ph × facteur(débit)` (qui reculait quand le débit baissait) mais une phase cumulée par flux (`FPH`, clés 'in', 'out', 'ovf', 't0'–'t2'), avancée de débit × 1,6 px/s à chaque image ; vitesse apparente proportionnelle au débit, toujours dans le sens de l'écoulement.
- 1.0.12 (Pascal) : vue élève synchronisée 25 fois par seconde (40 ms ; l'historique du graphique n'est renvoyé que s'il change, clé `elHK`) ; carte « Débits » en grand (pompe en vert, demande en orange, `.elv`, seulement chez l'élève) ; pointeur du maître (`PTR`) : scène en coordonnées du monde, graphique et cartes en fractions de leur boîte, point rouge lumineux `#eptr` chez l'élève (`showPtr`).
- 1.0.11 (Pascal) : retour aux cases à cocher habituelles (comme les autres simulations ; tant pis pour la lenteur dans OpenBoard). Vue élève comme le titrage : bouton « Vue élève ↗ » (`#bel`) → fenêtre `#eleve` (`ELEVE`, classe `.eleve` sur `<html>` : carte Réglages, barre d'options et boutons masqués, rien de cliquable), ouverte en plein écran sur l'autre écran si Chrome / Edge le permet ; « ⛶ Plein écran élève » (`#belp`, délégation du geste) ; « ❄ Figer » (`#belf`). Le maître envoie tout son état toutes les 100 ms (`elState` : onglet, `S` avec l'historique, mode, curseurs, cases, manomètre) ; l'élève ne calcule rien (`elApply`), seule l'animation tourne. Dans la fenêtre élève, un clic passe en plein écran (`#belfs`).
- 1.0.10 : la 1.0.9 n'a pas suffi (Pascal). Cases à cocher : vraie case cachée, aspect donné par `<i class="ck">` et la classe `.on` posée sur le `label` en JS à l'événement `change` (plus de style `:checked`). À confirmer dans OpenBoard.
- 1.0.9 (Pascal : cases à cocher lentes à changer d'aspect dans OpenBoard) : le panneau n'est plus réécrit à chaque image ; `panel` toutes les 200 ms et `setH` n'écrit le HTML que s'il a changé (curseurs : mise à jour immédiate). À confirmer dans OpenBoard.
- 1.0.8 (Pascal) : plus aucun jet d'eau aux robinets (les deux onglets).
- 1.0.7 (Pascal) : onglet Nyon, tuyau montant enterré le long de la pente puis vertical à l'intérieur du réservoir (coudé en haut, filet), comme au château ; sortie verticale sous le réservoir.
- 1.0.6 (Pascal) : demande « Constante » par défaut.
- 1.0.5 (Pascal) : onglet Nyon, un seul dessin du réservoir (plus d'encart) : échelle verticale coupée, 2,3 px/m jusqu'au fond du réservoir (516 m) puis 16 px/m (`EJ`) au-dessus, règle des altitudes coupée ; entrée en haut (filet comme au château), sortie au fond. Couleurs des flux identiques dans les deux onglets : pompe / entrée en vert, distribution / sortie en orange (comme le graphique).
- 1.0.4 (Pascal) : cuve des Crues redessinée : entrée en vert (pompe, en haut, jet `stream`) et sortie en orange (vers la ville, au fond) avec flèches et débits, couleurs du graphique ; conduites de la scène colorées de même (`pipe(…, col)`) ; plus de trop-plein dessiné (texte seulement s'il déborde). Château d'eau inchangé.
- 1.0.3 (Pascal) : arrivée dans le château d'eau remise comme en 1.0.1 (filet en tirets animés) ; `stream` seulement dans la cuve des Crues.
- 1.0.2 (Pascal) : pointillé du niveau fixe (`lineDashOffset` remis à 0 après `pipe`) ; jet d'eau continu avec remous (`stream`) dans les deux cuves ; onglet Nyon : plus de traits de liaison vers la cuve agrandie, arrivée (en haut), départ vers la ville (au fond) et trop-plein dessinés et nommés dans la cuve.
- 1.0.1 (demandes de Pascal) : la pompe prend l'eau d'une station de traitement de l'eau potable (bâche d'eau traitée), plus du lac ; conduite montante, distribution et trop-plein à l'intérieur de la tour. Échelle de temps et cuve inchangées (Pascal utilise l'échelle de temps existante).
- 1.0.1 : onglet « Réservoir en altitude (Nyon) » (`setTab`, `TAB` = 'tour' | 'jura', état séparé par onglet `ST`, classe `.jura` sur `.app`, carte `.jc`). Profil du terrain `JPROF` / `gJ` (altitudes absolues, `Y` avec `YJ0`, `PXJ` = 2,6 px/m), station de filtration de l'Asse (pompe) → réservoir des Crues (fond `ZB` = 516 m, cuve agrandie dans un encart) → robinets `TAPS2` : bord du lac 378 m, vieille ville 402 m, quartier de l'Asse 447 m. Manomètre glissé le long de la conduite (`MXJ`, `probe`), cadran 0–16 bar. Même cuve (≈ 302 m³) que le château d'eau.
- Scène schématique à l'échelle des hauteurs (monde logique 1000 × 520, 11 px par mètre, `PX`, sol `Y0`) : lac et station de pompage, château d'eau (cuve cylindrique Ø 8 m, fond à 30 m, hauteur 6 m : `ZB`, `HT`, `DIAM` ; ≈ 302 m³), trop-plein, conduite de distribution enterrée vers trois robinets (`TAPS`) : maison au village (1 m), immeuble 4ᵉ étage (13 m), maison sur la colline (25 m). Règle des hauteurs à gauche.
- Pompe (station de traitement) à débit constant réglable (curseur, 0–60 m³/h, défaut 25), case « Pompe en marche », case « Arrêt quand le réservoir est plein (flotteur) » : arrêt à `H_OFF` = 5,7 m, redémarrage à `H_ON` = 4,5 m. Sans flotteur, l'excédent part par le trop-plein (débit affiché).
- Demande : « Constante » ou « Journée type » (profil `prof` : nuit faible, pointes vers 7 h, 12 h et 19 h, moyenne 1) ; curseur 0–60 m³/h (défaut 20, moyenne sur 24 h en journée type). Répartition visuelle 40 / 35 / 25 % entre les robinets.
- Bilan (`step`, pas ≤ 0,01 h) : dV = (Q pompe − Q demande)·dt ; réservoir vide → débit distribué limité à la pompe, badges « manque d'eau », manomètre à 0 (conduite qui se vide).
- Pression hydrostatique p = ρ·g·h (ρ = 1000 kg/m³, g = 9,81 N/kg), h = niveau de l'eau dans la cuve − altitude du point ; pertes de charge ignorées (eau au repos). Badges en bar aux robinets, flèches h jusqu'à la ligne du niveau (pointillés). Manomètre à glisser le long de l'axe de la tour (`MZ`, 0 à 36 m), calcul détaillé dans la carte « Pression au manomètre ».
- Graphique sur 24 h glissantes (`drawGraph`) : débits pompe / demande, niveau.
- Vitesse : 1 s = 5 min, 30 min (défaut) ou 2 h ; options Ligne du niveau, Pressions aux robinets, Légendes, Pause.
- Test : `window.__S()` renvoie l'état.

Depuis 1.0.13 (9.12.2026, en production le 9.12) : écriture à la main « ✎ Écrire » comme le titrage (bloc commun et `INKZ` : voir `docs/reprise.md`, Écriture à la main), aussi dans la vue élève.

## Idées / à faire
- Retours de Pascal sur la 1.0.0.
