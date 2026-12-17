🇬🇧 [Read in English](README.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml)

# Localiser les sources d'émission acoustique dans un composite cimentaire (TDOA)

> ⚠️ Le code et la démo présentés ici sont en 2D. C'est voulu : le travail de recherche, lui, est en 3D et n'est pas diffusé. L'animation 3D ci-dessous ne contient que des données synthétiques.
>
> Les résultats ont été repris en 2026 avec un nouveau code. Leur exactitude n'a pas pu être mesurée, faute de sources dont la position serait connue.

![Démo 2D sur données simulées, pas des résultats de recherche](demo/demo_2d.gif)

*La démo 2D, sur données simulées. Ce ne sont pas les résultats de recherche.*

![Animation 3D synthétique : fissure simulée, 6 capteurs](demo/demo_3d_simulated.gif)

*Une animation 3D pour donner une idée : les sources sont tirées au hasard et les capteurs placés de façon générique. Aucune donnée de recherche, et le code 3D n'est pas publié.*

Voici ce qui sépare les deux :

| | Travail de recherche | Démo publique |
|---|---|---|
| Géométrie | 3D, éprouvette prismatique, 6 capteurs | Plaque 2D, 4 capteurs |
| Données | Un essai réel, jusqu'à la rupture | Simulées |
| Localisation | Moindres carrés 3D, retards de voie corrigés, vitesse estimée sur les données, classes de qualité | Moindres carrés génériques, trois classes de qualité |
| Analyse EA | Paramètres des hits, plan RA–fréquence moyenne, ondelettes | Mêmes figures sur salves simulées (spectrogramme au lieu des ondelettes) |

> C'est un projet de recherche de Master (M1 Acoustique et Vibrations, Le Mans Université). L'essai date de 2025.

## En un coup d'œil
| | |
|---|---|
| Problème | Retrouver d'où partent les ondes dans une éprouvette à base de ciment, à partir de leurs différences de temps d'arrivée |
| Méthode | Regroupement des hits, correction des retards, multilatération 3D, classement par qualité |
| Résultat principal | 990 sources localisées. En fin d'essai, l'activité se concentre là où la fissure a été observée |
| Compétences mobilisées | Émission acoustique, analyse du signal, propagation en milieu hétérogène, problèmes inverses, évaluation de la qualité |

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

Au début de l'essai, l'activité s'étale de x ≈ 7,5 à 11,6 cm. Elle se resserre ensuite vers x ≈ 10,1 à 10,7 cm. Sur les photos, la fissure se situe vers 10,3 à 10,8 cm. Pour les sources de classes A et B, la précision est estimée à environ 1 à 2 cm.

## Validation
L'accord avec la fissure est encourageant, mais ce n'est pas une validation indépendante. Les réglages ont été ajustés sur cette même éprouvette, et aucune source à position connue n'a été enregistrée.

## Limites
- Une seule éprouvette, donc aucune statistique.
- La grande majorité des sources sont classées douteuses.
- La hauteur est mal déterminée à cause de l'emplacement des capteurs.
- Leurs positions viennent d'un croquis du montage et n'ont pas toutes été remesurées.
- La courbe de force n'est pas synchronisée avec l'émission acoustique.

## Ce que ce projet ne fait pas
Il n'y a ni beamforming ni machine learning, et la méthode n'a rien de nouveau. L'objectif est d'appliquer des méthodes connues et d'observer où elles atteignent leurs limites sur des données réelles.

## Pertinence industrielle
La localisation par émission acoustique sert à surveiller des structures en béton. Cette étude sur une éprouvette de laboratoire ne démontre **pas** une telle capacité.

## Code
Le code de recherche 3D n'est pas publié. [`src/`](src/README.md) reprend la même chaîne de traitement en **version de démonstration 2D** ([comment la lancer](demo/README.md)).

![Démo 2D sur données simulées : positions réelles et estimées](demo/demo_2d.png)

Voici comment l'erreur de position grandit avec le bruit sur les temps (démo 2D, 300 sources simulées par niveau) :

![Démo 2D : erreur de position selon le bruit sur les temps d'arrivée](demo/demo_2d_noise.png)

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
