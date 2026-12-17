🇫🇷 [Lire en français](README.fr.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Concrete/actions/workflows/demo.yml)

# Locating acoustic emission sources in a cementitious composite (TDOA)

> ⚠️ The code and demo presented here are in 2D. That is on purpose: the research work is in 3D and is not released. The 3D animation below only contains synthetic data.
>
> The results were reworked in 2026 with new code. Their accuracy could not be measured, for lack of sources at known positions.

![2D demo on simulated data, not research results](demo/demo_2d.gif)

*The 2D demo, on simulated data. These are not the research results.*

![Synthetic 3D animation: simulated crack, 6 sensors](demo/demo_3d_simulated.gif)

*A 3D animation as an illustration: the sources are drawn at random and the sensor layout is generic. No research data, and the 3D code is not published.*

Here is what sets the two apart:

| | Research work | Public demo |
|---|---|---|
| Geometry | 3D, prismatic specimen, 6 sensors | 2D plate, 4 sensors |
| Data | A real test, taken to failure | Simulated |
| Localization | 3D least squares, channel delays corrected, velocity estimated from the data, quality classes | Generic least squares, three quality classes |
| AE analysis | Hit parameters, RA–average frequency plane, wavelet transform | Same plots on simulated bursts (spectrogram instead of wavelets) |

> This is a Master's research project (M1 Acoustics and Vibration, Le Mans Université). The test was run in 2025.

## At a glance
| | |
|---|---|
| Problem | Find where waves start inside a cementitious specimen, from the differences in their arrival times |
| Method | Hit grouping, delay correction, 3D multilateration, quality classification |
| Main result | 990 sources located. Late in the test, activity concentrates where the crack was observed |
| Skills involved | Acoustic emission, signal analysis, wave propagation in heterogeneous media, inverse problems, quality assessment |

## Problem
When a cementitious material gets damaged, it releases small elastic waves. The question is whether their starting point can be recovered from arrival-time differences, with an algorithm that is fully understood from end to end, and above all how far each position can be trusted.

## Physical background
This material is anything but uniform: aggregates, cement paste, interfacial zones and pores disperse, attenuate and scatter the waves. Acoustic emission is passive, so the sensors only listen to what the specimen emits under load. Wavelengths are of the same order as the 40 mm section, which means that assuming a straight path at a single velocity remains an approximation.

## Mathematical model
For a source at position p, emitting at time t_e, and a sensor i placed at s_i:

$$\lVert \mathbf{s}_i - \mathbf{p} \rVert = v\,(t_i - t_e)$$

There are four unknowns (x, y, z, t_e). With five or six sensors, there is some slack left to check the solution. With four, the residual is zero by construction and says nothing about quality.

## Data
- Specimen B22: a 20 × 4 × 4 cm prism of cementitious composite (not pure concrete).
- Three-point bending to failure, with a maximum load of 1800 N.
- Six Micro80 sensors (Mistras), three on the front face and three on the back face.
- Waveforms sampled at 1 MHz. The raw data are not in this repository.

## Signal processing
1. Hits are grouped into events seen by 4, 5 or 6 sensors.
2. Each channel triggers with its own delay. It is estimated from the data, then corrected.
3. The wave velocity is also estimated from the data: about 2500 m/s, though it moves with the settings (2400 to 3400 m/s).
4. Each source is located by least squares, from several starting points, inside the specimen.
5. Each source gets a quality class based on several consistency indicators.

## Results
| Events | Count |
|---|---|
| Hit groups | 2152 (649 with 4 sensors, 1073 with 5, 430 with 6) |
| Located sources | 990 |
| Class A, reliable | 31 |
| Class B, correct | 16 |
| Class C, doubtful | 943 |

Early in the test, activity spreads over x ≈ 7.5 to 11.6 cm. It then narrows to x ≈ 10.1 to 10.7 cm. On the photographs, the crack lies at about 10.3 to 10.8 cm. For class A and B sources, the precision is estimated at about 1 to 2 cm.

## Validation
The match with the crack is reassuring, but it is not an independent validation. The settings were tuned on this very specimen, and no source at a known position was recorded.

## Limitations
- A single specimen, so no statistics.
- The vast majority of sources are classed doubtful.
- Height is poorly determined because of where the sensors are.
- Their positions come from a sketch of the setup and were not all measured again.
- The force curve is not synchronised with the acoustic emission.

## What this project does not do
There is no beamforming and no machine learning, and the method is nothing new. The aim is to apply known methods and observe where they reach their limits on real data.

## Industrial relevance
Acoustic emission localization is used to monitor concrete structures. This study of one laboratory specimen does **not** demonstrate that capability.

## Code
The 3D research code is not published. [`src/`](src/README.md) follows the same pipeline as a **2D demo version** ([how to run it](demo/README.md)).

![2D demo on simulated data: true and estimated positions](demo/demo_2d.png)

Here is how the position error grows with timing noise (2D demo, 300 simulated sources per level):

![2D demo: position error versus arrival-time noise](demo/demo_2d_noise.png)

## Future work
- Calibrate with pencil-lead (Hsu-Nielsen) breaks, to finally measure the actual error.
- Measure the sensor positions and the wave velocity on the specimen.
- Pick arrivals again on the waveforms.
- Synchronise force and acoustic emission, then test several specimens.

## References
Grosse & Ohtsu (2008), *Acoustic Emission Testing*, Springer.

## Author
Alexandre Laguerre · [LinkedIn](https://www.linkedin.com/in/alexandrelaguerre/)

© 2026 Alexandre Laguerre. All rights reserved: no reuse without written permission.
