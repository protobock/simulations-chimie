# Extracteur de Soxhlet — reprise

Fichier : `soxhlet/index.html` (un seul fichier). Version 1.0.2, sur `dev` (pas en production : attendre l'ordre de Pascal). Carte sur l'accueil de `dev` : à retirer de l'index si on publie l'accueil avant elle.

## Organisation du code
- État `S` : T du ballon et de l'extracteur, volumes `Vb` / `Vc` / perdu `lost`, front de vapeur `f`, débit condensé `D`, siphon `si`, nombre `n`, parts (0…1) des arômes `ar` et colorants `co` dans les pelures `ms`, l'extracteur `mc`, le ballon `mb` ; `hist` = ballon après chaque siphonnage.
- `step(dt)` (pas ≤ 0,5 s) : chauffage avec inertie, pertes 0,35 W/K, ébullition, vapeur qui chauffe le verre (9 kJ) puis se condense ; partage pelures / solvant (reste à l'équilibre Rv/(Rv+V)) ; siphon progressif : amorcé à `VS` = 60 mL, le liquide passe le coude (`sa`), débit `q` croissant puis décroissant (toujours > débit condensé, sinon il ne se désamorce pas), fin vers `VR` = 5,2 mL, puis le tube se vide (`sz`) ; mélange thermique au retour dans le ballon.
- Sans eau de refroidissement : vapeur perdue ; chauffage coupé sous 60 mL.
- `advance(rs)` : temps réel → temps simulé (`SPEED`, × 8 avec « Siphonnage ») ; évaporation finale `S.ev`.
- Dessin : tubes en deux passes (contours puis intérieurs, raccords ouverts) ; `ARM` bras de vapeur, `SIP` / `SPT` siphon, `VPT` chemin de la vapeur. Monde 1120×752.
- Commandes du chauffe-ballon (`PB`, `hitC`) : ON / OFF, −, bouton tournant (glisser, molette), +. En marche / Pause : bouton `#bpb` en bas, à gauche des curseurs (demande de Pascal, pas sur le chauffe-ballon ni dans la carte Commandes) ; témoin `#runb` seulement dans la vue élève.
- Curseur de temps (`#sT`, instantanés toutes les `SNAPDT` = 3 s, `goTime`, `S.hAll`) et de vitesse (`#sV`, 1 s … 2 min) comme la distillation ; revenir en arrière met en pause, relancer efface la suite. L'évaporation finale est hors du temps simulé : reculer le curseur remet le montage.
- Vapeur : 16 couches de longueurs différentes le long de `VPT` (front diffus, ondulant) ; ballon + cols, tube sous l'extracteur et extracteur remplis par nappes à bord diffus (`vapFill`), dans l'ordre : ballon (`S.vb`), tube (`FT`), bras latéral, extracteur (`S.vx`, ≈ 140 s ; le front `f` ralentit en attendant), réfrigérant ; couleur violette (demande de Pascal : l'orange ressemblait au jaune du citron) ; monte jusqu'à la hauteur des plus hautes gouttes du réfrigérant.
- Interrupteurs : Étiquettes, Températures, Étapes (numéros 1 à 5), Flèches, Quantités, Graphique, Explications (les trois derniers désactivés au départ).
- Vue élève (25 images/s, pointeur) et écriture à la main : blocs communs copiés de l'extraction.

## Contrôles de référence (éthanol, 120 W)
- 1er siphonnage à ≈ 17 min, puis un toutes les ≈ 7,4 min (vidange ≈ 90 s) ; ballon ≈ 190 mL au moment du siphonnage.
- Ballon après 1 / 3 / 5 siphonnages : arômes 47 / 85 / 96 %, colorants 29 / 65 / 83 % ; macération unique : 86 et 72 %.
- Bilans de volume et de matière conservés.
- Tests : `__S()`, `__run(s)` (secondes simulées), `__adv(s)`, `__el()` / `__elA()`.

## Historique
- 1.0.2 (22.12.2026, demandes de Pascal) : siphonnage plus rapide (≈ 90 s simulées, 225 s avant), vapeurs en violet, remplissage progressif et diffus du ballon, du col et de l'extracteur, pierres à distiller (`STONE`, les bulles en partent).
- 1.0.1 (22.12.2026, demandes de Pascal) : marche / pause et curseurs de temps et de vitesse en bas, mêmes échelles que la distillation ; ON / OFF et puissance sur le chauffe-ballon ; siphonnage progressif ; vapeur plus haute, front diffus et ondulant ; étiquettes agrandies.
- 1.0.0 (22.12.2026) : première version.
