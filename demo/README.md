# 2D demo

🇫🇷 [Version française plus bas](#démo-2d)

> ⚠️ **This demo is in 2D on purpose, to protect the research work.** The actual project localizes sources in **3D** (see the [project README](../README.md)). The code, GIF and figure here only illustrate the pipeline. All data and values are made up.

| Step | Module | In this demo |
|---|---|---|
| Hits | `src/data_loading.py` | 20 simulated events, 4 sensors, plate |
| Grouping | `src/hit_grouping.py` | Naive time window |
| Localization | `src/tdoa_solver.py` | Generic least squares |
| Score and class | `src/quality_score.py` | RMS residual, then class A, B or C |
| AE analysis | `src/ae_analysis.py` | Simulated bursts: RA–frequency plane and mean spectrogram |
| Figure | `src/plots.py` | 2D map, map by class, GIF |

Run from the repository root:
```bash
pip install -r requirements.txt
python -m demo.run
```

![2D demo on simulated data, animated](demo_2d.gif)

![2D demo on simulated data](demo_2d.png)

![2D demo: position error versus arrival-time noise](demo_2d_noise.png)

The same events, colored by quality class (thresholds on the residual, suited to the simulated noise only):

![2D demo: map colored by quality class](demo_2d_classes.png)

Acoustic emission parameters computed on 600 simulated bursts, not on measurements:

![2D demo: RA–frequency plane and mean spectrogram](demo_2d_ae_analysis.png)

The error printed by the demo says nothing about the accuracy of the research work.

---

# Démo 2D

> ⚠️ **Cette démo est volontairement en 2D, pour protéger le travail de recherche.** Le projet réel localise les sources en **3D** (voir le [README du projet](../README.fr.md)). Le code, le GIF et la figure présentés ici illustrent seulement la chaîne de traitement. Toutes les données et valeurs sont inventées.

| Étape | Module | Dans cette démo |
|---|---|---|
| Hits | `src/data_loading.py` | 20 événements simulés, 4 capteurs, plaque |
| Regroupement | `src/hit_grouping.py` | Fenêtre temporelle simple |
| Localisation | `src/tdoa_solver.py` | Moindres carrés génériques |
| Score et classe | `src/quality_score.py` | Résidu quadratique moyen, puis classe A, B ou C |
| Analyse EA | `src/ae_analysis.py` | Salves simulées : plan RA–fréquence et spectrogramme moyen |
| Figure | `src/plots.py` | Carte 2D, carte par classe, GIF |

À lancer depuis la racine du dépôt :
```bash
pip install -r requirements.txt
python -m demo.run
```

![Démo 2D sur données simulées, animée](demo_2d.gif)

![Démo 2D sur données simulées](demo_2d.png)

![Démo 2D : erreur de position selon le bruit](demo_2d_noise.png)

Les mêmes événements, colorés par classe de qualité (seuils sur le résidu, adaptés au seul bruit simulé) :

![Démo 2D : carte colorée par classe de qualité](demo_2d_classes.png)

Paramètres d'émission acoustique calculés sur 600 salves simulées, et non sur des mesures :

![Démo 2D : plan RA–fréquence et spectrogramme moyen](demo_2d_ae_analysis.png)

L'erreur affichée par la démo ne dit rien de la précision du travail de recherche.
