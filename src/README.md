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
| `plots.py` | 3D localization maps and acoustic emission parameter plots | 2D demo (map with ellipses, GIF, error versus noise) |

## Demo interface
- **Input:** simulated hits (arrival time in µs, channel) and sensor coordinates. The velocity and the delays are not given.
- **Output:** velocity, channel delays, then one 2D position, one 95 % ellipse and one class (A, B or C) per event.
- **Conventions:** lengths in cm, origin at a corner of the plate.
- **Dependencies:** NumPy, SciPy, Matplotlib.

## What the demo checks
- Without noise, the velocity, the delays and each source (to within 1 mm) must be recovered.
- With noise, the 95 % ellipses must contain the true source in 90 to 99 % of the events.
- Class A events must be more accurate than class C events.

## Roadmap
- [x] 2D demo: hits, grouping, least squares, figure and GIF
- [x] Channel delays and velocity estimated from the events
- [x] Monte Carlo uncertainty and quality classes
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
| `calibration.py` | Estimer le retard de chaque voie et la vitesse des ondes | Démo 2D (ajustement conjoint robuste) |
| `tdoa_solver.py` | Localiser chaque événement | Démo 2D (instant d'émission inconnu, plusieurs départs) |
| `uncertainty.py` | Incertitude de chaque position | Démo 2D (Monte-Carlo, ellipses à 95 %) |
| `quality_score.py` | Classe de qualité de chaque événement localisé | Démo 2D (résidu, ellipse, nombre de capteurs) |
| `ae_analysis.py` | Paramètres d'émission acoustique et carte temps-fréquence | Démo 2D (salves simulées, spectrogramme) |
| `plots.py` | Cartes de localisation 3D et figures des paramètres d'émission acoustique | Démo 2D (carte avec ellipses, GIF, erreur selon le bruit) |

## Interface de la démo
- **Entrée :** hits simulés (temps d'arrivée en µs, voie) et coordonnées des capteurs. La vitesse et les retards ne sont pas fournis.
- **Sortie :** vitesse, retards de voie, puis une position 2D, une ellipse à 95 % et une classe (A, B ou C) par événement.
- **Conventions :** longueurs en cm, origine à un coin de la plaque.
- **Dépendances :** NumPy, SciPy, Matplotlib.

## Ce que la démo vérifie
- Sans bruit, la vitesse, les retards et chaque source (à moins de 1 mm) doivent être retrouvés.
- Avec bruit, les ellipses à 95 % doivent contenir la vraie source pour 90 à 99 % des événements.
- Les événements de classe A doivent être plus précis que ceux de classe C.

## Feuille de route
- [x] Démo 2D : hits, regroupement, moindres carrés, figure et GIF
- [x] Retards de voie et vitesse estimés sur les événements
- [x] Incertitude par Monte-Carlo et classes de qualité
- [ ] Positions des capteurs mesurées sur l'éprouvette
- [ ] Validation par cassures de mine
- [ ] Vitesse mesurée
- [ ] Pointé des arrivées sur les formes d'onde
