# Préparation d'une solution diluée — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (5 décembre 2026, version 1.0.0)

Première version de `dilution/index.html`, sur `dev` seulement (pas encore en production).
- Aperçu claude.ai (artefact privé de Pascal, à republier après chaque changement) : https://claude.ai/artifact/8g6T7ZWh9SLXUsJcXF3Pop (slug `3e255622-f80b-457e-bf9c-dba718d8fce3`).

### Fonctions
- Énoncé : préparer V₂ mL de solution à c₂ à partir d'une solution mère à c₁. Saisie de V₁ par l'élève + « Vérifier » (tolérance 1 %, message si erreur d'unité mL/L). « Nouvel énoncé » = énoncé aléatoire tel que V₁ soit une pipette jaugée (`randTask`) ; énoncé libre dans les réglages (solution, c₁, V₂, c₂).
- Solutions mères (`SOL`) : CuSO₄ 0,500, KMnO₄ 0,0100, K₂Cr₂O₇ 0,100, NiSO₄ 1,00, NaCℓ 1,00 mol/L (c₁ modifiable). Couleur = spectre d'absorption × c × épaisseur (Beer-Lambert) → sRGB, code `CMFW`/`specHex` repris du titrage (`colOf`).
- Verrerie : pipettes jaugées 1, 2, 5, 10, 20, 25, 50 mL ; fioles jaugées 50, 100, 200, 250, 500 mL ; bécher de prélèvement, flacon, pissette, propipette.
- Récipients décrits par un profil intérieur [hauteur, largeur] (`vessel`) : volume ∝ ∫ largeur² dh, calé pour que le trait corresponde au volume nominal ; `lev(V)` donne la hauteur du liquide.
- Actions contextuelles (panneau « Actions », `acts`) : verser la solution mère dans le bécher ; plonger la pipette, « Aspirer (maintenir) », « ▲ aspirer un peu » / « ▼ laisser couler un peu » (0,4 mm de tige par appui, répétition si maintenu), vider dans le bécher, placer au-dessus de la fiole, laisser s'écouler ; pissette : jet (maintenir, V₂/6 mL/s) ou goutte (0,05 mL) ; « Boucher et homogénéiser » (animation 2,4 s) ; vider la fiole ; « Contrôler la solution obtenue ».
- Plusieurs prélèvements possibles (V₁ total = somme). Eau refusée tant que la pipette est dans la fiole. Débordement limité au haut du col (signalé).
- Fiole : couches (`S.lay`, {V, n}) tant qu'on n'a pas homogénéisé : la solution concentrée reste en bas, l'eau ajoutée au-dessus (dégradé) ; homogénéiser fusionne les couches.
- Loupe ×8 (1 cm réel = 80 px) sur le trait de la pipette (quand elle est dans le bécher ou contient du liquide au-dessus de la fiole) sinon de la fiole : ménisque concave, bas du ménisque = niveau. Sections réelles au trait : tige de pipette Ø 2 / 3,6 / 4,4 mm, col de fiole Ø 10–18 mm (`pipA`, `fioA`). Option « Aide » : écart au trait en mm.
- Mode opératoire (8 étapes, cochées automatiquement, étape en cours surlignée) en surimpression en haut à gauche de la scène ; réductible à l'étape en cours (réduit d'office si la fenêtre fait moins de 1200 px).
- Contrôle : n = c₁·V₁ (mmol), volume dans la fiole, c = n/V, écart en %, liste ✓/✗ (bonne fiole, volume prélevé, ménisque au trait ±1 mm, homogénéisé, débordement).
- Options : loupe, afficher les volumes (barre du haut) ; réglages : afficher la réponse (V₁ et facteur de dilution), aide.

### Organisation du code (`dilution/index.html`)
CSS → HTML (énoncé, actions, scène SVG, bilan, mode opératoire, tiroir de réglages) → script : couleurs (`CMFW`, `specHex`, `SOL`, `colOf`) → verrerie (`vessel`, `shape`, `pipVessel`, `fioVessel`, `BEC`) → état `S` → dessin (`render`, `drawLoupe`) → actions (`ACT`, `HOLD`, `aspire`, `addFio`) → panneau (`acts`, `renderActs`, `btn`) → étapes, énoncé, bilan → boucle `loop` (débits, animations, gouttes). `window.__dil` expose l'état pour les tests.

## Procédures propres
- Lien figé : `https://raw.githack.com/protobock/simulations-chimie/<sha complet>/dilution/index.html`.
- Contrôle de référence : CuSO₄ 0,500 → 100 mL à 0,0500 mol/L : pipette 10 mL au trait, fiole 100 mL au trait, homogénéisée → c = 0,0500 mol/L, écart 0,0 %.

## Idées / à faire
- Pipettes graduées (volumes non standard), burette.
- Vue « particules » (même n dans la pipette et dans la fiole).
- Préparation à partir d'un solide (balance, sel pesé).
- Sauvegarde des réglages / lien d'énoncé comme le titrage.
