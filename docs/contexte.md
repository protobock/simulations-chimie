# Contexte et choix communs

## Public et usage
Élèves de gymnase (Gymnase de Nyon), simulations projetées en classe (souvent dans OpenBoard sur TBI) ou utilisées sur ordinateur/tablette. Esprit PhET : l'élève manipule, l'enseignant peut montrer ou cacher ce qui n'a pas encore été « mesuré ». Les collègues utilisent la version du site (`main`).

## Choix communs
| Choix | Raison |
|---|---|
| Un seul fichier HTML par simulation, sans build ni dépendance (hors polices Google) | Utilisable tel quel dans Moodle, hors ligne ou en ouvrant le fichier. |
| Pas de fichier JS/CSS partagé entre simulations | Conséquence de la règle précédente ; on copie le code utile. |
| Mode clair forcé | Demande explicite de Pascal. |
| Commandes (pause/lecture, 1 image, vitesse, loupe, recommencer, actions) dans une carte « Commandes » (`section.card.cmd`) en tête du volet de gauche ; options d'affichage en haut de la scène en interrupteurs (`label.tg` : case cachée + `span`, `:checked+span`), cases du volet aussi (`label.tg.tgr`) ; bloc CSS commun copié de la dissolution. Pas pour le titrage ni la dilution. | Demande de Pascal (12.12.2026) : même repères dans toutes les simulations, boutons soignés. |
| Bouton marche / pause identique partout, il montre l'**état** : vert avec triangle blanc clignotant « En marche », orange avec deux traits verticaux « Pause » (icône `.ri`, bloc CSS commun à copier ; carte Commandes : `label.ct.run` ou `#bplay` avec classe `pz` ; barre et témoin : `.runb` ; sur un appareil dessiné : `runBtn`, petit). Pas de ON / OFF de chauffage en plus : le chauffage est toujours allumé et la simulation s'ouvre en pause. | Demande de Pascal (23.12.2026), pour toutes les simulations. |
| Barre du bas (`.tbar`) : marche / pause, curseur **Temps** (reculer / avancer dans ce qui a été simulé) et curseur **Vitesse**. Distillation et Soxhlet : code propre ; château d'eau, ébullition, savon, dissolution, extraction, chromatographie : même bloc « Barre du bas » à copier, configuré par `DRL` (copies de l’état dans `TLS`, au plus `nm` = 300 par défaut, écart `dt` ; 1500 et 0,1–0,2 s pour ébullition, savon, dissolution) ; appeler `tlTick(now)` dans la boucle et `tlNew()` à la fin de `reset()`. Pas dans tamisage, centrifugation, dilution ni titrage (pas de déroulement continu avec pause). | Demande de Pascal (23.12.2026), « où c'est approprié ». |
| Sous-réglages : un réglage principal et ses sous-réglages forment un **groupe encadré en couleur** (`span.gbox` + classe de couleur, variables `--gc` bord/texte, `--gl` fond, `--gm` fond activé ; une couleur par groupe) ; l'interrupteur principal prend la couleur du groupe ; les sous-réglages suivent dans `span.gsub` : en retrait avec **↳**, plus petits (11,5 px, petit interrupteur), bord **pointillé**, fond blanc ; ils sont **masqués quand le principal est désactivé** (classe posée en JS sur le conteneur, pas de `:has()`). Modèle : distillation 2.0.5 (Compositions → Mini graphiques ; Graphique → ses options). | Demande de Pascal (15.12.2026), pour toutes les simulations : voir d'un coup d'œil ce qui dépend de quoi. |
| Loupe interactive active : un clic sur la scène hors des zones de la loupe (cercle visé, vue agrandie) la désactive (savon, dissolution ; ébullition et dilution n'ont pas de loupe cliquable). | Demande de Pascal (12.12.2026). |
| Température toujours notée **T** (jamais θ), en °C ou en K selon le contexte : libellés, graphiques, textes et docs. | Demande de Pascal (15.12.2026), pour toutes les simulations. |
| Pas de liste déroulante native, panneaux de choix en grille | Les listes déroulantes sont très lentes dans OpenBoard (TBI). |
| Données des tables de l'école en priorité ; autres valeurs marquées * et sourcées | Cohérence avec ce que les élèves ont à l'examen. |
| Branche `dev` + aperçu claude.ai, `main` seulement sur demande | Les collègues utilisent le site pendant le développement. |

## Sources fournies par Pascal
- *Tables pour examen de chimie – version 2022* (PDF, non versionné : dépôt public ; disponible dans le projet claude.ai).
- Documents propres à une simulation : voir `docs/<dossier>/contexte.md`.
