# src/ — Source code

🇫🇷 [Version française plus bas](#src--code-source)

> **Status: source code to be added in a later release.** This folder currently contains `[only this file / this file and tdoa_equations_sympy.py]`. Nothing here can reproduce the results of the report yet.

## Current content

| File | Purpose | Status |
|---|---|---|
| `tdoa_equations_sympy.py` | Symbolic derivation of the TDOA triangulation equations for a cuboid sensor network (Annex A of the report) | `[Included as printed in the report, not re-run / Not included yet]` |
| `data_loading.py` | Load the hits exported from the Mistras acquisition | Planned |
| `hit_grouping.py` | Group the hits of one event (±1 ms window; 6-, 5- and 4-sensor groups) | Planned |
| `tdoa_solver.py` | Solve the triangulation system for each event | Planned |
| `quality_score.py` | Residual-based quality score per located event | Planned |
| `plots.py` | 3D localization maps and acoustic emission parameter plots | Planned |

## About `tdoa_equations_sympy.py`

This script is the code of Annex A, kept as written for the report. It derives the equations symbolically; it is **not** the complete localization pipeline. Known points to be checked before relying on it: sign conventions for the sensor coordinates, and the exact form of the simplified equations as printed in the report.

## Planned interface (subject to change)

- **Input:** table of hits (channel, arrival time, acoustic emission parameters `[exact columns to specify]`), sensor coordinates, wave velocity.
- **Output:** one row per located event: position (x, y, z), number of sensors used (4, 5 or 6), quality score.
- **Conventions:** time in `[s]`, lengths in `[cm]`, reference frame `[origin and axes to specify]`.
- **Planned dependencies:** NumPy, SciPy, SymPy, pandas, Matplotlib.

## Planned validation

1. **Synthetic test:** generate arrival times from a known source position, with a given velocity and added timing noise, then check that the solver recovers the position and measure the error against the noise level.
2. **Sensitivity:** error versus velocity error, timing noise and sensor-position error.
3. **Real data:** compare the located events with the crack observed after the test (see the report).

## Roadmap

- [ ] Add the symbolic derivation (Annex A) to this folder
- [ ] Hit loading and event grouping
- [ ] Triangulation solver and quality score
- [ ] Synthetic validation test
- [ ] Localization figures regenerated from code
- [ ] Optional: probabilistic handling of uncertainties; machine learning only if it beats the analytical baseline on a held-out specimen

---

# src/ — Code source

> **Statut : code source à ajouter dans une version ultérieure.** Ce dossier contient actuellement `[uniquement ce fichier / ce fichier et tdoa_equations_sympy.py]`. Rien ici ne permet encore de reproduire les résultats du rapport.

## Contenu actuel

| Fichier | Rôle | Statut |
|---|---|---|
| `tdoa_equations_sympy.py` | Dérivation symbolique des équations de triangulation TDOA pour un réseau de capteurs cuboïde (annexe A du rapport) | `[Inclus tel qu'imprimé dans le rapport, non réexécuté / Pas encore inclus]` |
| `data_loading.py` | Charger les hits exportés depuis l'acquisition Mistras | Prévu |
| `hit_grouping.py` | Regrouper les hits d'un même événement (fenêtre ±1 ms ; groupes à 6, 5 et 4 capteurs) | Prévu |
| `tdoa_solver.py` | Résoudre le système de triangulation pour chaque événement | Prévu |
| `quality_score.py` | Score de qualité fondé sur les résidus, par événement localisé | Prévu |
| `plots.py` | Cartes de localisation 3D et figures des paramètres d'émission acoustique | Prévu |

## À propos de `tdoa_equations_sympy.py`

Ce script est le code de l'annexe A, conservé tel qu'écrit pour le rapport. Il dérive les équations en calcul symbolique ; ce n'est **pas** la chaîne de localisation complète. Points à vérifier avant de s'y fier : conventions de signe des coordonnées des capteurs, et forme exacte des équations simplifiées telles qu'imprimées dans le rapport.

## Interface prévue (susceptible de changer)

- **Entrée :** tableau de hits (voie, temps d'arrivée, paramètres d'émission acoustique `[colonnes exactes à préciser]`), coordonnées des capteurs, vitesse des ondes.
- **Sortie :** une ligne par événement localisé : position (x, y, z), nombre de capteurs utilisés (4, 5 ou 6), score de qualité.
- **Conventions :** temps en `[s]`, longueurs en `[cm]`, repère `[origine et axes à préciser]`.
- **Dépendances prévues :** NumPy, SciPy, SymPy, pandas, Matplotlib.

## Validation prévue

1. **Test synthétique :** générer des temps d'arrivée à partir d'une position de source connue, avec une vitesse donnée et un bruit de temps ajouté, puis vérifier que le solveur retrouve la position et mesurer l'erreur en fonction du bruit.
2. **Sensibilité :** erreur en fonction de l'erreur de vitesse, du bruit de temps et de l'erreur de position des capteurs.
3. **Données réelles :** comparaison des événements localisés avec la fissure observée après l'essai (voir le rapport).

## Feuille de route

- [ ] Ajouter la dérivation symbolique (annexe A) à ce dossier
- [ ] Chargement des hits et regroupement des événements
- [ ] Solveur de triangulation et score de qualité
- [ ] Test de validation synthétique
- [ ] Figures de localisation régénérées par le code
- [ ] Optionnel : traitement probabiliste des incertitudes ; machine learning seulement s'il bat la méthode analytique sur une éprouvette de test
