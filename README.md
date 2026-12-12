🇫🇷 [Lire en français](README.fr.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml)

# Acoustic emission source localization in concrete (TDOA)

> ⚠️ **The public code and demo are deliberately in 2D, to protect the research work, which is in 3D. The 3D animation below uses synthetic data only.**
>
> **Research results reworked in 2026 with new code.** Accuracy has not been measured against sources at known positions.

![2D demo on simulated data, not research results](demo/demo_2d.gif)

*2D demo, simulated data. These are not the results of the research work.*

![Synthetic 3D animation: simulated crack, 6 sensors](demo/demo_3d_simulated.gif)

*Synthetic 3D animation: random simulated sources, generic sensor layout. Not research data, and the 3D code is not published.*

| | Research work | Public demo |
|---|---|---|
| Geometry | **3D**, prismatic specimen, 6 sensors | 2D plate, 4 sensors |
| Data | **Real test**, specimen loaded to failure | Simulated |
| Localization | **3D least squares with channel delay correction, velocity estimated from the data, quality classes** | Generic least squares |
| AE analysis | **Hit parameters, RA–average frequency plane, wavelet transform** | None |

> Master's research project (M1 Acoustics and Vibration, Le Mans Université). Test in 2025, results reworked in 2026.

## At a glance
| | |
|---|---|
| Problem | Locate acoustic emission sources in a cementitious specimen from arrival-time differences, with a transparent algorithm |
| Method | Hit grouping, delay correction, 3D multilateration, quality classification |
| Main result | 990 sources located; late-test activity concentrates where the crack was observed |
| Skills shown | Acoustic emission, signal analysis, wave propagation in heterogeneous media, inverse problems, quality assessment |

## Problem
Damage in a cementitious material releases elastic waves. Can the position of their sources be recovered from arrival-time differences with a fully controlled algorithm, and how far can each position be trusted?

## Physical background
- The material is heterogeneous (aggregates, cement paste, interfacial zones, pores): waves are dispersive, attenuated and scattered.
- Acoustic emission is passive: the sensors only record waves emitted when the specimen is loaded.
- Wavelengths are comparable to the 40 mm section, so a straight path at a single velocity is an approximation.

## Mathematical model
For a source at position p, emitting at time t_e, and sensor i at s_i:

$$\lVert \mathbf{s}_i - \mathbf{p} \rVert = v\,(t_i - t_e)$$

There are four unknowns (x, y, z, t_e). Six or five sensors leave redundancy to check a solution; with four sensors the residual is zero by construction and says nothing about quality.

## Data
- Specimen B22: 20 × 4 × 4 cm prism, cementitious composite (not pure concrete).
- Loading: three-point bending to failure, maximum load 1800 N.
- Sensors: 6 × Micro80 (Mistras), three on the front face and three on the back face.
- Waveforms sampled at 1 MHz. The raw data are not in this repository.

## Signal processing
1. Hits are grouped into events seen by 4, 5 or 6 sensors.
2. The systematic trigger delay of each channel is estimated from the data and corrected.
3. The effective wave velocity is estimated from the data: about 2500 m/s, sensitive to the settings (2400 to 3400 m/s).
4. Each source is located by least squares from several starting points, inside the specimen.
5. Each source receives a quality class from several consistency indicators.

## Results
| Events | Count |
|---|---|
| Hit groups | 2152 (649 with 4 sensors, 1073 with 5, 430 with 6) |
| Located sources | 990 |
| Class A, reliable | 31 |
| Class B, correct | 16 |
| Class C, doubtful | 943 |

- Early activity spreads over x ≈ 7.5 to 11.6 cm and narrows to x ≈ 10.1 to 10.7 cm at the end of the test.
- The crack seen on photographs lies at about 10.3 to 10.8 cm.
- Estimated precision of class A and B sources: about 1 to 2 cm.

## Validation
The agreement with the crack is a consistency check, not an independent validation: the settings were tuned on this specimen and no source at a known position was recorded.

## Limitations
- Single specimen, no statistics.
- Most sources are classed doubtful.
- Height is poorly determined, because of where the sensors are.
- Sensor positions come from a sketch of the setup and were not all measured again.
- No force curve synchronised with the acoustic emission.

## What this project does not do
No beamforming, no machine learning. It is not a new method: it implements established methods and assesses their limits on real data.

## Industrial relevance
Acoustic emission localization is used to monitor concrete structures. This project does **not** demonstrate that capability: it is a study on one laboratory specimen.

## Code
The 3D research code is not published. [`src/`](src/README.md) follows the same pipeline in a **2D demo version** ([how to run it](demo/README.md)).

![2D demo on simulated data: true and estimated positions](demo/demo_2d.png)

How the position error grows with timing noise (2D demo, 300 simulated sources per level):

![2D demo: position error versus arrival-time noise](demo/demo_2d_noise.png)

## Future work
- Calibrate with pencil-lead (Hsu-Nielsen) breaks to measure the actual error.
- Measure the sensor positions and the wave velocity on the specimen.
- Pick arrivals again on the waveforms.
- Synchronise force and acoustic emission, and test several specimens.

## References
Grosse & Ohtsu (2008), *Acoustic Emission Testing*, Springer.

## AI assistance
The 2026 rework of the code and results was done with the assistance of an AI (Claude).

## Author
Alexandre Laguerre · [LinkedIn](https://www.linkedin.com/in/alexandrelaguerre/)

© 2026 Alexandre Laguerre. All rights reserved: no reuse without written permission.
