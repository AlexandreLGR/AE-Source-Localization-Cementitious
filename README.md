🇫🇷 [Lire en français](README.fr.md)
# Acoustic emission source localization in concrete (TDOA triangulation)

Localization of microcracking events in a concrete prism loaded to failure, from acoustic emission (AE) recorded by a six-sensor piezoelectric array. Python implementation of an analytical 3D triangulation for a cuboid sensor network.

> Master's research project (M1 Acoustics and Vibration, Le Mans Université). Supervisors: `[names, with their agreement]`.

## Problem
Microcracks in concrete release elastic waves. Can their position be recovered from arrival-time differences, using a transparent, fully controlled algorithm rather than a proprietary black-box tool?

## Physical background
- Concrete is heterogeneous (aggregates, cement paste, interfacial zones, pores): waves are dispersive, attenuated and scattered beyond a few centimetres.
- AE is passive: the sensors only record waves emitted when the specimen is loaded.
- Arrival times at several sensors, together with a propagation velocity, constrain the source position. The velocity assumption is the main source of uncertainty.

## Mathematical model
For a source at (x, y, z) and sensor i at (x_i, y_i, z_i):

$$\sqrt{(x_i-x)^2+(y_i-y)^2+(z_i-z)^2}=v\,(t_i-t_0)$$

Taking the first-arriving sensor as reference and differencing the equations removes the unknown emission time t_0. The system is solved analytically for a cuboid network following Dong et al. (2015), derived symbolically with SymPy (see `src/tdoa_solver.py`). Velocity: `[measured: how / assumed: 3500 m/s]`.

## Dataset
- Specimen B22: concrete prism, 20.4 × 4.0 × 4.0 cm (CEM II, w/c = 0.5, rolled siliceous aggregates 4–16 mm, sand 0/4 mm).
- Loading: `[three-point bending / uniaxial compression]`, hydraulic press, failure at 1800 N.
- Sensors: 6 × Micro80 (Mistras), 200–900 kHz, Salol couplant, placed 1 or 3 cm from the edges on the front and back faces.
- Acquisition: Mistras system, threshold 40 dB, hit duration up to 102.4 µs, sampling frequency `[VERIFIED VALUE]`.
- Events: `[N]` hits, `[N]` located events (6-sensor: `[N]`, 5-sensor: `[N]`, 4-sensor: `[N]`).
- Data availability: see `data/README.md` `[raw data published / not published: reason]`.

## Signal processing
1. Export of hits (`.pridb`/`.tradb` converted in Mistras) and loading in Python.
2. Grouping of hits belonging to one event: ±1 ms window, then split by number of detecting sensors (6, 5, 4; fewer than 4 rejected).
3. Arrival-time differences: `[method: threshold crossing from Mistras / cross-correlation]`.
4. Triangulation and per-event quality score.

## Feature engineering
Classical AE parameters were computed per hit (amplitude, duration, rise time, energy, average frequency, RA = rise time / amplitude). RA–average frequency plots and a continuous wavelet transform were used to separate friction/shear-type from tensile-type events. They support the interpretation but are not used by the localization itself.

## Validation
- **Quality score:** residual between measured arrival-time differences and those predicted by the geometric model, in `[unit]`; lower means a more consistent solution.
- **Post-test comparison:** the crack observed after the test lies at 10.1 cm (lower face) and 11.2 cm (upper face) along the specimen. The located events are compared with it in `[figure / table]`.

## Results
- Located events cluster around the observed fracture zone `[distance from the observed crack, in mm/cm, with the reference frame stated]`.
- Using 4- and 5-sensor events, in addition to 6-sensor events, reveals internal sources that the 6-sensor-only set misses.
- Residual-based dispersion: `[value ± ..., what it measures]` (this is not a ground-truth accuracy).

![Localization, 6-sensor events](figures/localization_6_sensors.png)
![Localization, all events](figures/localization_all.png)

## Limitations
- Single specimen analysed (B22); no statistics across specimens.
- No ground-truth source positions (no pencil-lead / Hsu-Nielsen calibration): accuracy is inferred from residuals and one post-test observation.
- Propagation velocity `[assumed/measured]`; concrete is heterogeneous and dispersive, so a single velocity is an approximation.
- Timing resolution of about 1 µs corresponds to roughly 3.5 mm at 3500 m/s.
- Coordinates and units: `[reference frame stated here]`.

## What this project does not do
No beamforming on these data, and no machine learning. The method is deliberately analytical.

## Industrial relevance
Passive monitoring of concrete structures (civil engineering, nuclear, aerospace), where a transparent localization algorithm can be validated, audited and embedded in a monitoring chain, unlike proprietary software.

## Future work
- Velocity calibration with Hsu-Nielsen sources, to get a ground-truth error.
- Probabilistic (Bayesian) handling of arrival-time and velocity uncertainty.
- Machine learning only if it beats the analytical baseline on a held-out specimen: robustness to picking error, fewer false localizations.

## Repository and reproducibility
`pip install -r requirements.txt`, then `python -m src.run_localization --input data/...` `[adapt to the real entry point]`.

## References
Dong et al. (2015), Trans. Nonferrous Met. Soc. China 25(1), 293-302. Grosse & Ohtsu (2008), *Acoustic Emission Testing*. Full list in `docs/report.pdf`.

## Author
Alexandre Laguerre. LinkedIn: `[URL]`
