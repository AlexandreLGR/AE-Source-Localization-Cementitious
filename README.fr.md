🇬🇧 [Read in English](README.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml)

# Localiser les sources d'émission acoustique dans un composite cimentaire (TDOA)

**Localisation 3D de sources d'émission acoustique dans une éprouvette cimentaire en flexion : un essai réel jusqu'à la rupture, écouté par 6 capteurs.** Les 47 sources les plus fiables se regroupent autour de x = 10,2 cm. C'est cohérent avec la fissure observée entre 10,3 et 10,8 cm, à 1 ou 2 cm près selon la position supposée des capteurs. Une démo publique en 2D reprend la chaîne de traitement sur des données simulées.

![Démo 2D : sources réelles, positions estimées et ellipses d'incertitude à 95 %](demo/demo_2d.png)

*La démo 2D, sur données simulées : chaque source est donnée avec son ellipse d'incertitude à 95 % et sa classe de qualité. Ce ne sont pas les résultats de recherche.*

## En un coup d'œil
| | |
|---|---|
| Problème | Retrouver d'où partent les ondes dans une éprouvette à base de ciment, à partir de leurs différences de temps d'arrivée |
| Méthode | Regroupement des hits, correction des retards de voie, multilatération 3D, incertitude et classe de qualité par source |
| Résultat principal | 47 sources de classes A et B, médiane en x à 10,2 cm, pour une fissure entre 10,3 et 10,8 cm |
| Ce que la démo démontre | Retards et vitesse retrouvés à partir des seuls événements, erreur médiane divisée par deux, incertitudes vérifiées (96 % des sources dans leur ellipse à 95 %) |
| Compétences mobilisées | Émission acoustique, analyse du signal, propagation en milieu hétérogène, problèmes inverses, quantification des incertitudes |

## Ce qui est public, ce qui ne l'est pas
Le code et la démo sont en 2D, volontairement : le travail de recherche est en 3D et son code n'est pas diffusé.

| | Travail de recherche | Démo publique |
|---|---|---|
| Géométrie | 3D, éprouvette prismatique, 6 capteurs | Plaque 2D, 6 capteurs |
| Données | Un essai réel, jusqu'à la rupture | Simulées |
| Localisation | Moindres carrés 3D, retards de voie corrigés, vitesse estimée sur les données | Moindres carrés 2D, retards et vitesse estimés sur les événements simulés |
| Incertitude | Monte-Carlo sur les temps et la vitesse, classes de qualité | Monte-Carlo sur les temps, la vitesse et les retards, classes de qualité |
| Analyse EA | Paramètres des hits, plan RA–fréquence moyenne, ondelettes | Mêmes figures sur salves simulées (spectrogramme au lieu des ondelettes) |

![Animation 3D synthétique : fissure simulée, 6 capteurs](demo/demo_3d_simulated.gif)

*Une animation 3D pour donner une idée : les sources sont tirées au hasard et les capteurs placés de façon générique. Aucune donnée de recherche.*

> C'est un projet de recherche de Master (M1 Acoustique et Vibrations, Le Mans Université). L'essai date de 2025, les résultats ont été repris en 2026 avec un nouveau code.

## Problème
Quand un matériau à base de ciment s'endommage, il libère de petites ondes élastiques. La question est de savoir si leur point de départ peut être retrouvé à partir des différences de temps d'arrivée, avec un algorithme maîtrisé de bout en bout, et surtout jusqu'où se fier à chaque position.

## Contexte physique
Le matériau n'a rien d'homogène : granulats, pâte de ciment, zones de transition et pores dispersent, atténuent et diffusent les ondes. L'émission acoustique est passive, les capteurs ne font qu'écouter ce que l'éprouvette émet sous charge. Comme les longueurs d'onde sont du même ordre que la section de 40 mm, supposer un trajet droit à vitesse unique reste une approximation.

## Modèle mathématique
Pour une source en p, qui émet à l'instant t_e, et un capteur i placé en s_i :

$$\lVert \mathbf{s}_i - \mathbf{p} \rVert = v\,(t_i - t_e)$$

On a quatre inconnues (x, y, z, t_e). Avec cinq ou six capteurs, il reste de la marge pour contrôler la solution. Avec quatre, le résidu est nul par construction et ne dit rien sur la qualité.

## Données
- Éprouvette B22 : un prisme de 20 × 4 × 4 cm, en composite à base de ciment (ce n'est pas un béton pur).
- Chargement en flexion trois points jusqu'à la rupture, à 1800 N au maximum.
- Six capteurs Micro80 (Mistras), trois sur la face avant et trois sur la face arrière.
- Formes d'onde échantillonnées à 1 MHz. Les données brutes ne sont pas dans ce dépôt.

## Traitement du signal
1. Les hits sont regroupés en événements vus par 4, 5 ou 6 capteurs.
2. Chaque voie se déclenche avec un retard qui lui est propre. Il est estimé sur les données, puis corrigé.
3. La vitesse des ondes est elle aussi estimée sur les données : environ 2500 m/s, mais elle bouge avec les réglages (de 2400 à 3400 m/s).
4. Chaque source est localisée par moindres carrés, depuis plusieurs points de départ, à l'intérieur de l'éprouvette.
5. Chaque source reçoit une classe de qualité d'après plusieurs indicateurs de cohérence.

## Résultats
| Événements | Nombre |
|---|---|
| Groupes de hits | 2152 (649 à 4 capteurs, 1073 à 5, 430 à 6) |
| Sources localisées | 990 |
| Classe A, fiables | 31 |
| Classe B, correctes | 16 |
| Classe C, douteuses | 943 |

La suite ne s'appuie que sur les 47 sources de classes A et B, soit 5 % du total. Les autres sont trop incertaines pour être interprétées une à une.

| Position le long de la poutre (x) | Classes A et B | Classe C |
|---|---|---|
| Médiane | 10,2 cm | 10,9 cm |
| Moitié centrale des sources | 9,8 à 10,7 cm | 9,9 à 12,0 cm |
| Sources à moins de 1 cm du milieu de la fissure | 34 sur 47 (72 %) | 49 % |

**Ces 47 sources suffisent-elles à voir la fissure ?** Elles suffisent à situer la zone endommagée à 1 ou 2 cm près, erreur sur la position des capteurs comprise (voir [Précision](#précision)). Elles ne suffisent pas à dessiner la fissure, ni à la distinguer du milieu de la poutre (x = 10 cm), où la flexion est maximale.

En fin d'essai, l'activité se resserre : la moitié centrale des 16 dernières sources A et B tient entre 9,9 et 10,5 cm, contre 9,5 à 10,6 cm au début. Avec si peu de sources, c'est une tendance et non une mesure.

## Précision
Faute de source à position connue, l'erreur réelle n'a pas été mesurée. Ce qui suit est une incertitude calculée.

Pour chacune des 47 sources, la position est recalculée 300 fois en faisant varier deux entrées : les temps d'arrivée, d'un écart-type égal au résidu de la source (2 µs au minimum), et la vitesse, tirée entre 2400 et 3400 m/s. La dispersion obtenue donne l'incertitude.

| Direction | Écart-type médian |
|---|---|
| x, longueur | 0,6 cm |
| y, hauteur | 1,1 cm |
| z, épaisseur | 0,5 cm |

- **La hauteur n'est pas déterminée.** Des positions tirées au hasard sur les 4 cm de hauteur donneraient presque le même écart-type (1,15 cm).
- **La vitesse compte peu en x.** Entre 2400 et 3400 m/s, la médiane se déplace de 0,1 cm.
- **La géométrie et les retards comptent bien plus.** Un second calcul, avec une autre disposition supposée des capteurs, une fenêtre de regroupement plus courte et des retards réestimés, place la médiane à 11,6 cm, soit 1,4 cm plus loin. Le tableau ci-dessus ne contient pas cette erreur.

## Validation
L'incertitude dépasse la largeur de la zone où la fissure a été vue (5 mm). Les résultats sont donc **cohérents** avec la fissure, sans la confirmer. Ce n'est pas non plus une validation indépendante : les seuils des classes ont été réglés sur cette même éprouvette, dont la fissure était connue.

## Limites
- Une seule éprouvette, donc aucune statistique.
- 95 % des sources sont classées douteuses.
- La hauteur n'est pas déterminée, à cause de l'emplacement des capteurs.
- Les positions des capteurs viennent d'un croquis du montage et n'ont pas toutes été remesurées. C'est la première source d'erreur identifiée.
- La courbe de force n'est pas synchronisée avec l'émission acoustique.

## Ce que ce projet ne fait pas
Il n'y a ni beamforming ni machine learning, et la méthode n'a rien de nouveau. L'objectif est d'appliquer des méthodes connues et d'observer où elles atteignent leurs limites sur des données réelles.

## Pertinence industrielle
La localisation par émission acoustique sert à surveiller des structures en béton. Cette étude sur une éprouvette de laboratoire ne démontre **pas** une telle capacité.

## Code
[`src/`](src/README.md) contient la **version de démonstration 2D** ([comment la lancer](demo/README.md)). Elle reprend les étapes de la recherche, réécrites pour la 2D :

1. **L'instant d'émission est une inconnue du calcul.** Tous les capteurs ont ainsi le même poids, au lieu de dépendre du bruit d'un capteur de référence.
2. **Les retards de voie et la vitesse sont estimés sur les événements**, avec une fonction de coût robuste aux hits datés trop tard.
3. **Chaque source reçoit une ellipse d'incertitude** par Monte-Carlo sur les temps, la vitesse et les retards.
4. **La classe de qualité** combine le résidu, la taille de l'ellipse et le nombre de capteurs.

Sur 600 événements simulés avec 2 µs de bruit, l'erreur médiane est de 6 mm, contre 13 mm si les retards sont ignorés :

![Démo 2D : erreur de position selon le bruit, avec et sans estimation des retards](demo/demo_2d_noise.png)

Ces chiffres décrivent la démo, pas la précision du travail de recherche.

## Travaux futurs
- Calibrer avec des cassures de mine (Hsu-Nielsen) pour mesurer enfin l'erreur réelle.
- Mesurer les positions des capteurs et la vitesse sur l'éprouvette.
- Repointer les arrivées sur les formes d'onde.
- Synchroniser la force et l'émission acoustique, puis tester plusieurs éprouvettes.

## Références
Grosse et Ohtsu (2008), *Acoustic Emission Testing*, Springer.

## Auteur
Alexandre Laguerre · [LinkedIn](https://www.linkedin.com/in/alexandrelaguerre/)

© 2026 Alexandre Laguerre. Tous droits réservés : aucune réutilisation sans autorisation écrite.
