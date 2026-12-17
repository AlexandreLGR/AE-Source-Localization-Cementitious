# src/ — Source code

🇫🇷 [Version française plus bas](#src--code-source)

> ⚠️ **The modules here are a 2D demo, on purpose.** The 3D research code is not published, to protect the work. Nothing here reproduces the research results. See [the demo](../demo/README.md).

| File | Role in the research project | Public version |
|---|---|---|
| `tdoa_equations_sympy.py` | Symbolic derivation of the 3D equations | Not published |
| `data_loading.py` | Load the hits exported from the acquisition system | 2D demo (simulated hits) |
| `hit_grouping.py` | Group the hits of one event (6-, 5- and 4-sensor groups) | 2D demo (simplified) |
| `tdoa_solver.py` | Locate each event | 2D demo (simplified) |
| `quality_score.py` | Residual and quality class of each located event | 2D demo (residual, three classes) |
| `ae_analysis.py` | Acoustic emission parameters and time-frequency map | 2D demo (simulated bursts, spectrogram) |
| `plots.py` | 3D localization maps and acoustic emission parameter plots | 2D demo (map, map by class and GIF) |

## Demo interface
- **Input:** simulated hits (arrival time in µs, channel), sensor coordinates, velocity.
- **Output:** one 2D position, one residual (µs) and one class (A, B or C) per event.
- **Conventions:** lengths in cm, origin at a corner of the plate.
- **Dependencies:** NumPy, SciPy, Matplotlib.

## What the demo checks
Without noise, the solver must recover each simulated source to within 1 mm.

## Roadmap
- [x] 2D demo: hits, grouping, least squares, residual, figure and GIF
- [ ] Sensor positions measured on the specimen
- [ ] Validation with pencil-lead breaks
- [ ] Measured velocity
- [ ] Arrival picking on waveforms

---

# src/ — Code source

> ⚠️ **Les modules présentés ici sont une démo 2D, volontairement.** Le code de recherche 3D n'est pas publié, pour protéger le travail. Rien ici ne reproduit les résultats de recherche. Voir [la démo](../demo/README.md).

| Fichier | Rôle dans le projet de recherche | Version publique |
|---|---|---|
| `tdoa_equations_sympy.py` | Dérivation symbolique des équations 3D | Non publié |
| `data_loading.py` | Charger les hits exportés du système d'acquisition | Démo 2D (hits simulés) |
| `hit_grouping.py` | Regrouper les hits d'un même événement (groupes à 6, 5 et 4 capteurs) | Démo 2D (simplifiée) |
| `tdoa_solver.py` | Localiser chaque événement | Démo 2D (simplifiée) |
| `quality_score.py` | Résidu et classe de qualité de chaque événement localisé | Démo 2D (résidu, trois classes) |
| `ae_analysis.py` | Paramètres d'émission acoustique et carte temps-fréquence | Démo 2D (salves simulées, spectrogramme) |
| `plots.py` | Cartes de localisation 3D et figures des paramètres d'émission acoustique | Démo 2D (carte, carte par classe et GIF) |

## Interface de la démo
- **Entrée :** hits simulés (temps d'arrivée en µs, voie), coordonnées des capteurs, vitesse.
- **Sortie :** une position 2D, un résidu (µs) et une classe (A, B ou C) par événement.
- **Conventions :** longueurs en cm, origine à un coin de la plaque.
- **Dépendances :** NumPy, SciPy, Matplotlib.

## Ce que la démo vérifie
Sans bruit, le solveur doit retrouver chaque source simulée à moins de 1 mm.

## Feuille de route
- [x] Démo 2D : hits, regroupement, moindres carrés, résidu, figure et GIF
- [ ] Positions des capteurs mesurées sur l'éprouvette
- [ ] Validation par cassures de mine
- [ ] Vitesse mesurée
- [ ] Pointé des arrivées sur les formes d'onde
