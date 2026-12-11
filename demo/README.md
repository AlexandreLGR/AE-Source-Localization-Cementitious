# 2D demo

🇫🇷 [Version française plus bas](#démo-2d)

> ⚠️ **This demo is in 2D on purpose, to protect the research work.** The actual project localizes sources in **3D** (see the [project README](../README.md)). The code, GIF and figure here only illustrate the pipeline. All data and values are made up.

| Step | Module | In this demo |
|---|---|---|
| Hits | `src/data_loading.py` | 20 simulated events, 4 sensors, plate |
| Grouping | `src/hit_grouping.py` | Naive time window |
| Localization | `src/tdoa_solver.py` | Generic least squares |
| Score | `src/quality_score.py` | RMS residual |
| Figure | `src/plots.py` | 2D map and GIF |

Run from the repository root:
```bash
pip install -r requirements.txt
python -m demo.run
```

![2D demo on simulated data, animated](demo_2d.gif)

![2D demo on simulated data](demo_2d.png)

![2D demo: position error versus arrival-time noise](demo_2d_noise.png)

The error printed by the demo says nothing about the accuracy of the research work.

---

# Démo 2D

> ⚠️ **Cette démo est volontairement en 2D, pour protéger le travail de recherche.** Le projet réel localise les sources en **3D** (voir le [README du projet](../README.fr.md)). Le code, le GIF et la figure présentés ici illustrent seulement la chaîne de traitement. Toutes les données et valeurs sont inventées.

| Étape | Module | Dans cette démo |
|---|---|---|
| Hits | `src/data_loading.py` | 20 événements simulés, 4 capteurs, plaque |
| Regroupement | `src/hit_grouping.py` | Fenêtre temporelle simple |
| Localisation | `src/tdoa_solver.py` | Moindres carrés génériques |
| Score | `src/quality_score.py` | Résidu quadratique moyen |
| Figure | `src/plots.py` | Carte 2D et GIF |

À lancer depuis la racine du dépôt :
```bash
pip install -r requirements.txt
python -m demo.run
```

![Démo 2D sur données simulées, animée](demo_2d.gif)

![Démo 2D sur données simulées](demo_2d.png)

![Démo 2D : erreur de position selon le bruit](demo_2d_noise.png)

L'erreur affichée par la démo ne dit rien de la précision du travail de recherche.
