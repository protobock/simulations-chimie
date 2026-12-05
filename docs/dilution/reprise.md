# Préparation d'une solution diluée — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (5 décembre 2026, version 1.0.15)

Version 1.0.1 de `dilution/index.html`, en production depuis le 5 décembre 2026 (https://simulations.truan.ch/dilution/).
- Aperçu claude.ai (artefact privé de Pascal, à republier après chaque changement) : https://claude.ai/artifact/8g6T7ZWh9SLXUsJcXF3Pop (slug `3e255622-f80b-457e-bf9c-dba718d8fce3`).

### Fonctions
- Énoncé : préparer V₂ mL de solution à c₂ à partir d'une solution mère à c₁. Saisie de V₁ par l'élève + « Vérifier » (tolérance 1 %, message si erreur d'unité mL/L). « Nouvel énoncé » = énoncé aléatoire tel que V₁ soit une pipette jaugée (`randTask`) ; énoncé libre dans les réglages (solution, c₁, V₂, c₂).
- Solutions mères (`SOL`) : CuSO₄ 0,500, KMnO₄ 0,0100, K₂Cr₂O₇ 0,100, NiSO₄ 1,00, NaCℓ 1,00 mol/L (c₁ modifiable). Couleur = spectre d'absorption × c × épaisseur (Beer-Lambert) → sRGB, code `CMFW`/`specHex` repris du titrage (`colOf`).
- Choix du matériel (1.0.1) : seulement après un calcul de V₁ juste (« Vérifier ») ; pipette jaugée (1, 2, 5, 10, 20, 25, 50 mL) et ballon jaugé (50, 100, 200, 250, 500 mL) choisis puis « Valider le matériel » (`S.mat`) ; on ne peut plus en changer ensuite (sauf « Recommencer » / nouvel énoncé).
- Prélèvement directement dans le flacon de solution mère (1.0.1, demande de Pascal : pas de bécher) ; la pointe de la pipette plonge d'environ 2 cm sous la surface (1.0.2, `pipXY`) ; le bouchon est posé à côté du flacon une fois le matériel validé ; l'étiquette du flacon est dessinée par-dessus la pipette.
- Traits de jauge (1.0.3) dessinés d'une paroi à l'autre, sans dépasser du col ou de la tige.
- Ballon jaugé (1.0.1, « ballon » partout au lieu de « ballon ») : panse sphérique à fond plat, raccord arrondi vers le col (largeur = √(sphère² + col²)).
- Verrerie : pipette jaugée + propipette, flacon, ballon jaugé, pissette.
- Récipients décrits par un profil intérieur [hauteur, largeur] (`vessel`) : volume ∝ ∫ largeur² dh, calé pour que le trait corresponde au volume nominal ; `lev(V)` donne la hauteur du liquide.
- Propipette à trois valves (1.0.6, dessinée d'après la photo de Pascal, lettres A/S/E en pastilles blanches) dans le panneau Actions (`ppWidget`, `drawPP`) et sur la pipette de la scène : A = chasser l'air de la poire (clic ; la poire s'aplatit, réserve d'aspiration `S.vac` = 1,6 × V pipette), S = aspirer (clic = un peu, maintenu = continu ; seulement si la poire est aplatie et la pointe dans le flacon), E = laisser écouler (idem ; dans le flacon pour ajuster, au-dessus du ballon pour vider). Clic sur la poire seule → erreur (« il faut appuyer sur A »), ou « ne pas souffler » s'il ne reste que la goutte. Objectif de l'étape affiché à côté (`goal`) : l'élève doit trouver la bonne valve ; valve inutile → fenêtre d'erreur.
- Dépassement du trait (1.0.7, `aspire`) : quand l'aspiration (S, clic ou maintenu) fait passer le ménisque de plus de 3 mm sous le trait à 3 mm sous le trait ou plus haut, il saute de 7 à 15 mm (au hasard) au-dessus du trait et l'aspiration s'arrête : il faut toujours ajuster avec E.
- Toutes les fautes ouvrent la fenêtre d'erreur (1.0.7) : aussi A déjà pressé, V₁ vide, et les actions pas encore possibles (boutons grisés mais cliquables, classe `.dis`, raison dans `DISR`).
- Trop d'eau (1.0.8, `checkOver`, `overMsg`) : fenêtre qui explique que V > V₂ donc c = n/V trop petite. Si l'excédent a été versé goutte à goutte et que la couche du dessus est de l'eau pure → rattrapable : pipette Pasteur dessinée dans le col jusqu'à la surface, cliquable, et bouton « Pipette Pasteur : retirer une goutte d'eau » (1.0.11 ; `wout`, 0,05 mL par clic, ramené à l'écran) ; si versé au jet (couches mélangées) ou homogénéisé avec l'excédent → solution fichue, vider le ballon et recommencer.
- Loupe de la pipette à côté de la propipette (1.0.10, `#pploupe`, dessinée par `drawLoupe` comme celle de la scène, textes ×1,45) ; une fois le matériel validé, la loupe de la scène ne montre plus que le ballon.
- Question de l'étape (1.0.13) : en haut du panneau Actions, encadré jaune « ? » qui pose une question sur la prochaine étape sans donner la réponse (`step()` → `QUEST`), d'après l'état complet (calcul, matériel, prélèvement, transfert, eau, homogénéisation, contrôle). La consigne correspondante (`GOAL`) ne sert que dans les fenêtres d'erreur de la propipette.
- Manipulations dans la scène (1.0.15) : plus de boutons qui décrivent les gestes. Pipette à glisser-déposer (`dragStart`, `dragEnd`, `S.drag` ; lâchée près du flacon, du ballon ou du support selon x ; mêmes refus que les anciens boutons via `DISR`, sinon elle revient). Propipette de la pipette (échelle `PPK` = 0,55, zones de clic élargies `circle.hit`) : A clic, S et E clic ou maintenus, poire cliquée → erreur (la poire sert aussi de poignée). Loupe du trait de la pipette dessinée à côté de la pipette dans la scène (le widget du panneau est supprimé). Pissette : clic court (≤ 300 ms) = une goutte, maintenue = jet (`washDown`, flacon pressé). Bouchon posé sur la paillasse (`XBOU`) à glisser sur le col pour homogénéiser (refusé si ballon vide ou pipette pas rangée). Pipette Pasteur : clic = une goutte, maintenu = plusieurs. Le panneau Actions ne garde que la question, un mode d'emploi court, « Vider le ballon » et « Contrôler ».
- Étapes de la propipette (1.0.14) : la question demande explicitement « appuie sur le bon bouton de la propipette (A, S ou E) pour … » (chasser l'air, aspirer au-dessus du trait, ajuster, laisser s'écouler), sans dire lequel.
- Instructions et actions distinguées (1.0.11) : instructions en italique sur fond jaune pâle avec trait ambre (« À faire : … », classe `.instr`), boutons d'action avec ombre portée. Trait des loupes limité aux parois.
- Erreurs de propipette (1.0.9, `ppErr`) : ce que ferait la valve, puis « À cet instant, on veut : » + objectif (`goal`).
- Reste de solution dans la pointe après vidage dans le ballon (1.0.6, `S.res`) : dessiné en couleur dans la pointe, encadré « Il reste un peu de solution dans la pointe : c'est normal, la pipette est étalonnée ainsi. Ne pas souffler ! » ; le volume délivré est V pipette (volume au trait).
- Actions contextuelles (panneau « Actions », `acts`) — avant 1.0.6, boutons Aspirer / un peu / laisser s'écouler, remplacés par la propipette : plonger la pipette dans le flacon, « Aspirer (maintenir) » (1.0.3 : débit min(V/2,2 par s ; 35 px de montée du ménisque par s), donc ralentit dans la tige étroite), « ▲ aspirer un peu » / « ▼ laisser couler un peu » (0,4 mm de tige par appui, répétition si maintenu), reverser dans le flacon, placer au-dessus du ballon, laisser s'écouler ; pissette : jet (maintenir, V₂/6 mL/s) ou goutte (0,05 mL) ; « Boucher et homogénéiser » (animation 2,4 s) ; vider le ballon ; « Contrôler la solution obtenue ».
- Plusieurs prélèvements possibles (V₁ total = somme). Pissette refusée tant que la pipette n'est pas rangée sur son support (1.0.4, `pipRangee`, message « Ranger d'abord la pipette… »).
- Pissette (1.0.4, d'après la photo de Pascal) : flacon souple blanc, bouchon cannelé, tube qui monte, se recourbe et descend en biais ; la pointe est juste au-dessus de l'ouverture du col et le jet tombe dans le col (1.0.5).
- Flacon de solution mère (1.0.5) : 250 mL au départ (`S.botV`, 0,576 px/mL) ; le niveau baisse quand on aspire et remonte quand on reverse ; la pointe de la pipette suit la surface (≈ 45 px dessous, `pipXY`) ; flacon presque vide → erreur, recommencer.
- Erreurs (1.0.5, `err`) : fenêtre bloquante rouge au centre de l'écran (« ⚠ Attention », bouton « Compris », secousse) pour : V₁ faux, liquide dans la propipette, pissette avant d'avoir rangé la pipette, ballon qui déborde, flacon vide. Les messages neutres restent dans le panneau Actions (`warn`). Débordement limité au haut du col (signalé).
- Ballon : couches (`S.lay`, {V, n}) tant qu'on n'a pas homogénéisé : la solution concentrée reste en bas, l'eau ajoutée au-dessus (dégradé) ; homogénéiser fusionne les couches.
- Loupe ×8 (1 cm réel = 80 px) sur le trait de la pipette (quand elle est dans le flacon ou contient du liquide au-dessus du ballon) sinon du ballon : ménisque concave, bas du ménisque = niveau. Sections réelles au trait : tige de pipette Ø 2 / 3,6 / 4,4 mm, col de ballon Ø 10–18 mm (`pipA`, `fioA`). Option « Aide » : écart au trait en mm.
- Mode opératoire (7 étapes, cochées automatiquement, étape en cours surlignée) dans la colonne de gauche sous les actions (1.0.2 : n'est plus en surimpression, il cachait la propipette) ; réduit d'office à l'étape en cours quand la colonne déborde (`autoMini`), sauf si on l'a ouvert/réduit à la main.
- Contrôle : n = c₁·V₁ (mmol), volume dans le ballon, c = n/V, écart en %, liste ✓/✗ (bon ballon, volume prélevé, ménisque au trait ±1 mm, homogénéisé, débordement).
- Options : loupe, afficher les volumes (barre du haut) ; réglages : afficher la réponse (V₁ et facteur de dilution), aide.

### Organisation du code (`dilution/index.html`)
CSS → HTML (énoncé, actions, scène SVG, bilan, mode opératoire, tiroir de réglages) → script : couleurs (`CMFW`, `specHex`, `SOL`, `colOf`) → verrerie (`vessel`, `shape`, `pipVessel`, `fioVessel`, `BEC`) → état `S` → dessin (`render`, `drawLoupe`) → actions (`ACT`, `HOLD`, `aspire`, `addFio`) → panneau (`acts`, `renderActs`, `btn`) → étapes, énoncé, bilan → boucle `loop` (débits, animations, gouttes). `window.__dil` expose l'état pour les tests.

## Procédures propres
- Lien figé : `https://raw.githack.com/protobock/simulations-chimie/<sha complet>/dilution/index.html`.
- Contrôle de référence : CuSO₄ 0,500 → 100 mL à 0,0500 mol/L : pipette 10 mL au trait, ballon 100 mL au trait, homogénéisée → c = 0,0500 mol/L, écart 0,0 %.

## Idées / à faire
- Pipettes graduées (volumes non standard), burette.
- Vue « particules » (même n dans la pipette et dans le ballon).
- Préparation à partir d'un solide (balance, sel pesé).
- Sauvegarde des réglages / lien d'énoncé comme le titrage.
