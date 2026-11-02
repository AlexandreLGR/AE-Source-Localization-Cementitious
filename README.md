🇫🇷 [Lire en français](README.fr.md)

# Acoustic emission source localization in concrete (TDOA triangulation)

> **Status:** report and figures published. **Source code to be added in a later release.** Until then, the results are those documented in the report and cannot be re-run from this repository.

📄 **Report (in French):** [docs/report_fr.pdf](docs/report_fr.pdf)

Localization of microcracking events in a concrete prism loaded to failure, from acoustic emission recorded by a six-sensor piezoelectric array. Analytical 3D triangulation for a cuboid sensor network, implemented in Python (symbolic derivation in Annex A of the report).

> Master's research project (M1 Acoustics and Vibration, Le Mans Université), carried out in support of a doctoral candidate. Supervisors: `[names, with their agreement]`.

## At a glance
| | |
|---|---|
| Problem | Locate microcracks in concrete from arrival-time differences, with a transparent algorithm instead of a proprietary black box |
| Method | Hit grouping, arrival-time differences, analytical 3D triangulation (after Dong et al., 2015), residual-based quality score |
| Evidence | Located events compared with the crack observed after the test: 10.1 cm (lower face) and 11.2 cm (upper face) |
| Skills shown | Acoustic emission, signal analysis, wave propagation in heterogeneous media, symbolic derivation, validation |

## Problem
Microcracks in concrete release elastic waves. Can their position be recovered from arrival-time differences using a fully controlled algorithm?

## Physical background
- Concrete is heterogeneous (aggregates, cement paste, interfacial zones, pores): waves are dispersive, attenuated and scattered beyond a few centimetres.
- Acoustic emission is passive: the sensors only record waves emitted when the specimen is loaded.
- Arrival times at several sensors, with a propagation velocity, constrain the source position. The velocity assumption is the main source of uncertainty.

## Mathematical model
For a source at (x, y, z) and sensor i at (x_i, y_i, z_i):

$$\sqrt{(x_i-x)^2+(y_i-y)^2+(z_i-z)^2}=v\,(t_i-t_0)$$

Taking the first-arriving sensor as reference and differencing the equations removes the unknown emission time t_0. The system is solved analytically for a cuboid network following Dong et al. (2015), derived symbolically with SymPy (Annex A of the report). Velocity: `[measured: how / assumed: 3500 m/s]`.

## Data
- Specimen B22: concrete prism, 20.4 × 4.0 × 4.0 cm (CEM II, w/c = 0.5, rolled siliceous aggregates 4–16 mm, sand 0/4 mm).
- Loading: `[three-point bending / uniaxial compression]`, hydraulic press, failure at 1800 N.
- Sensors: 6 × Micro80 (Mistras), 200–900 kHz, Salol couplant, placed 1 or 3 cm from the edges on the front and back faces.
- Acquisition: Mistras system, threshold 40 dB, hit duration up to 102.4 µs, sampling frequency `[VERIFIED VALUE]`.
- Events: `[N]` hits, `[N]` located events (6-sensor: `[N]`, 5-sensor: `[N]`, 4-sensor: `[N]`).
- The raw data are not in this repository `[reason]`.

## Signal processing
1. Hit export (Mistras) and grouping of the hits of one event: ±1 ms window, split by number of detecting sensors (6, 5, 4; fewer than 4 rejected).
2. Arrival-time differences: `[method: threshold crossing from Mistras / cross-correlation]`.
3. Triangulation and per-event quality score.
4. Classical acoustic emission parameters (amplitude, duration, rise time, energy, average frequency, RA), RA–average frequency plots and a continuous wavelet transform to separate friction/shear-type from tensile-type events. They support the interpretation but are not used by the localization itself.

## Validation
- **Quality score:** residual between measured arrival-time differences and those predicted by the geometric model, in `[unit]`; lower means a more consistent solution.
- **Post-test comparison:** the crack observed after the test lies at 10.1 cm (lower face) and 11.2 cm (upper face) along the specimen; the located events are compared with it in `[figure/table of the report]`.

## Results
- Located events cluster around the observed fracture zone `[distance, in mm/cm, with the reference frame stated]`.
- Using 4- and 5-sensor events, in addition to 6-sensor events, reveals internal sources that the 6-sensor-only set misses.
- Residual-based dispersion: `[value ± ..., what it measures]` (not a ground-truth accuracy).

![Localization, 6-sensor events](figures/localization_6_sensors.png)
![Localization, all events](figures/localization_all.png)

## Limitations
- Single specimen analysed (B22); no statistics across specimens.
- No ground-truth source positions (no pencil-lead / Hsu-Nielsen calibration): accuracy is inferred from residuals and one post-test observation.
- Propagation velocity `[assumed/measured]`; concrete is dispersive, so a single velocity is an approximation.
- Timing resolution of about 1 µs corresponds to roughly 3.5 mm at 3500 m/s.
- Coordinates and units: `[reference frame stated here]`.

## What this project does not do
No beamforming on these data, no machine learning. The method is deliberately analytical.

## Industrial relevance
Passive monitoring of concrete structures (civil engineering, nuclear, aerospace), where a transparent localization algorithm can be validated, audited and embedded in a monitoring chain, unlike proprietary software.

## Code
Not yet available. Annex A of the report contains the symbolic derivation of the equations `[also provided in src/tdoa_equations_sympy.py]`. Planned: hit loading, hit grouping, triangulation solver, quality score, plots.

## Future work
- Publish the source code.
- Velocity calibration with Hsu-Nielsen sources, to get a ground-truth error.
- Probabilistic (Bayesian) handling of arrival-time and velocity uncertainty.
- Machine learning only if it beats the analytical baseline on a held-out specimen.

## References
Dong et al. (2015), Trans. Nonferrous Met. Soc. China 25(1), 293-302. Grosse & Ohtsu (2008), *Acoustic Emission Testing*. Full list in the report.

## Author
Alexandre Laguerre. LinkedIn: `[URL]`
