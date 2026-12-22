# Extracteur de Soxhlet — reprise

Fichier : `soxhlet/index.html` (un seul fichier). Version 1.0.0, sur `dev` (pas en production : attendre l'ordre de Pascal). Carte sur l'accueil de `dev` : à retirer de l'index si on publie l'accueil avant elle.

## Organisation du code
- État `S` : T du ballon et de l'extracteur, volumes `Vb` / `Vc` / perdu `lost`, front de vapeur `f`, débit condensé `D`, siphon `si`, nombre `n`, parts (0…1) des arômes `ar` et colorants `co` dans les pelures `ms`, l'extracteur `mc`, le ballon `mb` ; `hist` = ballon après chaque siphonnage.
- `step(dt)` (pas ≤ 0,5 s) : chauffage avec inertie, pertes 0,35 W/K, ébullition, vapeur qui chauffe le verre (9 kJ) puis se condense ; partage pelures / solvant (reste à l'équilibre Rv/(Rv+V)) ; siphon amorcé à `VS` = 60 mL, désamorcé à `VR` = 5,2 mL ; mélange thermique au retour dans le ballon.
- Sans eau de refroidissement : vapeur perdue ; chauffage coupé sous 60 mL.
- `advance(rs)` : temps réel → temps simulé (`SPEED`, × 8 avec « Siphonnage ») ; évaporation finale `S.ev`.
- Dessin : tubes en deux passes (contours puis intérieurs, raccords ouverts) ; `ARM` bras de vapeur, `SIP` siphon, `VPT` chemin de la vapeur. Monde 1120×752.
- Marche / arrêt aussi sur le chauffe-ballon (`HB`).
- Interrupteurs : Étiquettes, Températures, Étapes (numéros 1 à 5), Flèches, Quantités, Graphique, Explications (les trois derniers désactivés au départ).
- Vue élève (25 images/s, pointeur) et écriture à la main : blocs communs copiés de l'extraction.

## Contrôles de référence (éthanol, 120 W)
- 1er siphonnage à ≈ 15 min, puis un toutes les ≈ 7,4 min ; ballon ≈ 190 mL au moment du siphonnage.
- Ballon après 1 / 3 / 5 siphonnages : arômes 45 / 84 / 95 %, colorants 28 / 64 / 81 % ; macération unique : 86 et 72 %.
- Bilans de volume et de matière conservés.
- Tests : `__S()`, `__run(s)` (secondes simulées), `__adv(s)`, `__el()` / `__elA()`.

## Historique
- 1.0.0 (22.12.2026) : première version.
