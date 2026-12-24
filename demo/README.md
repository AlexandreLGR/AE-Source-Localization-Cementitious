# 2D demo

🇫🇷 [Version française plus bas](#démo-2d)

> ⚠️ **This demo is in 2D on purpose, to protect the research work.** The actual project localizes sources in **3D** (see the [project README](../README.md)). The code, GIF and figures here only illustrate the pipeline. All data and values are made up.

| Step | Module | In this demo |
|---|---|---|
| Hits | `src/data_loading.py` | Simulated tests of 100 events, 6 sensors around a plate, missed and late hits |
| Grouping | `src/hit_grouping.py` | Fixed time window, events seen by at least 4 sensors |
| Calibration | `src/calibration.py` | Velocity and trigger delay of each channel, estimated from the events |
| Localization | `src/tdoa_solver.py` | Least squares, emission time as an unknown, several starting points |
| Uncertainty | `src/uncertainty.py` | Monte Carlo on arrival times, velocity and delays |
| Class | `src/quality_score.py` | A, B or C, from the residual, the ellipse and the number of sensors |
| AE analysis | `src/ae_analysis.py` | Simulated bursts: RA–frequency plane and mean spectrogram |
| Sensor layout | `src/error_map.py` | Expected error at each point of the plate, before any test |
| Picking | `src/picking.py` | Start of a wave, by fixed threshold or AIC criterion |
| Figures | `src/plots.py` | 2D map with ellipses, GIF, error studies, picking |

To see the steps one at a time, read the [notebook](walkthrough.ipynb): GitHub displays it with its figures.

Run from the repository root:
```bash
pip install -r requirements.txt
python -m demo.run
```

The checks are in `tests/`:
```bash
pip install pytest
python -m pytest
```

![2D demo on simulated data, animated](demo_2d.gif)

![2D demo on simulated data](demo_2d.png)

The ellipses contain the true source with a probability of 95 %. The demo checks it on 600 events:

| Class | Events | Median error | 95th percentile |
|---|---|---|---|
| A | 387 | 5.4 mm | 12.0 mm |
| B | 158 | 6.8 mm | 17.4 mm |
| C | 55 | 22.5 mm | 41.1 mm |

The true source lies inside its ellipse for 96 % of the events. Estimating the delays and the velocity cuts the median error from 13.5 to 6.2 mm:

![2D demo: position error versus arrival-time noise](demo_2d_noise.png)

The expected error depends on where the sensors are. It is computed from the geometry and the noise alone, with delays and velocity taken as exact:

![2D demo: expected error for two sensor layouts](demo_2d_error_map.png)

The demo also gives the solver wrong sensor positions, over 160 events:

| Error on each coordinate | Median error | Sources inside their 95 % ellipse |
|---|---|---|
| 0 mm | 5.8 mm | 98 % |
| 5 mm | 6.9 mm | 93 % |
| 10 mm | 9.3 mm | 89 % |
| 20 mm | 13.9 mm | 73 % |

![2D demo: effect of wrong sensor positions](demo_2d_sensor_error.png)

The start of a wave can be dated with a fixed threshold, as an acquisition system does, or with the AIC criterion. On 600 simulated bursts, the median error goes from 6 to 2 µs, and the 95th percentile from 28 to 8 µs. The threshold also misses 28 weak bursts. These bursts have a clean start, unlike many measured ones:

![2D demo: picking error, threshold and AIC](demo_2d_picking.png)

Acoustic emission parameters computed on 600 simulated bursts, not on measurements:

![2D demo: RA–frequency plane and mean spectrogram](demo_2d_ae_analysis.png)

The error printed by the demo says nothing about the accuracy of the research work.

---

# Démo 2D

> ⚠️ **Cette démo est volontairement en 2D, pour protéger le travail de recherche.** Le projet réel localise les sources en **3D** (voir le [README du projet](../README.fr.md)). Le code, le GIF et les figures présentés ici illustrent seulement la chaîne de traitement. Toutes les données et valeurs sont inventées.

| Étape | Module | Dans cette démo |
|---|---|---|
| Hits | `src/data_loading.py` | Essais simulés de 100 événements, 6 capteurs autour d'une plaque, hits manqués ou tardifs |
| Regroupement | `src/hit_grouping.py` | Fenêtre temporelle fixe, événements vus par au moins 4 capteurs |
| Calibration | `src/calibration.py` | Vitesse et retard de chaque voie, estimés sur les événements |
| Localisation | `src/tdoa_solver.py` | Moindres carrés, instant d'émission inconnu, plusieurs points de départ |
| Incertitude | `src/uncertainty.py` | Monte-Carlo sur les temps, la vitesse et les retards |
| Classe | `src/quality_score.py` | A, B ou C, selon le résidu, l'ellipse et le nombre de capteurs |
| Analyse EA | `src/ae_analysis.py` | Salves simulées : plan RA–fréquence et spectrogramme moyen |
| Placement des capteurs | `src/error_map.py` | Erreur attendue en chaque point de la plaque, avant tout essai |
| Pointé | `src/picking.py` | Début d'une onde, par seuil fixe ou critère AIC |
| Figures | `src/plots.py` | Carte 2D avec ellipses, GIF, études d'erreur, pointé |

Pour voir les étapes une par une, lire le [notebook](walkthrough.ipynb) : GitHub l'affiche avec ses figures.

À lancer depuis la racine du dépôt :
```bash
pip install -r requirements.txt
python -m demo.run
```

Les contrôles sont dans `tests/` :
```bash
pip install pytest
python -m pytest
```

![Démo 2D sur données simulées, animée](demo_2d.gif)

![Démo 2D sur données simulées](demo_2d.png)

Les ellipses contiennent la vraie source avec une probabilité de 95 %. La démo le vérifie sur 600 événements :

| Classe | Événements | Erreur médiane | 95e centile |
|---|---|---|---|
| A | 387 | 5,4 mm | 12,0 mm |
| B | 158 | 6,8 mm | 17,4 mm |
| C | 55 | 22,5 mm | 41,1 mm |

La vraie source se trouve dans son ellipse pour 96 % des événements. Estimer les retards et la vitesse ramène l'erreur médiane de 13,5 à 6,2 mm :

![Démo 2D : erreur de position selon le bruit](demo_2d_noise.png)

L'erreur attendue dépend de la place des capteurs. Elle se calcule à partir de la géométrie et du bruit seuls, en supposant les retards et la vitesse exacts :

![Démo 2D : erreur attendue pour deux dispositions de capteurs](demo_2d_error_map.png)

La démo donne aussi au solveur des positions de capteurs fausses, sur 160 événements :

| Erreur sur chaque coordonnée | Erreur médiane | Sources dans leur ellipse à 95 % |
|---|---|---|
| 0 mm | 5,8 mm | 98 % |
| 5 mm | 6,9 mm | 93 % |
| 10 mm | 9,3 mm | 89 % |
| 20 mm | 13,9 mm | 73 % |

![Démo 2D : effet de positions de capteurs fausses](demo_2d_sensor_error.png)

Le début d'une onde peut être daté par un seuil fixe, comme le fait un système d'acquisition, ou par le critère AIC. Sur 600 salves simulées, l'erreur médiane passe de 6 à 2 µs, et le 95e centile de 28 à 8 µs. Le seuil manque aussi 28 salves faibles. Ces salves ont un début net, contrairement à beaucoup de salves mesurées :

![Démo 2D : erreur de pointé, seuil et AIC](demo_2d_picking.png)

Paramètres d'émission acoustique calculés sur 600 salves simulées, et non sur des mesures :

![Démo 2D : plan RA–fréquence et spectrogramme moyen](demo_2d_ae_analysis.png)

L'erreur affichée par la démo ne dit rien de la précision du travail de recherche.
