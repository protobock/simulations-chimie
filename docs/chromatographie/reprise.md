# Chromatographie sur papier — reprise

Fichier : `chromatographie/index.html` (un seul fichier). Version 1.0.5, sur `dev` (pas en production). Carte sur l'accueil de `dev` : à retirer de l'index si on publie l'accueil avant elle.

## Organisation du code
- Données : `FAM` (éluants e / p / s : Rf par % d'alcool, `tr` = traînée), `COL` (colorants j / b / r : couleurs, absorption), `STY` (stylos : colorants `k`, quantité `q`) ; choix courant `FI`, `EI`, `PI` ; `elu()`, `sty()`, `kin()`, `byRf()` ; `okF` : Rf connus pour tous les colorants du stylo ; `xAl` (fraction de molécules d'alcool) ; `affi(Rf)` : phrase de comparaison des affinités.
- Onglets `TAB` : a (macro + micro), m, u ; monde 440 et 600 × 712 côte à côte.
- Macro : `S` = {ph : prep / run / fin, t, f : front en cm depuis le départ} ; `frontAt` (√t), `paperImg` (absorption des deux colorants point par point : le vert vient de la superposition), `ruler` (distances et Rf), témoins `oTe`.
- Micro `M` : dessinée à l'échelle `ZM` (0,65), monde `ZW` × `ZH`, deux fibres et un canal `CH[0]`. `d` = un colorant de chaque sorte (face `w` ; états P posé, A fixé, R départ, D dissous, T fixation) qui partent tous de `Y0` ; `w` = éluant (`e` : 0 eau, 1 éthanol, 2 propan-1-ol, 4 Na⁺, 5 Cℓ⁻ ; Langevin + contacts), bloc de hauteur `h` qui attend sous la fenêtre et monte avec le front macro (`frontY`, `EPC` unités par cm ; `bosses` / `plaf` : l'éluant monte avec un colorant dissous qui dépasse le front) : aucune molécule créée ni supprimée ; les molécules loin sous la fenêtre sont seulement translatées. `E` = trajet de l'éluant. `stepMic` : un colorant se fixe quand son trajet dépasse Rf·E de `dl` (tiré au hasard) et repart quand il est en retard de `dl`.
- Forces de cohésion : groupe `gCo` (`oCo`, sous-réglages `oFp`, `oFe`, curseur `sCo` = visibilité : opacité et épaisseur, `coh`) ; `oTj` = ligne de départ et trajets.
- `links` : H des –OH du papier ou de l'éluant proches d'un groupe chargé.
- Front à 8 cm : la progression micro s'arrête aussi, les molécules bougent encore sur place.
- Vue élève : état complet à 25 images/s, pointeur. Écriture : bloc commun (`INKZ.sc().k = TAB`).
- Alignement macro / micro : `YO` et `CM` (macro) sont calculés à partir de `YT`, `Y0`, `SPAN`, `ZM` (micro) : ne pas les fixer à la main.

## Contrôles de référence (Playwright, 1280×720 et 1366×768)
- Pas d'erreur JS ; après `__run(75)`, `__mob('j')` / `__mob('b')` à moins de 0,05 des Rf ; 100 % : 0 et 0.
- Tests : `__run(s)`, `__S()`, `__M()`, `__links()`, `__el()` / `__elA()`.

## Historique
- 1.0.5 (23.12.2026, demandes de Pascal) : plus de rond ni de traits de loupe ; vue macro allongée, ligne de départ, front et taches à la même hauteur que dans la vue micro (écart ≤ 5 unités).
- 1.0.4 (23.12.2026, demandes de Pascal) : stylos violet, orange et brun, éluants propan-1-ol + eau et eau salée ; plus de fibre au milieu de la vue micro (une molécule de chaque colorant) ; explication centrée sur les deux affinités, pour l'éluant autant que pour le papier.
- 1.0.3 (23.12.2026, demandes de Pascal) : « forces de cohésion » sans distinction de type ; explication par la compétition entre affinités ; vue micro plus petite, départ commun et trajets ; curseur de visibilité des forces.
- 1.0.2 (23.12.2026, demande de Pascal) : barre du bas marche / pause, Temps, Vitesse (bloc commun `DRL` / `tlTick` / `tlGo`, `docs/contexte.md`), synchronisée avec la carte Commandes ; reculer met en pause, relancer recalcule la suite ; temps = `S.c`, continue après l'arrivée du front.
- 1.0.1 (23.12.2026, demande de Pascal) : bouton marche / pause commun (`.ri`, `docs/contexte.md`) : vert, triangle clignotant, « En marche » ; orange, deux traits, « Pause » au lieu de « ▶ Démarrer / ⏸ Pause ».
- 1.0.0 (23.12.2026) : première version.
