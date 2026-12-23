# Extraction solide-liquide — reprise

Fichier : `extraction/index.html` (un seul fichier). Version 1.0.3, sur `dev` (pas en production). Carte sur l'accueil de `dev` : à retirer de l'index si on publie l'accueil avant elle.

## Demande de Pascal (13.12.2026)
Extraction solide-liquide, échelle macroscopique seulement. Choix du solvant (au moins eau et cyclohexane) et des solides (iode, sable, sel, sulfate de cuivre).

## Organisation du code
- Données : `SOL` (solides : masse dans le mélange, nombre et taille des grains dessinés, forme, couleurs), `SV` (solvants), `SOLU` (*solubilités g/L de solvant), `EPS` (*absorbance R/V/B des solutions colorées), `TAUD` (durée de dissolution d'un grain en agitant).
- Récipients `vessel()` : polygone intérieur local (origine au fond), bec `lip`, murs (demi-plans, bord ouvert exclu), volume `V` (mL, `KA` = 200 px²/mL), solutés dissous `ms` (g), solvant `sv`, stratification `strat` (solution plus concentrée au fond sans agitation). B bécher, G éprouvette (50 mL de solvant), F entonnoir + filtre, E erlenmeyer (filtrat), C cristallisoir.
- Liquide : `level()` cherche par dichotomie la hauteur de la surface (horizontale dans le monde) donnant le volume ; `spill()` fait couler ce qui dépasse le bec ; `transfer()` déplace volume et solutés.
- Versements : le bec reste fixe pendant l'inclinaison (`placeLip`) ; bécher → entonnoir avec réglage de l'angle selon le remplissage du filtre, grains qui sortent du bécher en chute libre (`FREE`) vers le filtre ; erlenmeyer → cristallisoir.
- Grains : dynamique par positions (gravité locale, poussée d'Archimède, frottement, contacts en grille), agitation = écoulement oscillant + bruit ; dissolution vers `ms` jusqu'à saturation (×0,1 sans agitation) ; `crystallize()` dépose l'excédent quand le solvant s'évapore.
- Phases `S.ph` : prep → pour → mix → filt → filtre → evap → sec ; « Reprendre le résidu » remet le résidu (séché) dans le bécher pour une nouvelle extraction (`S.ext`), le résultat précédent va dans `S.prod`.
- Volet : Commandes (pause, 1 image, vitesse, verser, agiter, filtrer, évaporer, reprendre, recommencer), mélange et solvant, observations (et interprétation si « Explications »), masses, solubilités. Options en interrupteurs : Étiquettes, Masses (aussi sur la paillasse), Solubilités, Explications.
- Onglet « Gros plan » (`TAB` = 'g', 1.0.1) : fond du bécher à l'échelle semi-micro (≈ 4 mm, 270 px/mm, barre 0,5 mm). Grains `ZG` (`zLayout` : 1 ou 2 grains par solide, formes propres), taille × ∛(masse restante dans le bécher / masse au versement, `ZR`). Grille de concentration `ZF` (10 px) par soluté : cellules des grains = saturation, transport semi-lagrangien (agitation + descente de la solution dense), diffusion, haut = concentration du bécher, rapprochement vers celle-ci (rapide en agitant). Rendu : couleur de la solution + stries (gradient d'indice) ; option « Concentration (fausses couleurs) » (`oC`) : excès de concentration par rapport au bécher. Calcul seulement quand l'onglet est affiché ; champ envoyé à la vue élève en octets base64.
- Monde 1200×720, haut (`VY` = 100) masqué sauf bécher très incliné, scène calée en bas.
- Vue élève : état complet envoyé à 25 images/s, pointeur. Écriture à la main : bloc commun (`INKZ.sc().k = TAB`).

## Contrôles de référence (Playwright, 1366×768)
- Pas d'erreur JS. Iode + sable + sel, cyclohexane : 0,50 g d'iode dans le filtrat (violet), sable + sel sur le filtre, cristaux d'iode après évaporation.
- Les 4 solides, eau : 5 g de sel, 2 g de sulfate de cuivre et 0,0145 g d'iode dissous ; résidu iode + sable.
- Tests : `__run(s)` avance de s secondes, `__act('pour'|'stir'|'filt'|'evap'|'res')`, `__V()`, `__P()`, `__el()` / `__elA()` (état élève).

## Historique
- 1.0.3 (23.12.2026, demande de Pascal) : barre du bas marche / pause, Temps, Vitesse (bloc commun `DRL` / `tlTick` / `tlGo`, `docs/contexte.md`), synchronisée avec la carte Commandes ; reculer met en pause, relancer recalcule la suite ; temps = `S.T`, les actions (verser, filtrer…) reviennent aussi.
- 1.0.2 (23.12.2026, demande de Pascal) : bouton marche / pause commun (`.ri`, `docs/contexte.md`) : vert, triangle clignotant, « En marche » ; orange, deux traits, « Pause » au lieu de « ⏸ Pause / ▶ Reprendre ».
- 1.0.1 (13.12.2026, demande de Pascal) : onglet « Gros plan » (échelle semi-micro) de la dissolution.
- 1.0.0 (13.12.2026) : première version.
