# src/ — Source code

🇫🇷 [Version française plus bas](#src--code-source)

> ⚠️ **The modules here are a 2D demo, on purpose.** The 3D research code is not published, to protect the work. Nothing here reproduces the research results. See [the demo](../demo/README.md).

| File | Role in the research project | Public version |
|---|---|---|
| `tdoa_equations_sympy.py` | Symbolic derivation of the 3D equations | Not published |
| `data_loading.py` | Load the hits exported from the acquisition system | 2D demo (simulated hits) |
| `hit_grouping.py` | Group the hits of one event (6-, 5- and 4-sensor groups) | 2D demo (simplified) |
| `calibration.py` | Estimate the trigger delay of each channel and the wave velocity | 2D demo (joint robust fit) |
| `tdoa_solver.py` | Locate each event | 2D demo (emission time as an unknown, several starts) |
| `uncertainty.py` | Uncertainty of each position | 2D demo (Monte Carlo, 95 % ellipses) |
| `quality_score.py` | Quality class of each located event | 2D demo (residual, ellipse, number of sensors) |
| `ae_analysis.py` | Acoustic emission parameters and time-frequency map | 2D demo (simulated bursts, spectrogram) |
| `plots.py` | 3D localization maps and acoustic emission parameter plots | 2D demo (map with ellipses, GIF, error studies, picking) |
| `error_map.py` | Not part of the research project | 2D demo (expected error for a sensor layout) |
| `picking.py` | Date the start of each wave (trial, not used for the results) | 2D demo (fixed threshold and AIC) |

## Demo interface
- **Input:** simulated hits (arrival time in µs, channel) and sensor coordinates. The velocity and the delays are not given.
- **Output:** velocity, channel delays, then one 2D position, one 95 % ellipse and one class (A, B or C) per event.
- **Conventions:** lengths in cm, origin at a corner of the plate.
- **Dependencies:** NumPy, SciPy, Matplotlib.

## What the tests check
The tests are in `tests/` and run on GitHub with each push.

- Without noise, the velocity, the delays and each source (to within 1 mm) must be recovered.
- With noise, the 95 % ellipses must contain the true source in at least 88 % of the events (200 events).
- Class A events must be more accurate than class C events.
- The error map must match the errors of 1000 simulated locations, to within 10 %.
- AIC picking must be closer to the true start than the threshold.

## Roadmap
- [x] 2D demo: hits, grouping, least squares, figure and GIF
- [x] Channel delays and velocity estimated from the events
- [x] Monte Carlo uncertainty and quality classes
- [x] Sensor layout, sensor position error and AIC picking, on simulated data
- [ ] Sensor positions measured on the specimen
- [ ] Validation with pencil-lead breaks
- [ ] Measured velocity
- [ ] Arrival picking on measured waveforms

---

# src/ — Code source

> ⚠️ **Les modules présentés ici sont une démo 2D, volontairement.** Le code de recherche 3D n'est pas publié, pour protéger le travail. Rien ici ne reproduit les résultats de recherche. Voir [la démo](../demo/README.md).

| Fichier | Rôle dans le projet de recherche | Version publique |
|---|---|---|
| `tdoa_equations_sympy.py` | Dérivation symbolique des équations 3D | Non publié |
| `data_loading.py` | Charger les hits exportés du système d'acquisition | Démo 2D (hits simulés) |
| `hit_grouping.py` | Regrouper les hits d'un même événement (groupes à 6, 5 et 4 capteurs) | Démo 2D (simplifiée) |
| `calibration.py` | Estimer le retard de chaque voie et la vitesse des ondes | Démo 2D (ajustement conjoint robuste) |
| `tdoa_solver.py` | Localiser chaque événement | Démo 2D (instant d'émission inconnu, plusieurs départs) |
| `uncertainty.py` | Incertitude de chaque position | Démo 2D (Monte-Carlo, ellipses à 95 %) |
| `quality_score.py` | Classe de qualité de chaque événement localisé | Démo 2D (résidu, ellipse, nombre de capteurs) |
| `ae_analysis.py` | Paramètres d'émission acoustique et carte temps-fréquence | Démo 2D (salves simulées, spectrogramme) |
| `plots.py` | Cartes de localisation 3D et figures des paramètres d'émission acoustique | Démo 2D (carte avec ellipses, GIF, études d'erreur, pointé) |
| `error_map.py` | Absent du projet de recherche | Démo 2D (erreur attendue pour une disposition de capteurs) |
| `picking.py` | Dater le début de chaque onde (essai, non utilisé pour les résultats) | Démo 2D (seuil fixe et AIC) |

## Interface de la démo
- **Entrée :** hits simulés (temps d'arrivée en µs, voie) et coordonnées des capteurs. La vitesse et les retards ne sont pas fournis.
- **Sortie :** vitesse, retards de voie, puis une position 2D, une ellipse à 95 % et une classe (A, B ou C) par événement.
- **Conventions :** longueurs en cm, origine à un coin de la plaque.
- **Dépendances :** NumPy, SciPy, Matplotlib.

## Ce que les tests vérifient
Les tests sont dans `tests/` et tournent sur GitHub à chaque envoi.

- Sans bruit, la vitesse, les retards et chaque source (à moins de 1 mm) doivent être retrouvés.
- Avec bruit, les ellipses à 95 % doivent contenir la vraie source pour au moins 88 % des événements (200 événements).
- Les événements de classe A doivent être plus précis que ceux de classe C.
- La carte d'erreur doit correspondre aux erreurs de 1000 localisations simulées, à 10 % près.
- Le pointé AIC doit être plus proche du vrai début que le seuil.

## Feuille de route
- [x] Démo 2D : hits, regroupement, moindres carrés, figure et GIF
- [x] Retards de voie et vitesse estimés sur les événements
- [x] Incertitude par Monte-Carlo et classes de qualité
- [x] Placement des capteurs, erreur sur leur position et pointé AIC, sur données simulées
- [ ] Positions des capteurs mesurées sur l'éprouvette
- [ ] Validation par cassures de mine
- [ ] Vitesse mesurée
- [ ] Pointé des arrivées sur les formes d'onde mesurées
