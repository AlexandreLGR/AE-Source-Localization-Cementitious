🇬🇧 [Read in English](README.md)

# Localisation de sources d'émission acoustique dans le béton (triangulation TDOA)

> **Statut :** rapport et figures publiés. **Code source à ajouter dans une version ultérieure.** D'ici là, les résultats sont ceux documentés dans le rapport et ne peuvent pas être rejoués depuis ce dépôt.

📄 **Rapport :** [docs/report_fr.pdf](docs/report_fr.pdf)

Localisation d'événements de micro-fissuration d'un prisme de béton chargé jusqu'à la rupture, à partir de l'émission acoustique enregistrée par un réseau de six capteurs piézoélectriques. Triangulation analytique 3D pour un réseau de capteurs cuboïde, implémentée en Python (dérivation symbolique en annexe A du rapport).

> Projet de recherche de Master (M1 Acoustique et Vibrations, Le Mans Université), mené en appui d'un doctorant. Encadrants : `[noms, avec leur accord]`.

## En un coup d'œil
| | |
|---|---|
| Problème | Localiser des micro-fissures du béton à partir des différences de temps d'arrivée, avec un algorithme transparent plutôt qu'une boîte noire propriétaire |
| Méthode | Regroupement des hits, différences de temps d'arrivée, triangulation analytique 3D (d'après Dong et al., 2015), score de qualité fondé sur les résidus |
| Preuve | Événements localisés comparés à la fissure observée après l'essai : 10,1 cm (face inférieure) et 11,2 cm (face supérieure) |
| Compétences démontrées | Émission acoustique, analyse du signal, propagation d'ondes en milieu hétérogène, dérivation symbolique, validation |

## Problème
Les micro-fissures du béton libèrent des ondes élastiques. Peut-on retrouver leur position à partir des différences de temps d'arrivée, avec un algorithme entièrement maîtrisé ?

## Contexte physique
- Le béton est hétérogène (granulats, pâte de ciment, zones de transition, pores) : les ondes y sont dispersives, atténuées et diffusées au-delà de quelques centimètres.
- L'émission acoustique est passive : les capteurs enregistrent seulement les ondes émises lorsque l'éprouvette est chargée.
- Les temps d'arrivée sur plusieurs capteurs, avec une vitesse de propagation, contraignent la position de la source. L'hypothèse de vitesse est la première source d'incertitude.

## Modèle mathématique
Pour une source en (x, y, z) et un capteur i en (x_i, y_i, z_i) :

$$\sqrt{(x_i-x)^2+(y_i-y)^2+(z_i-z)^2}=v\,(t_i-t_0)$$

En prenant le premier capteur touché comme référence et en soustrayant les équations, on élimine l'instant d'émission inconnu t_0. Le système est résolu analytiquement pour un réseau cuboïde d'après Dong et al. (2015), dérivé en calcul symbolique avec SymPy (annexe A du rapport). Vitesse : `[mesurée : comment / supposée : 3500 m/s]`.

## Données
- Éprouvette B22 : prisme de béton de 20,4 × 4,0 × 4,0 cm (CEM II, E/C = 0,5, granulats siliceux roulés 4–16 mm, sable 0/4 mm).
- Chargement : `[flexion trois points / compression uniaxiale]`, presse hydraulique, rupture à 1800 N.
- Capteurs : 6 × Micro80 (Mistras), 200–900 kHz, couplant Salol, placés à 1 ou 3 cm des bords sur les faces avant et arrière.
- Acquisition : système Mistras, seuil 40 dB, durée de hit jusqu'à 102,4 µs, fréquence d'échantillonnage `[VALEUR VÉRIFIÉE]`.
- Événements : `[N]` hits, `[N]` événements localisés (6 capteurs : `[N]`, 5 capteurs : `[N]`, 4 capteurs : `[N]`).
- Les données brutes ne sont pas dans ce dépôt `[raison]`.

## Traitement du signal
1. Export des hits (Mistras) et regroupement des hits d'un même événement : fenêtre de ±1 ms, puis tri selon le nombre de capteurs touchés (6, 5, 4 ; moins de 4 rejetés).
2. Différences de temps d'arrivée : `[méthode : franchissement de seuil Mistras / intercorrélation]`.
3. Triangulation et score de qualité par événement.
4. Paramètres classiques d'émission acoustique (amplitude, durée, temps de montée, énergie, fréquence moyenne, RA), diagrammes RA–fréquence moyenne et transformée en ondelettes continues pour séparer les événements de type frottement/cisaillement de ceux de type traction. Ils appuient l'interprétation, mais ne servent pas à la localisation.

## Validation
- **Score de qualité :** écart entre les différences de temps d'arrivée mesurées et celles prédites par le modèle géométrique, en `[unité]` ; plus il est faible, plus la solution est cohérente.
- **Comparaison post-essai :** la fissure observée après l'essai se trouve à 10,1 cm (face inférieure) et 11,2 cm (face supérieure) le long de l'éprouvette ; les événements localisés sont comparés à cette fissure dans `[figure/tableau du rapport]`.

## Résultats
- Les événements localisés se regroupent autour de la zone de fracture observée `[écart, en mm/cm, repère précisé]`.
- Utiliser aussi les événements à 4 et 5 capteurs, en plus de ceux à 6 capteurs, révèle des sources internes que le seul jeu à 6 capteurs manque.
- Dispersion basée sur les résidus : `[valeur ± ..., ce qu'elle mesure]` (ce n'est pas une précision par rapport à une vérité terrain).

![Localisation, événements à 6 capteurs](figures/localization_6_sensors.png)
![Localisation, tous événements](figures/localization_all.png)

## Limites
- Une seule éprouvette analysée (B22), pas de statistiques sur plusieurs éprouvettes.
- Pas de positions de sources connues (pas de calibration Hsu-Nielsen) : la précision est déduite des résidus et d'une observation post-essai.
- Vitesse de propagation `[supposée/mesurée]` ; le béton est dispersif, donc une vitesse unique est une approximation.
- Une résolution temporelle d'environ 1 µs correspond à environ 3,5 mm à 3500 m/s.
- Repère et unités : `[repère précisé ici]`.

## Ce que ce projet ne fait pas
Pas de beamforming sur ces données, pas de machine learning. La méthode est volontairement analytique.

## Pertinence industrielle
Surveillance passive de structures en béton (génie civil, nucléaire, aéronautique), où un algorithme de localisation transparent peut être validé, audité et intégré à une chaîne de surveillance, contrairement à un logiciel propriétaire.

## Code
Pas encore disponible. L'annexe A du rapport contient la dérivation symbolique des équations `[aussi fournie dans src/tdoa_equations_sympy.py]`. Prévu : chargement des hits, regroupement des hits, solveur de triangulation, score de qualité, figures.

## Travaux futurs
- Publier le code source.
- Calibration de la vitesse avec des sources Hsu-Nielsen, pour obtenir une erreur par rapport à une vérité terrain.
- Traitement probabiliste (bayésien) des incertitudes sur les temps d'arrivée et la vitesse.
- Machine learning seulement s'il bat la méthode analytique sur une éprouvette de test.

## Références
Dong et al. (2015), Trans. Nonferrous Met. Soc. China 25(1), 293-302. Grosse et Ohtsu (2008), *Acoustic Emission Testing*. Liste complète dans le rapport.

## Auteur
Alexandre Laguerre. LinkedIn : `[URL]`
