# Chromatographie sur papier — reprise

Fichier : `chromatographie/index.html` (un seul fichier). Version 1.0.3, sur `dev` (pas en production). Carte sur l'accueil de `dev` : à retirer de l'index si on publie l'accueil avant elle.

## Organisation du code
- Données : `ELU` (Rf par % d'éthanol, `tr` = traînée), `xEt` (fraction de molécules d'éthanol).
- Onglets `TAB` : a (macro + micro), m, u ; monde 440 et 600 × 712 côte à côte.
- Macro : `S` = {ph : prep / run / fin, t, f : front en cm depuis le départ} ; `frontAt` (√t), `paperImg` (absorption des deux colorants point par point : le vert vient de la superposition), `ruler` (distances et Rf), témoins `oTe`.
- Micro `M` : dessinée à l'échelle `ZM` (0,65), monde `ZW` × `ZH`, trois fibres et deux canaux `CH`. `d` = 4 colorants (canal `c`, face `w` ; états A fixé, R départ, D dissous, T fixation) qui partent tous de `Y0` ; `w` = éluant (eau / éthanol, Langevin + contacts), bloc de hauteur `h` qui attend sous la fenêtre et monte avec le front macro (`frontY`, `EPC` unités par cm, avance dessinée `LEAD`) : aucune molécule créée ni supprimée ; les molécules loin sous la fenêtre sont seulement translatées. `E` = trajet de l'éluant. `stepMic` : un colorant se fixe quand son trajet dépasse Rf·E de `dl` (tiré au hasard) et repart quand il est en retard de `dl`.
- Forces de cohésion : groupe `gCo` (`oCo`, sous-réglages `oFp`, `oFe`, curseur `sCo` = visibilité : opacité et épaisseur, `coh`) ; `oTj` = ligne de départ et trajets.
- `links` : H des –OH du papier ou de l'éluant proches d'un groupe chargé.
- Front à 8 cm : la progression micro s'arrête aussi, les molécules bougent encore sur place.
- Vue élève : état complet à 25 images/s, pointeur. Écriture : bloc commun (`INKZ.sc().k = TAB`).

## Contrôles de référence (Playwright, 1280×720 et 1366×768)
- Pas d'erreur JS ; après `__run(75)`, `__mob('j')` / `__mob('b')` à moins de 0,05 des Rf ; 100 % : 0 et 0.
- Tests : `__run(s)`, `__S()`, `__M()`, `__links()`, `__el()` / `__elA()`.

## Historique
- 1.0.3 (23.12.2026, demandes de Pascal) : « forces de cohésion » sans distinction de type ; explication par la compétition entre affinités ; vue micro plus petite, départ commun et trajets ; curseur de visibilité des forces.
- 1.0.2 (23.12.2026, demande de Pascal) : barre du bas marche / pause, Temps, Vitesse (bloc commun `DRL` / `tlTick` / `tlGo`, `docs/contexte.md`), synchronisée avec la carte Commandes ; reculer met en pause, relancer recalcule la suite ; temps = `S.c`, continue après l'arrivée du front.
- 1.0.1 (23.12.2026, demande de Pascal) : bouton marche / pause commun (`.ri`, `docs/contexte.md`) : vert, triangle clignotant, « En marche » ; orange, deux traits, « Pause » au lieu de « ▶ Démarrer / ⏸ Pause ».
- 1.0.0 (23.12.2026) : première version.
