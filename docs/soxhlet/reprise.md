# Extracteur de Soxhlet — reprise

Fichier : `soxhlet/index.html` (un seul fichier). Version 1.0.15 en production depuis le 22.12.2026 (seule, avec sa carte d'accueil) ; 1.0.16 sur `dev`.

## Organisation du code
- État `S` : T du ballon et de l'extracteur, volumes `Vb` / `Vc` / perdu `lost`, front de vapeur `L`, débit condensé `D`, siphon `si`, nombre `n`, parts (0…1) des arômes `ar` et colorants `co` dans les pelures `ms`, l'extracteur `mc`, le ballon `mb` ; `hist` = ballon après chaque siphonnage.
- `step(dt)` (pas ≤ 0,5 s) : chauffage avec inertie, pertes 0,35 W/K, ébullition, vapeur qui chauffe le verre puis se condense ; partage pelures / solvant (reste à l'équilibre Rv/(Rv+V)) ; siphon progressif : amorcé à `VS` = 60 mL, le liquide passe le coude (`sa`), débit `q` croissant puis décroissant (toujours > débit condensé, sinon il ne se désamorce pas), fin vers `VR` = 5,2 mL, puis le tube se vide (`sz`) ; mélange thermique au retour dans le ballon.
- Sans eau de refroidissement : vapeur perdue ; chauffage coupé sous 60 mL.
- `advance(rs)` : temps réel → temps simulé (`SPEED`, × 8 avec « Siphonnage ») ; évaporation finale `S.ev`.
- Dessin : tubes en deux passes (contours puis intérieurs, raccords ouverts) ; `ARM` bras de vapeur, `SIP` / `SPT` siphon. Monde 1120×752.
- Commandes du chauffe-ballon (`PB`, `hitC`) : marche / pause, −, bouton tournant (glisser, molette), +. En marche / Pause : bouton `#bpb` en bas, à gauche des curseurs (demande de Pascal, pas dans la carte Commandes ; aussi en petit sur le chauffe-ballon depuis 1.0.16) ; témoin `#runb` en haut à droite, dans la fenêtre principale (cliquable) et dans la vue élève.
- Curseur de temps (`#sT`, instantanés toutes les `SNAPDT` = 3 s, `goTime`, `S.hAll`) et de vitesse (`#sV`, 1 s … 2 min) comme la distillation ; revenir en arrière met en pause, relancer efface la suite. L'évaporation finale est hors du temps simulé : reculer le curseur remet le montage.
- Vapeur (1.0.3) : un seul front `S.L` = distance parcourue (px) depuis le ballon le long du trajet ballon → col → bras latéral → extracteur → réfrigérant. `sAt(x,y)` donne la distance de chaque point (continue d'une zone à l'autre, tabulée dans `SMAP`, pavés de 2 px) ; densité = marche adoucie sur `FDV` px derrière le front, ondulée (`vapImage`), dessinée en une image découpée par le verre. Avance ∝ puissance / section ; la condensation croît (`g`) à mesure que le front entre dans le réfrigérant et le stabilise à `LVC` (hauteur des plus hautes gouttes) ; sans eau froide, il va jusqu'à `LVO` (sortie). T de la vapeur (`Tv`) et de l'extracteur (`Tc`) suivent la densité locale. Flux : volutes (filets plus denses et sinueux) calculées dans le repère du courant (distance `SMAP`, écart latéral `NMAP`), emportées à la vitesse `S.vp` (nulle sans ébullition), y compris dans le ballon ; pas de points (Pascal : on croit que c'est du liquide). Couleur : bleu pâle du solvant pur (demande de Pascal ; ni orange, trop proche du citron, ni jaune : les substances extraites restent dans le ballon).
- Interrupteurs : Étiquettes, Températures, Étapes (numéros 1 à 5), Flèches, Quantités, Graphique, Explications (les trois derniers désactivés au départ).
- Vue élève (25 images/s, pointeur) et écriture à la main : blocs communs copiés de l'extraction.

## Contrôles de référence (éthanol, 120 W)
- 1er siphonnage à ≈ 16 min, puis un toutes les ≈ 7,4 min (vidange ≈ 90 s) ; ballon ≈ 190 mL au moment du siphonnage.
- Ballon après 1 / 3 / 5 siphonnages : arômes 47 / 85 / 96 %, colorants 29 / 65 / 83 % ; macération unique : 86 et 72 %.
- Bilans de volume et de matière conservés.
- Tests : `__S()`, `__run(s)` (secondes simulées), `__adv(s)`, `__el()` / `__elA()`.

## Historique
- 1.0.16 (23.12.2026, demande de Pascal) : bouton marche / pause commun (`.ri`, `docs/contexte.md`) : vert, triangle clignotant, « En marche » ; orange, deux traits, « Pause » ; plus de ON / OFF ni de bouton « Chauffer » : chauffage toujours allumé (`S.on` ne sert plus qu'au manque de solvant et à l'évaporation), ouverture et « Recommencer » en pause, petit bouton marche / pause sur le chauffe-ballon (`runBtn`).
- 1.0.15 (22.12.2026, demande de Pascal) : le liquide qui remplit le tube du siphon (`VT` = 10 mL, `S.vs`, solutés `S.mt`) sort de l'extracteur : le niveau baisse dès que le liquide passe la crête, plus d'attente de l'arrivée dans le ballon.
- 1.0.14 (22.12.2026, demande de Pascal) : rodages coniques (`ground`, `rim`, `malePath` ; cotes `NK`, `CJ`, `TJ`) : cône mâle évasé dans un col femelle à bord renforcé, zone dépolie translucide (grain, pas de stries : on croirait un pas de vis), bouchon de verre rodé, bout du réfrigérant en biseau d'où tombent les gouttes.
- 1.0.13 (22.12.2026, demande de Pascal) : à l'amorçage, le liquide descend en remplissant toute la section du tube dès le début (plus de filet le long de la paroi).
- 1.0.12 (22.12.2026, demande de Pascal) : amorçage du siphon redessiné : le liquide atteint la crête intérieure du coude, déborde en filet le long de la paroi, puis s'épaissit jusqu'à remplir le tube (`S.sa`, `SPL.top`) ; le jet dans le ballon descend puis grossit. Fondus ramenés à 0,3 s (`FDUR`).
- 1.0.11 (22.12.2026, demande de Pascal) : flèches, numéros, lignes des étapes et teinte de l'eau tiède en fondu d'une seconde réelle (`fade`), au lieu d'apparaître d'un coup.
- 1.0.10 (22.12.2026, demande de Pascal) : la surface du liquide du ballon bouillonne pendant l'ébullition (`surfPts` : vagues, bosses et creux là où les bulles crèvent, fines gouttelettes), amplitude selon `S.b`.
- 1.0.9 (22.12.2026, demande de Pascal) : branche montante du siphon remplie exactement au niveau de l'extracteur (vases communicants, tube découpé à la hauteur `yl`), aussi pendant et après le siphonnage ; même teinte que l'extracteur (`sipCol`).
- 1.0.8 (22.12.2026, demandes de Pascal) : jet du siphon continu à travers le col du ballon ; vapeurs de la teinte du solvant pur (bleu pâle au lieu du violet).
- 1.0.7 (22.12.2026, demande de Pascal) : volutes un peu moins marquées (contraste −25 %).
- 1.0.6 (22.12.2026, demande de Pascal) : flux de vapeur montré par des volutes au lieu de points, aussi dans le ballon.
- 1.0.5 (22.12.2026, demande de Pascal) : témoin En marche / Pause en haut à droite aussi dans la fenêtre principale, comme la distillation. En production.
- 1.0.4 (22.12.2026, demande de Pascal) : gouttes du réfrigérant seulement sous le front de vapeur (`dropTop`), elles apparaissent à mesure qu'il monte ; nombre selon le débit. Mise en production.
- 1.0.3 (22.12.2026, demande de Pascal) : progression continue de la vapeur (un seul front pour tout le montage, au lieu de remplissages par zone).
- 1.0.2 (22.12.2026, demandes de Pascal) : siphonnage plus rapide (≈ 90 s simulées, 225 s avant), vapeurs en violet, remplissage progressif et diffus du ballon, du col et de l'extracteur, pierres à distiller (`STONE`, les bulles en partent).
- 1.0.1 (22.12.2026, demandes de Pascal) : marche / pause et curseurs de temps et de vitesse en bas, mêmes échelles que la distillation ; ON / OFF et puissance sur le chauffe-ballon ; siphonnage progressif ; vapeur plus haute, front diffus et ondulant ; étiquettes agrandies.
- 1.0.0 (22.12.2026) : première version.
