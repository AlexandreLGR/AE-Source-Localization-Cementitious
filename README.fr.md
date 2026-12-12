🇬🇧 [Read in English](README.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml)

# Localisation de sources d'émission acoustique dans le béton (TDOA)

> ⚠️ **Le code et la démo publics sont volontairement en 2D, pour protéger le travail de recherche, qui est en 3D. L'animation 3D ci-dessous utilise uniquement des données synthétiques.**
>
> **Résultats de recherche retravaillés en 2026 avec un nouveau code.** L'exactitude n'a pas été mesurée sur des sources à position connue.

![Démo 2D sur données simulées, pas des résultats de recherche](demo/demo_2d.gif)

*Démo 2D, données simulées. Ce ne sont pas les résultats du travail de recherche.*

![Animation 3D synthétique : fissure simulée, 6 capteurs](demo/demo_3d_simulated.gif)

*Animation 3D synthétique : sources simulées au hasard, disposition de capteurs générique. Ce ne sont pas des données de recherche, et le code 3D n'est pas publié.*

| | Travail de recherche | Démo publique |
|---|---|---|
| Géométrie | **3D**, éprouvette prismatique, 6 capteurs | Plaque 2D, 4 capteurs |
| Données | **Essai réel**, éprouvette chargée jusqu'à la rupture | Simulées |
| Localisation | **Moindres carrés 3D avec correction des retards de voie, vitesse estimée sur les données, classes de qualité** | Moindres carrés génériques |
| Analyse EA | **Paramètres des hits, plan RA–fréquence moyenne, ondelettes** | Aucune |

> Projet de recherche de Master (M1 Acoustique et Vibrations, Le Mans Université). Essai en 2025, résultats retravaillés en 2026.

## En un coup d'œil
| | |
|---|---|
| Problème | Localiser des sources d'émission acoustique dans une éprouvette à base de ciment à partir des différences de temps d'arrivée, avec un algorithme transparent |
| Méthode | Regroupement des hits, correction des retards, multilatération 3D, classement par qualité |
| Résultat principal | 990 sources localisées ; l'activité de fin d'essai se concentre là où la fissure a été observée |
| Compétences démontrées | Émission acoustique, analyse du signal, propagation en milieu hétérogène, problèmes inverses, évaluation de la qualité |

## Problème
L'endommagement d'un matériau à base de ciment libère des ondes élastiques. Peut-on retrouver la position de leurs sources à partir des différences de temps d'arrivée, avec un algorithme entièrement maîtrisé, et jusqu'où peut-on se fier à chaque position ?

## Contexte physique
- Le matériau est hétérogène (granulats, pâte de ciment, zones de transition, pores) : les ondes y sont dispersives, atténuées et diffusées.
- L'émission acoustique est passive : les capteurs enregistrent seulement les ondes émises lorsque l'éprouvette est chargée.
- Les longueurs d'onde sont comparables à la section de 40 mm : un trajet droit à vitesse unique est une approximation.

## Modèle mathématique
Pour une source en p, émettant à l'instant t_e, et un capteur i en s_i :

$$\lVert \mathbf{s}_i - \mathbf{p} \rVert = v\,(t_i - t_e)$$

Il y a quatre inconnues (x, y, z, t_e). Six ou cinq capteurs laissent une redondance pour contrôler la solution ; à quatre capteurs, le résidu est nul par construction et ne renseigne pas sur la qualité.

## Données
- Éprouvette B22 : prisme de 20 × 4 × 4 cm, composite à base de ciment (pas un béton pur).
- Chargement : flexion trois points jusqu'à la rupture, charge maximale de 1800 N.
- Capteurs : 6 × Micro80 (Mistras), trois sur la face avant et trois sur la face arrière.
- Formes d'onde échantillonnées à 1 MHz. Les données brutes ne sont pas dans ce dépôt.

## Traitement du signal
1. Les hits sont regroupés en événements vus par 4, 5 ou 6 capteurs.
2. Le retard systématique de déclenchement de chaque voie est estimé sur les données et corrigé.
3. La vitesse effective des ondes est estimée sur les données : environ 2500 m/s, sensible aux réglages (2400 à 3400 m/s).
4. Chaque source est localisée par moindres carrés à partir de plusieurs points de départ, à l'intérieur de l'éprouvette.
5. Chaque source reçoit une classe de qualité à partir de plusieurs indicateurs de cohérence.

## Résultats
| Événements | Nombre |
|---|---|
| Groupes de hits | 2152 (649 à 4 capteurs, 1073 à 5, 430 à 6) |
| Sources localisées | 990 |
| Classe A, fiables | 31 |
| Classe B, correctes | 16 |
| Classe C, douteuses | 943 |

- L'activité du début s'étend de x ≈ 7,5 à 11,6 cm et se resserre vers x ≈ 10,1 à 10,7 cm en fin d'essai.
- La fissure visible sur les photos se situe vers 10,3 à 10,8 cm.
- Précision estimée des sources de classes A et B : environ 1 à 2 cm.

## Validation
L'accord avec la fissure est un contrôle de cohérence, pas une validation indépendante : les réglages ont été ajustés sur cette éprouvette et aucune source à position connue n'a été enregistrée.

## Limites
- Une seule éprouvette, pas de statistiques.
- La plupart des sources sont classées douteuses.
- La hauteur est mal déterminée, à cause de l'emplacement des capteurs.
- Les positions des capteurs viennent d'un croquis du montage et n'ont pas toutes été remesurées.
- Pas de courbe de force synchronisée avec l'émission acoustique.

## Ce que ce projet ne fait pas
Pas de beamforming, pas de machine learning. Ce n'est pas une méthode nouvelle : il met en œuvre des méthodes établies et évalue leurs limites sur des données réelles.

## Pertinence industrielle
La localisation par émission acoustique sert à surveiller des structures en béton. Ce projet ne démontre **pas** cette capacité : c'est une étude sur une éprouvette de laboratoire.

## Code
Le code de recherche 3D n'est pas publié. [`src/`](src/README.md) suit la même chaîne de traitement dans une **version de démonstration 2D** ([comment la lancer](demo/README.md)).

![Démo 2D sur données simulées : positions réelles et estimées](demo/demo_2d.png)

Évolution de l'erreur de position avec le bruit sur les temps (démo 2D, 300 sources simulées par niveau) :

![Démo 2D : erreur de position selon le bruit sur les temps d'arrivée](demo/demo_2d_noise.png)

## Travaux futurs
- Calibrer avec des cassures de mine (Hsu-Nielsen) pour mesurer l'erreur réelle.
- Mesurer les positions des capteurs et la vitesse sur l'éprouvette.
- Repointer les arrivées sur les formes d'onde.
- Synchroniser force et émission acoustique, et tester plusieurs éprouvettes.

## Références
Grosse et Ohtsu (2008), *Acoustic Emission Testing*, Springer.

## Assistance par IA
Le retravail du code et des résultats en 2026 a été fait avec l'assistance d'une IA (Claude).

## Auteur
Alexandre Laguerre · [LinkedIn](https://www.linkedin.com/in/alexandrelaguerre/)

© 2026 Alexandre Laguerre. Tous droits réservés : aucune réutilisation sans autorisation écrite.
