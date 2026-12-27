🇬🇧 [Read in English](README.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml)

# Localiser les sources d'émission acoustique dans un composite cimentaire (TDOA)

**Localisation 3D de sources d'émission acoustique dans une éprouvette cimentaire en flexion : un essai réel jusqu'à la rupture, écouté par 6 capteurs.** La position moyenne du groupe de sources est estimée à x = 10,1 cm (entre 9,3 et 10,9 cm, un intervalle qui contient aussi le milieu de la poutre), et les signaux qui se répètent sont centrés à 10,5 cm, pour une fissure observée entre 10,3 et 10,8 cm. Source par source, la localisation reste à démontrer : des temps tirés au hasard donnent encore des positions voisines. La voie est identifiée : des signaux mieux datés et une calibration sur des sources connues. Une démo publique en 2D reprend la chaîne de traitement sur des données simulées.

![Démo 2D : sources réelles, positions estimées et ellipses d'incertitude à 95 %](demo/demo_2d.png)

*La démo 2D, sur données simulées : chaque source est donnée avec son ellipse d'incertitude à 95 % et sa classe de qualité. Ce ne sont pas les résultats de recherche.*

## En un coup d'œil
| | |
|---|---|
| Problème | Retrouver d'où partent les ondes dans une éprouvette à base de ciment, à partir de leurs différences de temps d'arrivée |
| Méthode | Regroupement des hits, correction des retards de voie, multilatération 3D, incertitude et classe de qualité par source |
| Résultat principal | Groupe de sources centré à x = 10,1 cm (9,3 à 10,9 cm), pour une fissure entre 10,3 et 10,8 cm ; la localisation source par source reste à démontrer |
| Ce que la démo démontre | Retards et vitesse retrouvés à partir des seuls événements, erreur médiane divisée par deux, incertitudes vérifiées (96 % des sources dans leur ellipse à 95 %), effet du placement des capteurs chiffré |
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

On a quatre inconnues (x, y, z, t_e). Avec cinq ou six capteurs, il reste de la marge pour contrôler la solution. Avec quatre, le résidu est nul par construction et ne dit rien sur la qualité : ces événements sont toujours classés douteux.

## Données
- Éprouvette B22 : un prisme de 20 × 4 × 4 cm, en composite à base de ciment (ce n'est pas un béton pur).
- Chargement en flexion trois points jusqu'à la rupture, à 1800 N au maximum.
- Six capteurs Micro80 (Mistras), trois sur la face avant et trois sur la face arrière.
- Formes d'onde échantillonnées à 1 MHz. Les données brutes ne sont pas dans ce dépôt.

## Traitement du signal
1. Les hits sont regroupés en événements vus par 4, 5 ou 6 capteurs.
2. Chaque voie se déclenche avec un retard qui lui est propre. Il est estimé sur les données, puis corrigé.
3. La vitesse des ondes est elle aussi estimée sur les données : environ 3200 m/s, mais elle bouge avec les réglages (de 2400 à 3900 m/s).
4. Chaque source est localisée par moindres carrés, depuis plusieurs points de départ, à l'intérieur de l'éprouvette.
5. Chaque source reçoit une classe de qualité d'après plusieurs indicateurs de cohérence.

## Résultats
| Événements | Nombre |
|---|---|
| Groupes de hits | 1676 (598 à 4 capteurs, 811 à 5, 267 à 6) |
| Sources localisées | 1175 |
| Classe A, fiables | 108 |
| Classe B, correctes | 80 |
| Classe C, douteuses | 987 |

La suite ne s'appuie que sur les 188 sources de classes A et B, soit 16 % du total. Les autres sont trop incertaines pour être interprétées une à une.

| Position le long de la poutre (x) | Classes A et B | Classe C |
|---|---|---|
| Médiane | 11,6 cm | 12,0 cm |
| Moitié centrale des sources | 10,8 à 12,4 cm | 10,8 à 13,4 cm |
| Sources à moins de 1 cm du milieu de la fissure | 78 sur 188 (41 %) | 32 % |

## Jusqu'où se fier à chaque position ?
Deux essais de contrôle font la part entre ce qui est acquis et ce qui reste à démontrer.

**Des temps d'arrivée au hasard.** Les temps sont tirés capteur par capteur parmi les retards mesurés sur ce capteur, puis passent par le même calcul.

| Sources A et B | Essai | Temps au hasard (5 tirages) |
|---|---|---|
| Nombre | 188 | 67 à 77 |
| Médiane en x | 11,6 cm | 11,3 à 11,9 cm |
| À moins de 1 cm du milieu de la fissure | 41 % | 33 à 60 % |

L'essai garde bien plus de sources que le hasard : les événements sont donc cohérents en temps. Leurs positions, en revanche, ressemblent à celles obtenues avec des nombres tirés au hasard : elles reflètent surtout l'emplacement des capteurs.

**Un capteur caché.** La source est localisée avec les cinq autres capteurs, puis le temps d'arrivée caché est prédit (133 événements vus par 6 capteurs, non utilisés pour la calibration).

| Méthode | Erreur de prédiction médiane |
|---|---|
| Localisation 3D | 4,4 µs |
| Sans localisation (un décalage fixe par capteur) | 4,0 µs |

Avec la datation actuelle, calculer une position ne prédit pas encore mieux les données que de supposer toutes les sources au même endroit.

**La méthode n'est pas en cause pour autant.** En simulation, des sources réparties sur ±5 mm le long de la poutre et datées avec 4 µs de bruit se comportent de la même façon, alors qu'avec 0,5 µs de bruit la localisation se détache nettement. Le verrou est donc identifié : la datation des signaux faibles. En effet, 61 % des hits dépassent le seuil de moins de 6 dB. Sur un même hit, l'écart entre le franchissement du seuil et le pointage sur la forme d'onde (AIC) va de +12 µs pour les signaux faibles à -3 µs pour les forts, soit plusieurs centimètres de trajet.

Au fil de l'essai, les positions calculées se rapprochent de la fissure :

| Sources A et B | Médiane en x | À moins de 1 cm du milieu de la fissure |
|---|---|---|
| Premier tiers | 12,1 cm | 27 % |
| Deuxième tiers | 11,7 cm | 37 % |
| Dernier tiers | 11,2 cm | 61 % |

Un ordre tiré au hasard ne produit pas un tel glissement (moins d'une chance sur 1000). Sa cause n'est pas établie : les signaux s'affaiblissent aussi au cours de l'essai, et la date d'une arrivée dépend de sa force. C'est un indice encourageant, qu'une calibration permettra de confirmer ou non.

## La position moyenne du groupe de sources
Un second traitement ne cherche pas chaque source, mais **le point qui explique le motif d'arrivée moyen** des 267 événements vus par 6 capteurs. Le signal est filtré entre 100 et 400 kHz avant le pointage, ce qui divise par deux l'erreur de datation. Aucun retard de voie n'est ajusté : rien ne peut donc compenser une erreur de position.

| Contrôle | Résultat |
|---|---|
| Capteur caché, 66 événements réservés, avec la disposition des capteurs retenue | 3,8 µs d'erreur |
| Même épreuve sans localiser, sans ajustement non plus | 6,4 µs d'erreur |
| Rang de cette disposition parmi les 720 attributions des positions aux voies (médiane 9,1 µs) | 9 |
| Position moyenne du groupe | **x = 10,1 cm** (9,3 à 10,9 cm à 95 %, avec 2 µs d'erreur supposée par voie) |
| Signaux répétés (8 familles, 41 événements) | 10,5 cm, contre 10,25 cm au hasard à force égale (p = 0,017) |

La fissure n'intervient nulle part dans ce calcul. Elle tombe dans l'intervalle du groupe, et les signaux répétés, qui peuvent correspondre à une même microfissure qui rejoue, sont centrés dessus.

Trois réserves :
- le résultat vaut pour le groupe, pas pour chaque source : avec des décalages ajustés sur les données, localiser ne fait pas mieux que ne pas localiser ;
- l'intervalle ne permet pas de séparer la fissure du milieu de la poutre (x = 10 cm) ;
- il suppose le branchement déclaré : d'autres attributions expliquent mieux le motif moyen et placeraient le groupe entre 7,6 et 12,4 cm.

## Précision
Faute de source à position connue, l'erreur réelle n'a pas été mesurée. Ce qui suit est une incertitude calculée.

Pour chacune des 188 sources, la position est recalculée 150 fois en faisant varier deux entrées : les temps d'arrivée, d'un écart-type égal au résidu de la source (2 µs au minimum), et la vitesse, tirée entre 3200 et 3900 m/s, les deux valeurs obtenues avec ces réglages. La dispersion obtenue donne l'incertitude. Elle mesure la stabilité de chaque calcul, pas sa proximité avec la réalité, et elle est optimiste : le bruit supposé est souvent bien plus faible que les erreurs de datation décrites plus haut.

| Direction | Écart-type médian |
|---|---|
| x, longueur | 0,8 cm |
| y, hauteur | 1,0 cm |
| z, épaisseur | 0,7 cm |

- **La hauteur n'est pas déterminée.** Des positions tirées au hasard sur les 4 cm de hauteur donneraient presque le même écart-type (1,15 cm).
- **La vitesse compte peu en x.** Passer de 3200 à 3900 m/s déplace la médiane de 0,4 cm.
- **La géométrie et les retards comptent bien plus.** Un calcul antérieur, avec une ancienne disposition des capteurs abandonnée depuis, une fenêtre de regroupement plus longue et d'autres retards, gardait 47 sources A et B (avec des règles de classe moins strictes), de médiane 10,2 cm. L'écart est de 1,4 cm, et le tableau ci-dessus n'en tient pas compte.

## Validation
La position du groupe a passé un premier contrôle interne ; la validation absolue est **la prochaine étape**. Pour les sources prises une par une, la médiane est à environ 1 cm de la fissure observée. Les données actuelles ne permettent pas encore de dire quelle part de ce résultat vient de la fissure, puisque des temps tirés au hasard donnent des médianes de 11,3 à 11,9 cm. La distance à la fissure est d'ailleurs un repère imparfait, car des sources peuvent être émises hors de celle-ci (frottements aux appuis, écrasement sous la charge, microfissuration alentour).

Le calcul antérieur tombait plus près de la fissure, mais sa disposition des capteurs n'est plus celle retenue. Le préférer pour cette raison reviendrait à supposer le résultat. Seule une source à position connue permettrait de mesurer l'erreur réelle. La fissure ne serait pas non plus un contrôle indépendant : les seuils des classes ont été réglés sur cette même éprouvette.

## Limites
- Une seule éprouvette, donc aucune statistique.
- Source par source, la précision actuelle ne suffit pas encore à distinguer les positions du hasard (voir plus haut). Les classes de qualité mesurent la cohérence interne, pas l'exactitude.
- Beaucoup de signaux sont faibles, et leur datation est la principale limite identifiée.
- 84 % des sources sont classées douteuses, et 72 % sont plaquées contre une face de l'éprouvette (aucune de classe A ou B).
- La hauteur n'est pas déterminée, à cause de l'emplacement des capteurs.
- Les positions retenues pour les capteurs n'ont pas toutes été remesurées sur l'éprouvette. Les données soutiennent cette disposition sans la démontrer : une minorité d'autres attributions des positions aux voies expliquent les temps aussi bien, voire mieux.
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

Un [notebook pas à pas](demo/walkthrough.ipynb) suit un événement, de ses temps d'arrivée à sa classe de qualité.

Sur 600 événements simulés avec 2 µs de bruit, l'erreur médiane est de 6 mm, contre 13 mm si les retards sont ignorés :

![Démo 2D : erreur de position selon le bruit, avec et sans estimation des retards](demo/demo_2d_noise.png)

Trois études simulées complètent la démo :

- **Où placer les capteurs ?** Avec 2 µs de bruit, l'erreur attendue est de 5 mm si les capteurs entourent la plaque, et de 22 mm si les mêmes capteurs sont alignés sur un bord. La carte se calcule avant l'essai.
- **Et si leur position est fausse ?** Avec 2 cm d'erreur par coordonnée, l'erreur médiane passe de 6 à 14 mm. Surtout, seules 73 % des sources restent dans leur ellipse à 95 % : l'incertitude calculée devient trop optimiste. L'incertitude calculée sur l'essai réel est elle aussi optimiste, surtout à cause de la datation des signaux faibles.
- **Comment dater une onde ?** Sur des salves simulées, le critère AIC se trompe de 2 µs en médiane, contre 6 µs pour un seuil fixe.

![Démo 2D : erreur attendue selon le placement des capteurs](demo/demo_2d_error_map.png)

Ces chiffres décrivent la démo, pas la précision du travail de recherche.

## Travaux futurs
- Calibrer avec des cassures de mine (Hsu-Nielsen) pour mesurer enfin l'erreur réelle.
- Mesurer les positions des capteurs et la vitesse sur l'éprouvette.
- Obtenir des signaux plus forts (couplage, gain, seuil) et garder le même pré-déclenchement sur toutes les voies.
- Étendre le pointage sur signal filtré à la localisation de chaque source.
- Confirmer sur le montage la position reliée à chaque voie.
- Synchroniser la force et l'émission acoustique, puis tester plusieurs éprouvettes.

## Références
Grosse et Ohtsu (2008), *Acoustic Emission Testing*, Springer.

## Auteur
Alexandre Laguerre · [LinkedIn](https://www.linkedin.com/in/alexandrelaguerre/)

© 2026 Alexandre Laguerre. Tous droits réservés : aucune réutilisation sans autorisation écrite.
