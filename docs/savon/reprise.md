# Le savon — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (8 décembre 2026, version 1.0.9)
Production du 9 décembre 2026 : toutes les simulations sauf la distillation (copie des fichiers sur main, puis main fusionné dans dev).

Version 1.0.9 de `savon/index.html` en production (8 décembre 2026) (https://simulations.truan.ch/savon/).

### Fonctions
- 1.0.12 (sur dev, demande de Pascal) : loupe : tête en C=O (O δ−) et C–O⁻ (charge −) ; molécules d'eau qui bougent les unes par rapport aux autres (±3,5 et ±0,16 rad, ponts H recalculés) ; l'ion le plus proche est montré solvaté s'il est plus près du centre que la tête (Na⁺ visible en visant un Na⁺).
- 1.0.11 (demande de Pascal) : loupe réécrite (`drawLoupe`) : plus un grossissement mais un schéma réorganisé (échelle `LS`, rayon `LR` = 180) : tête la plus proche (≤ 110, `LT` évite les sauts) avec C, deux O, liaisons délocalisées (trait + pointillés), δ− sur chaque O, queue vers l'air / l'huile / le cœur de la micelle (région colorée, contexte `ctxT`) ; eau construite en réseau de ponts H (3 molécules par O du carboxylate, O–H···O alignés, δ+ sur les H liés ; puis chaque H libre donne et chaque O reçoit un pont H ; grille de complément) ; sinon ion hydraté (Na⁺, Ca²⁺, Mg²⁺, δ− sur les O de l'eau), eau seule, huile (aucun pont H) ou air. Légende sous la loupe selon le cas.
- 1.0.10 (sur dev, demande de Pascal) : pointeur en vue élève comme le château d'eau (`PTR`, `showPtr`, `#eptr` point rouge) : souris / stylet du maître sur la scène (coordonnées du monde) ou sur une carte visible du volet (position relative) ; caché ailleurs et quand on fige. Fréquence de synchro inchangée.
- 1.0.9 (demande de Pascal) : agitation plus courte (`S.shake` = 60 images) et tache détachée dès 80 % de couverture ; carte de la molécule redessinée plus étroite à taille égale (viewBox 282, « non polaire, donc hydrophobe », « chargée, donc hydrophile », nom « Stéarate de sodium » dans le texte) et colonne de gauche plus étroite (clamp 280–316 px) ; vue élève : tout le volet de gauche visible (Actions non cliquables, `fitSide` réduit le volet par `zoom` s'il dépasse la hauteur).
- 1.0.8 : vue élève, reprise du titrage : bouton « Vue élève ↗ » (`#bel`) → 2e fenêtre `savon/#eleve` (`ELEVE`, classe `.eleve` : Actions, options, boutons masqués, onglet actif affiché seul, scène non cliquable). Synchro par `postMessage` (aussi en file://) : la fenêtre élève ne simule rien et dessine l'état reçu à chaque image (`elState` / `elRx` : positions arrondies, positions lissées de la loupe, onglet, cases, loupe, textes Observation). Fenêtre ouverte sur l'autre écran si possible (`getScreenDetails`), « ⛶ Plein écran élève » (`#belp`, délégation `savonEleveFS`), « ❄ Figer » / « ▶ Dévoiler » (`#belf`, `elFz`) ; chez l'élève, un clic n'importe où passe en plein écran. Fenêtre élève = `EW` (`W` est la largeur du monde).
- 1.0.7 : correction, la queue est vraiment reliée au C sous la loupe (moveTo manquant dans `drawMol`).
- 1.0.6 : Na⁺ tenus entre 34 et 46 px de leur tête et repoussés de toutes les têtes à moins de 30 px (bulle : Na⁺ à plus de 30 px des rangées de têtes), pour ne pas voir Na⁺ et têtes ensemble sous la loupe ; liaisons H plus épaisses et plus longues (`HB` = 5,4) ; sous la loupe la queue part du C du carboxylate.
- 1.0.5 : mouvement calmé sous la loupe : positions lissées (`sm`, `V`, champs `_sx` `_sy` `_sa`) pour molécules et ions, vibrations de l'eau plus lentes et plus faibles, vibration du film de la bulle réduite. Case renommée « Loupe ».
- 1.0.4 : loupe ×7 (`LZ`), aussi dans l'onglet Bulle (`LPB`, `drawFilm(true)`). Eau en couches orientées (`drawWaters`) : 2 molécules par O du carboxylate avec O–H···O alignés (`OH`, `HB`), 6 (8 pour Ca²⁺/Mg²⁺) autour de chaque cation, O vers l'ion ; puis eau libre orientée au hasard.
- 1.0.3 : case « Loupe » (`drawLoupe`) : loupe ×3,6 à glisser (ou clic là où regarder, `LP`) qui redessine la scène grossie (`drawWorld(true)` : tête détaillée C + 2 O, `headO`) et ajoute des molécules d'eau (réseau pseudo-aléatoire `LG`, `hsh`) : un H tourné vers un O du carboxylate (pointillés = attraction), O tourné vers Na⁺ / Ca²⁺ / Mg²⁺, orientation aléatoire ailleurs.
- 1.0.2 : plus de trait au-dessus de l'air (cadre de la scène sans bord supérieur).
- Deux onglets (1.0.1, `setTab`, classe `.bul` sur `.app` ; éléments `.lav` / `.bulc` montrés selon l'onglet) : « Action lavante » et « Bulle de savon ».
- Onglet Bulle (1.0.1, demande de Pascal, `drawBubble`) : bulle irisée qui flotte, loupe sur le film et gros plan (`ZX`, `ZY`, `ZW`, `ZH`) : air extérieur / queues / têtes / film d'eau avec Na⁺ / têtes / queues / air intérieur, molécules qui vibrent (`BM`), Na⁺ browniens dans le film (`BN`), légendes. Texte d'explication dans la carte « Bulle de savon ».
- Na⁺ (1.0.1, demande de Pascal) : chaque ion est lié à sa molécule (`n.m`) : attiré vers sa tête au-delà de 26 px, repoussé sous 14 px ; les Na⁺ se repoussent entre eux (répartition) et n'entrent pas dans l'huile. Libres une fois leur molécule précipitée.
- Eau dure (1.0.1, demande de Pascal, `addHard`, `hardStep`, `joinCluster`) : bouton « Eau dure : ajouter Ca²⁺ / Mg²⁺ » (+8 ions, moitié Ca vert, moitié Mg bleu-vert ; max 24 non précipités). Chaque ion va chercher la molécule non précipitée la plus proche (même à la surface, dans une micelle ou sur l'huile), en capte deux (`m.ppt`) ; l'unité (RCOO)₂M rejoint un amas (`S.cls`, `CL_MAX` = 6 unités empilées, ovale blanc « savon précipité ») qui sédimente sur le tissu. Ces molécules ne comptent plus pour laver (`endShake`). Au rinçage, les amas déposés restent sur le tissu (message « linge grisâtre »). Compteur « Précipitées ».
- Vue schématique à l'échelle des molécules (canvas, monde logique 1000 × 640 : air, eau, tissu ; `SURF`, `FAB`). Tache d'huile en demi-disque sur le tissu (`STAIN_R`).
- Molécule de savon = tête rouge (–COO⁻, « − » si « Charges des têtes ») + queue en zigzag (`drawMol`) ; ions Na⁺ optionnels (violet).
- « Ajouter du savon » : +15 molécules (`ADD`, max `MAXM` = 240) et autant de Na⁺. Chaque molécule libre rejoint la place libre la plus proche (`assign`, toutes les 4 images) : surface de l'eau (tête dans l'eau, queue dans l'air, `S.surf`, écart `SURF_STEP`) ou bord de l'huile (queue dans l'huile). Quand il n'y a plus de place libre, les molécules libres forment des micelles de `NMIC` = 12 (`makeMic`, `findSpot`) ; moins de 12 restent isolées.
- « Frotter / agiter » (`shake`, `endShake`) : sans savon → message ; tache couverte à moins de 90 % ou pas assez de molécules pour entourer les gouttelettes → message ; sinon la tache se soulève (`S.lift`) puis se divise en `NDROP` = 3 gouttelettes de même aire (`split`, `dropR`), entourées de savon. Si une gouttelette manque de molécules et qu'aucune n'est libre, une micelle se défait.
- Micelles et gouttelettes : mouvement brownien lent, se repoussent (têtes chargées).
- « Rincer à l'eau » (`rinse`, 200 images) : courant vers la droite qui emporte tout (molécules, micelles, gouttelettes, Na⁺) ; la tache reste si elle ne s'est pas détachée.
- Panneau : Observation (texte selon l'état, `obsText`, compteurs surface / huile / micelles / isolées) et carte de la molécule (stéarate de sodium, queue hydrophobe / tête hydrophile).
- Options : Ions Na⁺, Charges des têtes, Légendes, Pause.
- Test : `window.__S()` renvoie l'état.

Depuis 1.0.11 (9.12.2026, en production le 9.12) : écriture à la main « ✎ Écrire » comme le titrage (bloc commun et `INKZ` : voir `docs/reprise.md`, Écriture à la main), aussi dans la vue élève.

## Idées / à faire
- Retours de Pascal sur la 1.0.0.
