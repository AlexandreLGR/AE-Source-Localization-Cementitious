🇫🇷 [Lire en français](README.fr.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml)

# Locating acoustic emission sources in a cementitious composite (TDOA)

**3D localization of acoustic emission sources in a cementitious specimen under bending: one real test taken to failure, recorded by 6 sensors.** Out of 1175 located sources, the 188 most reliable gather around x = 11.6 cm, about 1 cm from the observed crack (10.3 to 10.8 cm), and move closer to it late in the test. The remaining offset is systematic: the exact sensor positions and the channel delays are its most likely causes. A public 2D demo runs the same pipeline on simulated data.

![2D demo: true sources, estimated positions and 95 % uncertainty ellipses](demo/demo_2d.png)

*The 2D demo, on simulated data: each source comes with its 95 % uncertainty ellipse and its quality class. These are not the research results.*

## At a glance
| | |
|---|---|
| Problem | Find where waves start inside a cementitious specimen, from the differences in their arrival times |
| Method | Hit grouping, channel delay correction, 3D multilateration, uncertainty and quality class for each source |
| Main result | 188 class A and B sources, median x at 11.6 cm, for a crack between 10.3 and 10.8 cm |
| What the demo shows | Delays and velocity recovered from the events alone, median error cut by half, uncertainties checked (96 % of the sources inside their 95 % ellipse), effect of sensor placement quantified |
| Skills involved | Acoustic emission, signal analysis, wave propagation in heterogeneous media, inverse problems, uncertainty quantification |

## What is public and what is not
The code and demo are in 2D on purpose: the research work is in 3D and its code is not released.

| | Research work | Public demo |
|---|---|---|
| Geometry | 3D, prismatic specimen, 6 sensors | 2D plate, 6 sensors |
| Data | A real test, taken to failure | Simulated |
| Localization | 3D least squares, channel delays corrected, velocity estimated from the data | 2D least squares, delays and velocity estimated from the simulated events |
| Uncertainty | Monte Carlo on arrival times and velocity, quality classes | Monte Carlo on arrival times, velocity and delays, quality classes |
| AE analysis | Hit parameters, RA–average frequency plane, wavelet transform | Same plots on simulated bursts (spectrogram instead of wavelets) |

![Synthetic 3D animation: simulated crack, 6 sensors](demo/demo_3d_simulated.gif)

*A 3D animation as an illustration: the sources are drawn at random and the sensor layout is generic. No research data.*

> This is a Master's research project (M1 Acoustics and Vibration, Le Mans Université). The test was run in 2025 and the results were reworked in 2026 with new code.

## Problem
When a cementitious material gets damaged, it releases small elastic waves. The question is whether their starting point can be recovered from arrival-time differences, with an algorithm that is fully understood from end to end, and above all how far each position can be trusted.

## Physical background
This material is anything but uniform: aggregates, cement paste, interfacial zones and pores disperse, attenuate and scatter the waves. Acoustic emission is passive, so the sensors only listen to what the specimen emits under load. Wavelengths are of the same order as the 40 mm section, which means that assuming a straight path at a single velocity remains an approximation.

## Mathematical model
For a source at position p, emitting at time t_e, and a sensor i placed at s_i:

$$\lVert \mathbf{s}_i - \mathbf{p} \rVert = v\,(t_i - t_e)$$

There are four unknowns (x, y, z, t_e). With five or six sensors, there is some slack left to check the solution. With four, the residual is zero by construction and says nothing about quality: such events are always classed doubtful.

## Data
- Specimen B22: a 20 × 4 × 4 cm prism of cementitious composite (not pure concrete).
- Three-point bending to failure, with a maximum load of 1800 N.
- Six Micro80 sensors (Mistras), three on the front face and three on the back face.
- Waveforms sampled at 1 MHz. The raw data are not in this repository.

## Signal processing
1. Hits are grouped into events seen by 4, 5 or 6 sensors.
2. Each channel triggers with its own delay. It is estimated from the data, then corrected.
3. The wave velocity is also estimated from the data: about 3200 m/s, though it moves with the settings (2400 to 3900 m/s).
4. Each source is located by least squares, from several starting points, inside the specimen.
5. Each source gets a quality class based on several consistency indicators.

## Results
| Events | Count |
|---|---|
| Hit groups | 1676 (598 with 4 sensors, 811 with 5, 267 with 6) |
| Located sources | 1175 |
| Class A, reliable | 108 |
| Class B, correct | 80 |
| Class C, doubtful | 987 |

What follows only relies on the 188 class A and B sources, 16 % of the total. The others are too uncertain to be read one by one.

| Position along the beam (x) | Classes A and B | Class C |
|---|---|---|
| Median | 11.6 cm | 12.0 cm |
| Middle half of the sources | 10.8 to 12.4 cm | 10.8 to 13.4 cm |
| Sources within 1 cm of the middle of the crack | 78 out of 188 (41 %) | 32 % |

**Are these 188 sources enough to see the crack?** No. They place the damaged zone to within 1 or 2 cm, with an offset of about 1 cm to the right. They can neither draw the crack nor tell it apart from midspan (x = 10 cm), where bending is highest.

As the test goes on, activity moves closer to the crack:

| Class A and B sources | Median x | Within 1 cm of the middle of the crack |
|---|---|---|
| First third | 12.1 cm | 27 % |
| Second third | 11.7 cm | 37 % |
| Last third | 11.2 cm | 61 % |

## Precision
For lack of a source at a known position, the actual error was not measured. What follows is a computed uncertainty.

For each of the 188 sources, the position is computed again 150 times while two inputs vary: the arrival times, with a standard deviation equal to the residual of the source (2 µs at least), and the velocity, drawn between 3200 and 3900 m/s, the two values obtained with these settings. The resulting spread gives the uncertainty.

| Direction | Median standard deviation |
|---|---|
| x, length | 0.8 cm |
| y, height | 1.0 cm |
| z, thickness | 0.7 cm |

- **Height is not determined.** Positions drawn at random over the 4 cm height would give almost the same standard deviation (1.15 cm).
- **Velocity matters little along x.** Going from 3200 to 3900 m/s moves the median by 0.4 cm.
- **Geometry and delays matter much more.** An earlier computation, with a former sensor layout that has since been dropped, a longer grouping window and other delays, kept 47 class A and B sources (with less strict class rules) with a median at 10.2 cm. That is a 1.4 cm difference, and the table above does not account for it.

## Validation
The offset of about 1 cm from the crack is larger than the statistical uncertainty of the median (± 0.2 cm), so it is systematic. The sensor positions and the channel delays are the most likely causes.

The earlier computation landed closer to the crack, but its sensor layout is no longer the one in use. Preferring it for that reason would amount to assuming the result. Only a source at a known position would make it possible to measure the actual error. The results are therefore **consistent** with the crack to within 1 or 2 cm but do not confirm it. Nor is this an independent validation: the class thresholds were tuned on this very specimen, whose crack was known.

## Limitations
- A single specimen, so no statistics.
- Arrival times drawn at random, sensor by sensor, would still give about 70 class A or B sources, against 188 for the test. Some of the sources kept may therefore be chance fits.
- 84 % of the sources are classed doubtful, and 72 % are stuck against a face of the specimen (none of class A or B).
- Height is not determined, because of where the sensors are.
- The sensor positions in use were not all measured again on the specimen. This is the main source of error identified.
- The force curve is not synchronised with the acoustic emission.

## What this project does not do
There is no beamforming and no machine learning, and the method is nothing new. The aim is to apply known methods and observe where they reach their limits on real data.

## Industrial relevance
Acoustic emission localization is used to monitor concrete structures. This study of one laboratory specimen does **not** demonstrate that capability.

## Code
[`src/`](src/README.md) holds the **2D demo version** ([how to run it](demo/README.md)). It follows the steps of the research work, rewritten for 2D:

1. **The emission time is an unknown of the fit.** All sensors therefore carry the same weight, instead of depending on the noise of a reference sensor.
2. **Channel delays and velocity are estimated from the events**, with a cost function that resists hits dated too late.
3. **Each source gets an uncertainty ellipse**, by Monte Carlo on arrival times, velocity and delays.
4. **The quality class** combines the residual, the size of the ellipse and the number of sensors.

A [step-by-step notebook](demo/walkthrough.ipynb) follows one event, from its arrival times to its quality class.

Over 600 simulated events with 2 µs of noise, the median error is 6 mm, against 13 mm when the delays are ignored:

![2D demo: position error versus noise, with and without estimating the delays](demo/demo_2d_noise.png)

Three simulated studies complete the demo:

- **Where should the sensors go?** With 2 µs of noise, the expected error is 5 mm when the sensors surround the plate, and 22 mm when the same sensors are lined up on one edge. The map can be computed before the test.
- **What if their positions are wrong?** With a 2 cm error on each coordinate, the median error goes from 6 to 14 mm. Above all, only 73 % of the sources stay inside their 95 % ellipse: the computed uncertainty becomes too optimistic. This is the limit met on the real test.
- **How should a wave be dated?** On simulated bursts, the AIC criterion is off by 2 µs at the median, against 6 µs for a fixed threshold.

![2D demo: expected error depending on sensor placement](demo/demo_2d_error_map.png)

These figures describe the demo, not the precision of the research work.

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
